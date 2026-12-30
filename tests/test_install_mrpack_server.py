"""Tests of tools/install-mrpack-server.py. They do not use the network.

Usage: python3 -m unittest discover -s tests
"""
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
import zipfile

TOOL = pathlib.Path(__file__).resolve().parent.parent / "tools" / "install-mrpack-server.py"
LIST = ".tismcraft-installed.json"


class ServerUpdate(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.work = pathlib.Path(temporary.name)
        self.server = self.work / "server"

    def run_tool(self, mods, configs=(), wrong_hash=()):
        """Install a release. Each file holds its own name, or the given text."""
        entries = []
        for number, (name, text) in enumerate(dict(mods).items()):
            source = self.work / f"source-{number}"
            source.write_text(text)
            digest = hashlib.sha512(text.encode()).hexdigest()
            entries.append({"path": f"mods/{name}", "url": source.as_uri(),
                            "sha512": "0" * 128 if name in wrong_hash else digest})
        spec = self.work / "server.json"
        spec.write_text(json.dumps({"files": entries, "overrides": ["overrides/config/"]}))
        with zipfile.ZipFile(self.work / "pack.mrpack", "w") as pack:
            for name, text in dict(configs).items():
                pack.writestr(f"overrides/config/{name}", text)
        return subprocess.run([sys.executable, TOOL, spec, self.work / "pack.mrpack", self.server],
                              capture_output=True, text=True)

    def install(self, mods, configs=()):
        result = self.run_tool(mods, configs)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def files(self, with_list=False):
        """Give the text of each server file."""
        found = {p.relative_to(self.server).as_posix(): p.read_text()
                 for p in self.server.rglob("*") if p.is_file()}
        if not with_list:
            found.pop(LIST, None)
        return found

    def test_update_removes_the_files_that_the_new_release_does_not_have(self):
        self.install({"lib-1.0.jar": "1.0", "removed.jar": "x"}, {"old.json": "{}", "kept.json": "1"})
        self.install({"lib-1.1.jar": "1.1"}, {"kept.json": "2"})
        self.assertEqual(self.files(), {"mods/lib-1.1.jar": "1.1", "config/kept.json": "2"})

    def test_update_keeps_a_file_that_the_owner_added(self):
        self.install({"lib-1.0.jar": "1.0"})
        (self.server / "mods/my-own-mod.jar").write_text("mine")
        self.install({"lib-1.1.jar": "1.1"})
        self.assertEqual(self.files(), {"mods/lib-1.1.jar": "1.1", "mods/my-own-mod.jar": "mine"})

    def test_update_keeps_a_removed_file_that_the_owner_edited(self):
        self.install({}, {"old.json": "{}"})
        (self.server / "config/old.json").write_text("edited")
        result = self.install({})
        self.assertEqual(self.files(), {"config/old.json": "edited"})
        self.assertIn("config/old.json", result.stderr)

    def test_failed_download_changes_nothing(self):
        self.install({"same.jar": "1.0", "removed.jar": "x"}, {"quest.json": "1"})
        before = self.files(with_list=True)
        result = self.run_tool({"same.jar": "1.1", "new.jar": "y", "bad.jar": "z"},
                               {"quest.json": "2"}, wrong_hash=["bad.jar"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SHA-512", result.stderr)
        self.assertEqual(self.files(with_list=True), before)

    def test_second_install_of_a_release_changes_nothing(self):
        release = {"lib.jar": "1.0"}, {"quest.json": "{}"}
        self.install(*release)
        before = self.files(with_list=True)
        self.assertIn("(0 downloaded)", self.install(*release).stdout)
        self.assertEqual(self.files(with_list=True), before)

    def test_install_without_a_list_removes_nothing_and_prints_a_note(self):
        (self.server / "mods").mkdir(parents=True)
        (self.server / "mods/lib-1.0.jar").write_text("1.0")
        result = self.install({"lib-1.1.jar": "1.1"})
        self.assertEqual(self.files(), {"mods/lib-1.0.jar": "1.0", "mods/lib-1.1.jar": "1.1"})
        self.assertIn("can remain", result.stderr)
        self.assertNotIn("can remain", self.install({"lib-1.1.jar": "1.1"}).stderr)

    def test_mod_name_that_changes_only_in_case_stays_one_file(self):
        self.install({"Lib.jar": "same"})
        self.install({"lib.jar": "same"})
        self.assertEqual((self.server / "mods/lib.jar").read_text(), "same")
        self.assertEqual(len(self.files()), 1)

    def test_list_with_a_path_outside_the_server_folder_stops_the_install(self):
        outside = self.work / "outside.txt"
        outside.write_text("x")
        digest = hashlib.sha512(b"x").hexdigest()
        for name in ("../outside.txt", "mods/../../outside.txt", str(outside)):
            with self.subTest(name=name):
                self.install({"lib-1.0.jar": "1.0"})
                (self.server / LIST).write_text(json.dumps({name: digest}))
                result = self.run_tool({"lib-1.1.jar": "1.1"})
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(outside.exists())
                self.assertEqual(self.files(), {"mods/lib-1.0.jar": "1.0"})
                (self.server / LIST).unlink()

    def test_list_cannot_name_a_current_file_in_a_different_form(self):
        self.install({"lib.jar": "1.0"})
        digest = hashlib.sha512(b"1.0").hexdigest()
        (self.server / LIST).write_text(json.dumps({"mods/../mods/lib.jar": digest}))
        self.install({"lib.jar": "1.0"})
        self.assertEqual(self.files(), {"mods/lib.jar": "1.0"})

    def test_release_with_a_path_outside_the_server_folder_stops_the_install(self):
        result = self.run_tool({"lib.jar": "1.0"}, {"../../outside.txt": "x"})
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.work / "outside.txt").exists())
        self.assertFalse((self.server / "mods/lib.jar").exists())

    def test_list_that_is_not_correct_stops_the_install(self):
        for text in ("{", "[]"):
            with self.subTest(text=text):
                self.install({"lib-1.0.jar": "1.0"})
                (self.server / LIST).write_text(text)
                result = self.run_tool({"lib-1.1.jar": "1.1"})
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(LIST, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertEqual(self.files(), {"mods/lib-1.0.jar": "1.0"})
                (self.server / LIST).unlink()


if __name__ == "__main__":
    unittest.main()
