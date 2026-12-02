"""The questline of TC's Farlands, for Odyssey Quests (Heracles).

quest_files() returns the files that go in overrides/config/heracles/.
Each quest is a JSON file in quests/<chapter>/<id>.json. groups.txt sets
the order of the chapters.

A quest is (id, title, icon, x, y, dependencies, tasks, rewards, text).
x and y are grid cells. The script multiplies them by STEP.
"""
import json

STEP = 36

# Heracles 2.0.3 does not center a chapter when it opens. It sets the view
# offset to half the width of the chapter plus a margin of 100, so the view
# centers on the point (-100, -100) to the left of and above the right and
# bottom edges. quest_json() moves each chapter so that its last column and
# its last row are at -100 - HALF, which puts the center of the chapter in
# the center of the screen. HALF is half the width of a quest icon (24).
MARGIN = 100
HALF = 12


# Tasks -------------------------------------------------------------------

def item(name, amount=1, title=""):
    """Have `name` (an item ID or #tag) in the inventory."""
    task = {"type": "heracles:item", "item": name, "amount": amount,
            "collection": "AUTOMATIC"}
    if title:
        task["title"] = title
    return task


def kill(entity, amount=1):
    return {"type": "heracles:kill_entity", "entity": {"type": entity}, "amount": amount}


def enter(dimension):
    return {"type": "heracles:changed_dimension", "to": dimension}


def find(structure):
    """Stand in `structure` (an ID or #tag)."""
    return {"type": "heracles:structure", "structures": structure}


def visit(biome):
    return {"type": "heracles:biome", "biomes": biome}


def check():
    """A box that the player clicks."""
    return {"type": "heracles:check"}


# Rewards -----------------------------------------------------------------

def give(name, count=1):
    return {"type": "heracles:item", "item": {"id": name, "count": count}}


def levels(amount):
    return {"type": "heracles:xp", "xptype": "LEVEL", "amount": amount}


# The quests --------------------------------------------------------------

EYES = ["old", "rogue", "nether", "cold", "magical", "black", "lost", "wither",
        "guardian", "cursed", "exotic", "evil", "undead", "cryptic",
        "corrupted", "witch"]

