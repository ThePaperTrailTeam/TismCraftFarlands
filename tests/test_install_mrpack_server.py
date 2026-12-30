"""Offline upgrade tests for tools/install-mrpack-server.py."""
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
import zipfile


SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "tools/install-mrpack-server.py"


class InstallTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = pathlib.Path(temp.name)
        self.server = self.root / "server"

    def install(self, mods, configs, *, bad_hash=None, success=True):
        files = []
        for i, (name, data) in enumerate(mods.items()):
            source = self.root / f"download-{i}"
            source.write_bytes(data)
            digest = hashlib.sha512(data).hexdigest()
            files.append({"path": f"mods/{name}", "url": source.as_uri(),
                          "sha512": "0" * 128 if name == bad_hash else digest})
        spec = self.root / "server.json"
        spec.write_text(json.dumps({"files": files, "overrides": ["overrides/config/"]}))
        pack = self.root / "pack.mrpack"
        with zipfile.ZipFile(pack, "w") as archive:
            for name, data in configs.items():
                archive.writestr(f"overrides/config/{name}", data)
            archive.writestr("overrides/client-only.txt", "skip")
        result = subprocess.run([sys.executable, SCRIPT, spec, pack, self.server],
                                text=True, capture_output=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result

    def snapshot(self):
        return {p.relative_to(self.server).as_posix(): p.read_bytes()
                for p in self.server.rglob("*") if p.is_file()}

    def test_upgrade_and_repeat(self):
        mods = self.server / "mods"
        mods.mkdir(parents=True)
        (mods / "legacy.jar").write_bytes(b"legacy")
        first = self.install({"lib-1.jar": b"old", "removed.jar": b"old"},
                             {"quests/old.json": b"{}", "quests/kept.json": b"old"})
        self.assertIn("first install", (first.stdout + first.stderr).lower())
        (mods / "local.jar").write_bytes(b"personal")
        release = ({"lib-2.jar": b"new"}, {"quests/kept.json": b"new"})
        self.install(*release)
        expected = self.snapshot()
        expected.pop(".tismcraft-installed.json")
        self.assertEqual(expected, {"mods/lib-2.jar": b"new", "mods/legacy.jar": b"legacy",
                                    "mods/local.jar": b"personal", "config/quests/kept.json": b"new"})
        before = self.snapshot()
        self.assertIn("0 downloaded", self.install(*release).stdout)
        self.assertEqual(self.snapshot(), before)

    def test_failed_download_keeps_previous_release(self):
        self.install({"same.jar": b"old", "obsolete.jar": b"old"}, {"quest.json": b"{}"})
        before = self.snapshot()
        result = self.install({"same.jar": b"new", "bad.jar": b"bad"}, {},
                              bad_hash="bad.jar", success=False)
        self.assertIn("SHA-512", result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_keep_local_edits_when_a_config_is_retired(self):
        self.install({}, {"local.json": b"original"})
        edited = self.server / "config/local.json"
        edited.write_bytes(b"custom")
        self.install({}, {})
        self.assertEqual(edited.read_bytes(), b"custom")

    @unittest.skipUnless(os.name == "posix", "requires POSIX permission bits")
    def test_replacing_config_preserves_permissions(self):
        self.install({}, {"shared.json": b"old"})
        config = self.server / "config/shared.json"
        config.chmod(0o664)
        self.install({}, {"shared.json": b"new"})
        self.assertEqual(config.read_bytes(), b"new")
        self.assertEqual(config.stat().st_mode & 0o777, 0o664)

    def test_case_only_rename_keeps_current_mod(self):
        self.install({"Foo.jar": b"same"}, {})
        self.install({"foo.jar": b"same"}, {})
        current = self.server / "mods/foo.jar"
        self.assertEqual(current.read_bytes(), b"same")
        self.assertEqual(len(list(current.parent.iterdir())), 1)

    def test_retired_hard_link_is_removed_without_deleting_current_mod(self):
        self.install({"old.jar": b"same", "current.jar": b"same"}, {})
        current = self.server / "mods/current.jar"
        retired = self.server / "mods/old.jar"
        retired.unlink()
        try:
            os.link(current, retired)
        except OSError as exc:
            self.skipTest(f"hard links unavailable: {exc}")
        self.install({"current.jar": b"same"}, {})
        self.assertEqual(current.read_bytes(), b"same")
        self.assertFalse(retired.exists())

    def test_refuse_paths_outside_server(self):
        outside = self.root / "outside.txt"
        outside.write_bytes(b"unchanged")
        self.install({}, {"../../outside.txt": b"unwanted"}, success=False)
        self.assertEqual(outside.read_bytes(), b"unchanged")

    def test_invalid_manifest_cannot_remove_an_outside_file(self):
        self.install({}, {})
        outside = self.root / "outside.txt"
        outside.write_bytes(b"unchanged")
        manifest = self.server / ".tismcraft-installed.json"
        manifest.write_text(json.dumps({"../outside.txt": hashlib.sha512(b"unchanged").hexdigest()}))
        self.install({}, {}, success=False)
        self.assertEqual(outside.read_bytes(), b"unchanged")

    def test_broken_manifest_stops_before_writing(self):
        self.install({"old.jar": b"old"}, {})
        (self.server / ".tismcraft-installed.json").write_bytes(b"{")
        before = self.snapshot()
        result = self.install({"new.jar": b"new"}, {}, success=False)
        self.assertIn(".tismcraft-installed.json", result.stderr)
        self.assertEqual(self.snapshot(), before)