CHAPTERS = {
    "Getting Started": [
        ("welcome", "Welcome to the Farlands", "minecraft:map", 0, 0, [], [check()],
         [give("minecraft:bread", 8)],
         ["The world is big, and Distant Horizons shows it to the horizon.",
          "Follow these quests for a path through the pack.",
          "Click the box to start."]),
        ("logs", "Timber", "minecraft:oak_log", 1, 0, ["welcome"],
         [item("#minecraft:logs", 32)], [levels(2)],
         ["Cut a tree. Tree Harvester cuts the full tree at once."]),
        ("iron", "Iron Age", "minecraft:iron_ingot", 2, 0, ["logs"],
         [item("minecraft:iron_ingot", 16)], [levels(3)],
         ["Hold the VeinMiner key (grave accent by default) to mine a full ore vein."]),
        ("backpack", "Pack Your Bags", "travelersbackpack:standard", 2, -1, ["iron"],
         [item("travelersbackpack:standard")], [levels(3)],
         ["A Travelers Backpack holds items, two fluid tanks and tools. Open it with B."]),
        ("kitchen", "Home Cooking", "farmersdelight:cooking_pot", 2, 1, ["iron"],
         [item("farmersdelight:cooking_pot"), item("farmersdelight:cutting_board")],
         [give("farmersdelight:rope", 16), levels(2)],
         ["Farmer's Delight meals give long food effects."]),
        ("storage", "Sorted", "toms_storage:storage_terminal", 3, 1, ["kitchen"],
         [item("toms_storage:storage_terminal"), item("toms_storage:inventory_connector")],
         [levels(3)],
         ["Connect your chests to one terminal. Open the terminal with K."]),
        ("waystone", "Fast Travel", "waystones:waystone", 3, -1, ["backpack"],
         [item("waystones:waystone")], [give("waystones:warp_scroll", 3), levels(3)],
         ["Put a waystone at your base. Use waystones that you find to travel back."]),
        ("diamonds", "Diamonds!", "minecraft:diamond", 4, 0, ["waystone", "storage"],
         [item("minecraft:diamond", 5)], [levels(5)],
         ["You are ready to explore. Open the next chapters."]),
    ],
    "Explore": [
        ("mountains", "Peaks", "minecraft:snow_block", 0, 0, [],
         [visit("#minecraft:is_mountain")], [levels(2)],
         ["Tectonic makes mountains much taller than vanilla. Climb one."]),
        ("village", "Neighbours", "minecraft:emerald", 1, 0, ["mountains"],
         [find("#minecraft:village")], [give("minecraft:emerald", 8)],
         ["Find a village."]),
        ("compass", "Point the Way", "explorerscompass:explorerscompass", 2, 0, ["village"],
         [item("explorerscompass:explorerscompass")], [levels(3)],
         ["The Explorer's Compass finds the nearest structure of the type you select."]),
        ("dungeon", "Down Below", "minecraft:spawner", 1, 1, ["mountains"],
         [find("#betterdungeons:better_dungeons")], [levels(4)],
         ["Find a YUNG's dungeon."]),
        ("mineshaft", "Old Tunnels", "minecraft:rail", 2, 1, ["dungeon"],
         [find("#bettermineshafts:better_mineshafts")], [levels(4)],
         ["Find a YUNG's mineshaft. Each biome has its own style."]),
        ("desert", "Sand and Traps", "minecraft:sandstone", 3, 1, ["mineshaft"],
         [find("betterdeserttemples:desert_temple")], [levels(5)],
         ["Find a desert temple. Look out for the traps."]),
        ("witch", "Hut in the Swamp", "minecraft:cauldron", 3, 2, ["mineshaft"],
         [find("betterwitchhuts:witch_hut")], [levels(4)],
         ["Find a witch hut."]),
        ("artifact", "Lucky Find", "artifacts:lucky_scarf", 3, 0, ["compass"],
         [item("#artifacts:artifacts")], [levels(5)],
         ["Find an artifact in a chest. Some chests are mimics."]),
        ("mimic", "It Bites", "artifacts:mimic_spawn_egg", 4, 0, ["artifact"],
         [kill("artifacts:mimic")], [levels(5)],
         ["Kill a mimic."]),
        ("trial", "Trial and Error", "minecraft:trial_key", 4, 1, ["desert"],
         [find("minecraft:trial_chambers")], [levels(5)],
         ["Find trial chambers."]),
        ("ancient_city", "Quiet, Please", "minecraft:sculk_shrieker", 5, 1, ["trial"],
         [find("minecraft:ancient_city")], [levels(8)],
         ["Find an ancient city deep below the ground. Do not wake the Warden."]),
    ],
    "Arms and Classes": [
        ("path", "Choose a Path", "minecraft:iron_sword", 0, 0, [], [check()],
         [levels(2)],
         ["Each class has its own weapons, armor and spells.",
          "Make a class weapon to unlock its spells. You can take one class or many."]),
        ("wizard", "Wizard", "wizards:wand_novice", 1, -2, ["path"],
         [item("wizards:wand_novice")], [levels(5)],
         ["Fire, frost and arcane magic."]),
        ("priest", "Priest", "paladins:holy_wand", 1, -1, ["path"],
         [item("paladins:holy_wand")], [levels(5)],
         ["Heal your friends."]),
        ("paladin", "Paladin", "paladins:iron_kite_shield", 1, 0, ["path"],
         [item("paladins:iron_kite_shield")], [levels(5)],
         ["A holy tank with a shield."]),
        ("rogue", "Rogue", "rogues:iron_dagger", 1, 1, ["path"],
         [item("rogues:iron_dagger")], [levels(5)],
         ["Stealth and fast daggers."]),
        ("warrior", "Warrior", "rogues:iron_double_axe", 1, 2, ["path"],
         [item("rogues:iron_double_axe")], [levels(5)],
         ["Big axes and battle shouts."]),
        ("archer", "Archer", "archers:composite_longbow", 1, 3, ["path"],
         [item("archers:composite_longbow")], [levels(5)],
         ["Bows, crossbows and skills."]),
        ("blade", "Sharp Collection", "simplyswords:iron_longsword", 2, 0, ["path"],
         [item("simplyswords:iron_longsword")], [levels(3)],
         ["Simply Swords has about 100 weapons. Better Combat gives each one its own combo."]),
        ("ring", "Bling", "jewelry:gold_ring", 2, 1, ["path"],
         [item("jewelry:gold_ring")], [levels(3)],
         ["Rings and necklaces add stats. Put gems in them for more."]),
        ("tin", "Tin", "mythicmetals:tin_ingot", 0, 5, [],
         [item("mythicmetals:tin_ingot", 8)], [levels(2)],
         ["Mythic Metals adds ore tiers. Each tier gives better tools and armor."]),
        ("silver", "Silver", "mythicmetals:silver_ingot", 1, 5, ["tin"],
         [item("mythicmetals:silver_ingot", 8)], [levels(3)], []),
        ("mythril", "Mythril", "mythicmetals:mythril_ingot", 2, 5, ["silver"],
         [item("mythicmetals:mythril_ingot", 8)], [levels(5)], []),
        ("adamantite", "Adamantite", "mythicmetals:adamantite_ingot", 3, 5, ["mythril"],
         [item("mythicmetals:adamantite_ingot", 8)], [levels(6)], []),
        ("orichalcum", "Orichalcum", "mythicmetals:orichalcum_ingot", 4, 5, ["adamantite"],
         [item("mythicmetals:orichalcum_ingot", 8)], [levels(8)], []),
        ("runite", "Runite", "mythicmetals:runite_ingot", 5, 5, ["orichalcum"],
         [item("mythicmetals:runite_ingot", 8)], [levels(10)], []),
    ],
    "The Nether": [
        ("nether", "Into the Fire", "minecraft:obsidian", 0, 0, [],
         [enter("minecraft:the_nether")], [levels(3)],
         ["Build a portal and enter the Nether. Incendium and Amplified Nether make it larger and harder."]),
        ("fortress", "Fortress", "minecraft:nether_bricks", 1, 0, ["nether"],
         [find("betterfortresses:fortress")], [levels(5)],
         ["Find a YUNG's Nether fortress."]),
        ("blaze", "Hot Rods", "minecraft:blaze_rod", 2, 0, ["fortress"],
         [item("minecraft:blaze_rod", 8)], [levels(4)], []),
        ("lava_fishing", "Lava Fishing", "netherdepthsupgrade:lava_fishing_rod", 1, 1, ["nether"],
         [item("netherdepthsupgrade:lava_fishing_rod"), item("netherdepthsupgrade:searing_cod")],
         [levels(4)],
         ["Fish in lava with a lava fishing rod."]),
        ("piglin_village", "Piglin Town", "minecraft:gold_block", 1, -1, ["nether"],
         [find("incendium:piglin_village")], [levels(5)], []),
        ("castle", "Forbidden Castle", "minecraft:crying_obsidian", 2, -1, ["piglin_village"],
         [find("incendium:forbidden_castle")], [levels(8)],
         ["Incendium castles have strong mobs and good loot."]),
        ("sanctum", "Sanctum", "minecraft:soul_lantern", 3, -1, ["castle"],
         [find("incendium:sanctum")], [levels(10)], []),
        ("bastion", "Bastion", "minecraft:gilded_blackstone", 2, 1, ["lava_fishing"],
         [find("minecraft:bastion_remnant")], [levels(6)], []),
        ("netherite", "Netherite", "minecraft:netherite_ingot", 3, 1, ["bastion"],
         [item("minecraft:netherite_ingot")], [levels(10)], []),
        ("wither", "Wither", "minecraft:nether_star", 4, 0, ["blaze", "netherite"],
         [kill("minecraft:wither")], [give("minecraft:golden_apple", 4), levels(15)],
         ["Kill the Wither."]),
    ],
    "Other Worlds": [
        ("otherside_key", "Heart of the Deep", "deeperdarker:heart_of_the_deep", 0, 0, [],
         [item("deeperdarker:heart_of_the_deep")], [levels(8)],
         ["Kill a Warden. Its heart opens the portal in the ancient city."]),
        ("otherside", "The Otherside", "deeperdarker:sculk_transmitter", 1, 0, ["otherside_key"],
         [enter("deeperdarker:otherside")], [levels(8)], []),
        ("echo", "Echoes", "deeperdarker:reinforced_echo_shard", 2, 0, ["otherside"],
         [item("deeperdarker:reinforced_echo_shard", 4)], [levels(8)], []),
        ("carapace", "Hard Shell", "deeperdarker:warden_carapace", 3, 0, ["echo"],
         [item("deeperdarker:warden_carapace")], [levels(10)], []),
        ("bumblezone", "The Bumblezone", "minecraft:bee_nest", 0, 1, [],
         [enter("the_bumblezone:the_bumblezone")], [levels(5)],
         ["Throw an ender pearl at a bee nest to enter."]),
        ("bee_essence", "Essence of the Bees", "the_bumblezone:essence_of_the_bees", 1, 1, ["bumblezone"],
         [item("the_bumblezone:essence_of_the_bees")], [levels(10)], []),
        ("aether", "Islands in the Sky", "minecraft:glowstone", 0, 2, [],
         [enter("paradise_lost:paradise_lost")], [levels(5)],
         ["Build a glowstone portal frame and light it with water."]),
        ("amber", "Golden Amber", "paradise_lost:golden_amber", 1, 2, ["aether"],
         [item("paradise_lost:golden_amber", 4)], [levels(5)], []),
        ("steel", "Steel", "ad_astra:steel_ingot", 0, 3, [],
         [item("ad_astra:steel_ingot", 16)], [levels(4)],
         ["Ad Astra starts with steel. Read the Astrodux book in the game."]),
        ("rocket", "Lift Off", "ad_astra:tier_1_rocket", 1, 3, ["steel"],
         [item("ad_astra:tier_1_rocket")], [levels(8)], []),
        ("moon", "The Moon", "ad_astra:cheese", 2, 3, ["rocket"],
         [enter("ad_astra:moon")], [levels(8)], []),
        ("desh", "Desh", "ad_astra:desh_ingot", 3, 3, ["moon"],
         [item("ad_astra:desh_ingot", 8)], [levels(8)], []),
        ("mars", "Mars", "minecraft:red_sand", 4, 3, ["desh"],
         [enter("ad_astra:mars")], [levels(10)], []),
        ("ostrum", "Ostrum", "ad_astra:ostrum_ingot", 5, 3, ["mars"],
         [item("ad_astra:ostrum_ingot", 8)], [levels(10)], []),
        ("venus", "Venus", "minecraft:magma_block", 6, 3, ["ostrum"],
         [enter("ad_astra:venus")], [levels(12)], []),
        ("calorite", "Calorite", "ad_astra:calorite_ingot", 7, 3, ["venus"],
         [item("ad_astra:calorite_ingot", 8)], [levels(12)], []),
    ],
    "Bosses and the End": [
        ("invoker", "The Invoker", "illagerinvasion:hallowed_gem", 0, -1, [],
         [kill("illagerinvasion:invoker")], [levels(10)],
         ["The Invoker leads the new illagers. Look in an illager fort."]),
        ("lich", "The Lich", "bosses_of_mass_destruction:soul_star", 0, 0, [],
         [kill("bosses_of_mass_destruction:lich")], [levels(15)],
         ["Find the Lich tower in a cold biome."]),
        ("obsidilith", "Obsidilith", "bosses_of_mass_destruction:obsidian_heart", 1, 0, ["lich"],
         [kill("bosses_of_mass_destruction:obsidilith")], [levels(15)], []),
        ("gauntlet", "The Gauntlet", "bosses_of_mass_destruction:blazing_eye", 2, 0, ["obsidilith"],
         [kill("bosses_of_mass_destruction:gauntlet")], [levels(15)],
         ["The Gauntlet waits in the Nether."]),
        ("void_blossom", "Void Blossom", "bosses_of_mass_destruction:void_thorn", 3, 0, ["gauntlet"],
         [kill("bosses_of_mass_destruction:void_blossom")], [levels(15)], []),
        ("eyes_1", "Eyes I", "endrem:old_eye", 0, 2, [],
         [item(f"endrem:{e}_eye") for e in EYES[0:4]], [levels(5)],
         ["End Remastered: the End portal needs 16 special eyes.",
          "You find them in structures and from bosses. Read each eye's tooltip for a clue."]),
        ("eyes_2", "Eyes II", "endrem:magical_eye", 1, 2, ["eyes_1"],
         [item(f"endrem:{e}_eye") for e in EYES[4:8]], [levels(8)], []),
        ("eyes_3", "Eyes III", "endrem:guardian_eye", 2, 2, ["eyes_2"],
         [item(f"endrem:{e}_eye") for e in EYES[8:12]], [levels(10)], []),
        ("eyes_4", "Eyes IV", "endrem:witch_eye", 3, 2, ["eyes_3"],
         [item(f"endrem:{e}_eye") for e in EYES[12:16]], [levels(12)], []),
        ("stronghold", "Stronghold", "minecraft:end_portal_frame", 4, 2, ["eyes_4"],
         [find("betterstrongholds:stronghold")], [levels(8)], []),
        ("end", "The End", "minecraft:end_stone", 5, 2, ["stronghold"],
         [enter("minecraft:the_end")], [levels(10)],
         ["Nullscape changes the End islands."]),
        ("dragon", "Free the End", "minecraft:dragon_head", 6, 2, ["end"],
         [kill("minecraft:ender_dragon")], [give("minecraft:diamond_block", 2), levels(20)],
         ["Kill the Ender Dragon."]),
        ("elytra", "Wings", "minecraft:elytra", 7, 2, ["dragon"],
         [item("minecraft:elytra")], [levels(15)],
         ["Find an End city ship."]),
    ],
}


def quest_json(chapter, quest):
    (_, title, icon, x, y, deps, tasks, rewards, text) = quest
    right = max(q[3] for q in CHAPTERS[chapter])
    bottom = max(q[4] for q in CHAPTERS[chapter])
    shift = -MARGIN - HALF
    position = [(x - right) * STEP + shift, (y - bottom) * STEP + shift]
    return {
        "display": {
            "icon": {"type": "heracles:item", "item": {"id": icon}},
            "title": json.dumps(title),
            "description": text,
            "groups": {chapter: {"position": position}},
        },
        "settings": {"unlockNotification": True},
        "dependencies": deps,
        "tasks": {f"task{i}": t for i, t in enumerate(tasks)},
        "rewards": {f"reward{i}": r for i, r in enumerate(rewards)},
    }


def quest_files():
    """Return {path under config/heracles: bytes}."""
    files = {"groups.txt": ("\n".join(CHAPTERS) + "\n").encode()}
    ids = set()
    for chapter, quests in CHAPTERS.items():
        folder = "".join(c for c in chapter.lower() if c.isalnum())
        for quest in quests:
            if quest[0] in ids:
                raise SystemExit(f"Two quests have the ID {quest[0]}")
            ids.add(quest[0])
            files[f"quests/{folder}/{quest[0]}.json"] = (
                json.dumps(quest_json(chapter, quest), indent=2) + "\n").encode()
    for quests in CHAPTERS.values():
        for quest in quests:
            for dep in quest[5]:
                if dep not in ids:
                    raise SystemExit(f"{quest[0]} needs {dep}, which is not a quest")
    return files
