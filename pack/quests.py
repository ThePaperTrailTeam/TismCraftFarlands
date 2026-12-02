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
    "Guide": [
        ("g_start", "Read Me", "minecraft:book", 0, 1, [], [check()], [give("minecraft:bread", 4)],
         ["# The Guide",
          "This chapter tells you how the pack works. Read a page, then click its box.",
          "Press **U** to open this book. The other chapters are quests with rewards."]),
        ("g_keys", "Keys", "minecraft:lever", 1, 1, ["g_start"], [check()], [],
         ["# Keys of the pack",
          "- **U:** quest book",
          "- **C:** zoom",
          "- **R:** dodge roll",
          "- **B:** open the backpack that you wear. **Z:** change the tool in its hands",
          "- **K:** storage terminal",
          "- **M:** world map. **J:** new waypoint. **;** waypoint list. **Y:** minimap settings",
          "- **V:** voice chat menu. **I:** mute your microphone",
          "- **1 to 9:** cast the spells in the spell hotbar. Hold **Left Alt** to use the normal hotbar",
          "---",
          "Change keys in Options > Controls > Key Binds."]),
        ("g_recipes", "Recipes", "minecraft:crafting_table", 2, 0, ["g_keys"], [check()], [],
         ["# EMI and Jade",
          "EMI shows each item at the side of your inventory.",
          "- Put the mouse on an item and press **R** to see its recipes.",
          "- Press **U** on an item to see what it makes.",
          "Jade shows the block or mob that you look at, and which mod adds it."]),
        ("g_mining", "Mining", "minecraft:iron_pickaxe", 2, 1, ["g_keys"], [check()], [],
         ["# VeinMiner",
          "Break one ore block with a pickaxe. VeinMiner then breaks the full vein, up to 100 blocks.",
          "Each block costs durability. Wait one second between two veins."]),
        ("g_far", "Far View", "minecraft:spyglass", 2, 2, ["g_keys"], [check()], [],
         ["# Distant Horizons",
          "Distant Horizons shows the land far past the normal view distance.",
          "The server sends you the far terrain when you join.",
          "If the game is slow, set a lower quality in Mod Menu > Distant Horizons."]),
        ("g_death", "When You Die", "minecraft:skeleton_skull", 3, 0, ["g_recipes"], [check()], [],
         ["# Graves",
          "When you die, your items and all your experience go into a grave.",
          "- You get a death compass. It points to your grave.",
          "- For 15 minutes, only you can open the grave. After that, all players can.",
          "- The grave stays until somebody empties it.",
          "- Sneak and use the grave to take all the items at once."]),
        ("g_loot", "Loot Chests", "minecraft:chest", 3, 1, ["g_mining"], [check()], [],
         ["# Lootr",
          "Loot chests in structures are gold. A chest that you opened turns blue.",
          "All players share one inventory in each loot chest. Take what you need and leave the rest for your friends.",
          "Do not break loot chests. Lootr protects them."]),
        ("g_seasons", "Seasons", "sereneseasons:season_sensor", 3, 2, ["g_far"], [check()], [],
         ["# Serene Seasons",
          "Each season is 24 days: spring, summer, autumn and winter.",
          "Crops grow slowly when they are out of season. The tooltip of a seed shows its seasons.",
          "In winter, it snows in many biomes. Crops under a glass roof grow in all seasons."]),
        ("g_travel", "Travel", "waystones:waystone", 4, 0, ["g_death"], [check()], [],
         ["# Waystones and maps",
          "Use a waystone that you find to save it. Then travel back to it from any waystone.",
          "A warp scroll takes you to a waystone one time.",
          "Press **J** to save a waypoint on your map."]),
        ("g_storage", "Storage", "travelersbackpack:standard", 4, 1, ["g_loot"], [check()], [],
         ["# Backpacks and storage",
          "A Travelers Backpack holds items, two fluid tanks and two tools. Wear it and press **B**.",
          "Tom's Simple Storage connects your chests to one storage terminal."]),
        ("g_voice", "Voice Chat", "minecraft:note_block", 4, 2, ["g_seasons"], [check()], [],
         ["# Simple Voice Chat",
          "Players near you hear you. Press **V** to open the voice chat menu.",
          "In the menu you can set push to talk, make a group, and change the volume of each player.",
          "Press **I** to mute your microphone."]),
        ("g_classes", "Classes", "wizards:wand_novice", 5, 0, ["g_travel"], [check()], [],
         ["# Classes and spells",
          "Craft a class weapon to get its spells. Wizard, priest and paladin spells use runes.",
          "Open the Arms and Classes chapter for each class."]),
        ("g_server", "The Server", "minecraft:emerald", 5, 1, ["g_storage"], [check()], [],
         ["# TC's Farlands server",
          "- Chat works for all accounts, also accounts that the game restricts.",
          "- Chat reports are off.",
          "- When a new release of the pack comes out, update your pack before you join."]),
        ("g_dims", "Other Worlds", "minecraft:ender_eye", 5, 2, ["g_voice"], [check()], [],
         ["# Dimensions",
          "- **The Nether:** larger, with new biomes and castles",
          "- **The End:** you need 16 special eyes to open the portal",
          "- **The Otherside:** a deep dark world past the ancient cities",
          "- **The Bumblezone:** a world of bees",
          "- **Paradise Lost:** islands in the sky",
          "- **Space:** build rockets to visit the Moon, Mars and Venus",
          "The Other Worlds chapter shows the way to each one."]),
    ],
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
         ["Break one ore block with a pickaxe. VeinMiner breaks the full vein."]),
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
        ("bed", "Sleep Tight", "minecraft:red_bed", 1, -1, ["logs"],
         [item("#minecraft:beds")], [levels(1)],
         ["Sleep at night to skip it. A bed also sets where you wake up after you die."]),
        ("armor", "Suit Up", "minecraft:iron_chestplate", 3, 0, ["iron"],
         [item("minecraft:iron_helmet"), item("minecraft:iron_chestplate"),
          item("minecraft:iron_leggings"), item("minecraft:iron_boots")],
         [levels(3)], ["The Farlands has strong mobs. Wear armor before you explore."]),
        ("seasons", "Weather the Seasons", "sereneseasons:season_sensor", 2, 2, ["kitchen"],
         [item("sereneseasons:season_sensor")], [give("minecraft:bone_meal", 16)],
         ["A season sensor shows the season with a redstone signal. Plant crops that like the season."]),
        ("feast", "Feast", "farmersdelight:beef_stew", 3, 2, ["kitchen"],
         [item("farmersdelight:beef_stew"), item("farmersdelight:vegetable_soup")],
         [give("farmersdelight:cooking_pot"), levels(2)],
         ["Cook in the cooking pot. Meals in a bowl give Nourishment or Comfort."]),
        ("enchant", "Enchanter", "minecraft:enchanting_table", 5, 0, ["diamonds"],
         [item("minecraft:enchanting_table"), item("minecraft:bookshelf", 15)],
         [give("minecraft:lapis_lazuli", 32), levels(5)],
         ["Put 15 bookshelves around the table for the best enchantments."]),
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
        ("outpost", "Outpost", "minecraft:crossbow", 1, -1, ["village"],
         [find("#minecraft:pillager_outpost")], [levels(4)],
         ["Towns and Towers gives each biome its own pillager outpost."]),
        ("town", "Towns and Towers", "minecraft:bell", 2, -1, ["village"],
         [find("#towns_and_towers:town")], [give("minecraft:emerald", 8)],
         ["Find a village in one of the Towns and Towers styles."]),
        ("fortified", "Behind the Walls", "minecraft:stone_bricks", 3, -1, ["town"],
         [find("#terralith:fortified_villages")], [levels(4)],
         ["Terralith builds villages with walls in some biomes."]),
        ("mage_tower", "Mage Tower", "minecraft:amethyst_shard", 4, -1, ["compass"],
         [find("#terralith:mage_towers")], [levels(5)],
         ["Terralith builds mage towers in the wilds. Find one."]),
        ("ruins", "Lost and Forgotten", "minecraft:mossy_cobblestone", 2, -2, ["town"],
         [find("#structory:all_structory_structures")], [levels(3)],
         ["Structory adds ruins, camps and graveyards to the world."]),
        ("illager_camp", "Illager Lands", "minecraft:ominous_banner", 1, -2, ["outpost"],
         [find("#nova_structures:illager_structures")], [levels(5)],
         ["Illagers live in camps, hideouts and manors. Go with friends."]),
        ("monument", "Under the Sea", "minecraft:prismarine", 4, 2, ["witch"],
         [find("#betteroceanmonuments:better_ocean_monuments")], [levels(5)],
         ["Find an ocean monument. Bring water breathing potions."]),
        ("elder", "Elder", "minecraft:sponge", 5, 2, ["monument"],
         [kill("minecraft:elder_guardian", 3)], [give("minecraft:heart_of_the_sea"), levels(10)],
         ["Each monument has three elder guardians."]),
    ],
    "Arms and Classes": [
        # Start, runes and spells
        ("path", "Choose a Path", "minecraft:iron_sword", 0, 4, [], [check()],
         [levels(2)],
         ["# Six classes",
          "- **Wizard:** fire, frost and arcane spells",
          "- **Priest:** heals and shields friends",
          "- **Paladin:** a holy tank with a shield",
          "- **Rogue:** stealth and fast daggers",
          "- **Warrior:** big axes and battle shouts",
          "- **Archer:** bows, crossbows and skills",
          "---",
          "A class weapon gives its spells. Class armor adds spell power.",
          "You can take one class or many. Each line ends in netherite."]),
        ("altar", "Rune Crafting", "runes:crafting_altar", 1, 2, ["path"],
         [item("runes:crafting_altar")], [give("runes:small_rune_pouch")],
         ["Wizard, priest and paladin spells use runes.",
          "Make runes from a stone material and a reagent:",
          "- **Arcane:** amethyst shard, ender pearl",
          "- **Fire:** coal, gunpowder, blaze powder",
          "- **Frost:** snowball, ice",
          "- **Healing:** gold nugget, gold ingot, honeycomb",
          "The altar makes four times more runes than a crafting table.",
          "A rune pouch holds your runes."]),
        ("binding", "Spell Binding", "spell_engine:spell_binding", 1, 6, ["path"],
         [item("spell_engine:spell_binding")], [give("minecraft:lapis_lazuli", 16), levels(3)],
         ["Use the Spell Binding Table to make and fill spell books.",
          "A spell book gives your class more spells. Each spell costs levels.",
          "Put spells in the spell hotbar and cast them with the number keys."]),
        ("traders", "Class Traders", "rogues:arms_workbench", 0, 6, ["path"], [check()],
         [give("minecraft:emerald", 8)],
         ["Some villagers sell class gear:",
          "- **Arms Dealer:** Arms Station",
          "- **Archery Artisan:** Archery Artisan Table",
          "- **Monk:** Monk Workbench",
          "- **Wizard Merchant:** lives in the wizard towers of some villages",
          "Put the workbench near a villager without a job."]),
        # Wizard
        ("wizard", "Wizard", "wizards:wand_novice", 2, 1, ["path"],
         [item("wizards:wand_novice")], [give("runes:arcane_stone", 16), levels(3)],
         ["A stick and coal make the Novice Wand. Its spell uses arcane runes."]),
        ("wiz_robes", "Apprentice Robes", "wizards:wizard_robe_chest", 3, 1, ["wizard"],
         [item("wizards:wizard_robe_head"), item("wizards:wizard_robe_chest"),
          item("wizards:wizard_robe_legs"), item("wizards:wizard_robe_feet")],
         [levels(5)],
         ["Lapis and wool make the wizard robes. They add spell power."]),
        ("fire_mage", "Fire Mage", "wizards:staff_fire", 4, 0, ["wiz_robes"],
         [item("wizards:staff_fire"), item("wizards:fire_robe_chest")],
         [give("runes:fire_stone", 32), levels(5)],
         ["Fire spells burn over time. The Fire Staff needs blaze powder and nether bricks."]),
        ("frost_mage", "Frost Mage", "wizards:staff_frost", 4, 1, ["wiz_robes"],
         [item("wizards:staff_frost"), item("wizards:frost_robe_chest")],
         [give("runes:frost_stone", 32), levels(5)],
         ["Frost spells slow and freeze your enemies."]),
        ("arcane_mage", "Arcane Mage", "wizards:staff_arcane", 4, 2, ["wiz_robes"],
         [item("wizards:staff_arcane"), item("wizards:arcane_robe_chest")],
         [give("runes:arcane_stone", 32), levels(5)],
         ["Arcane spells are fast missiles and blinks. Ender pearls make the arcane robes."]),
        ("fire_master", "Master of Fire", "wizards:staff_netherite_fire", 5, 0, ["fire_mage"],
         [item("wizards:staff_netherite_fire"), item("wizards:netherite_fire_robe_chest")],
         [levels(12)], ["Upgrade the staff and the robes at a smithing table."]),
        ("frost_master", "Master of Frost", "wizards:staff_netherite_frost", 5, 1, ["frost_mage"],
         [item("wizards:staff_netherite_frost"), item("wizards:netherite_frost_robe_chest")],
         [levels(12)], []),
        ("arcane_master", "Master of Arcana", "wizards:staff_netherite_arcane", 5, 2, ["arcane_mage"],
         [item("wizards:staff_netherite_arcane"), item("wizards:netherite_arcane_robe_chest")],
         [levels(12)], []),
        ("spell_duel", "Duel of Spells", "minecraft:totem_of_undying", 6, 1, ["wiz_robes"],
         [kill("minecraft:evoker")], [give("minecraft:experience_bottle", 16)],
         ["Beat an evoker at its own game. Find one in a woodland mansion or a raid."]),
        # Priest
        ("priest", "Priest", "paladins:holy_wand", 2, 4, ["path"],
         [item("paladins:holy_wand")], [give("runes:healing_stone", 16), levels(3)],
         ["Iron and gold make the Holy Wand. Its spells heal and use healing runes."]),
        ("priest_robes", "Vestments", "paladins:priest_robe_chest", 3, 4, ["priest"],
         [item("paladins:priest_robe_head"), item("paladins:priest_robe_chest"),
          item("paladins:priest_robe_legs"), item("paladins:priest_robe_feet")],
         [levels(5)], ["Chains and wool make the priest robes."]),
        ("holy_staff", "Holy Staff", "paladins:holy_staff", 4, 4, ["priest_robes"],
         [item("paladins:holy_staff")], [give("runes:healing_stone", 32), levels(5)],
         ["A staff heals your friends from far away."]),
        ("prior", "Prior", "paladins:prior_robe_chest", 5, 4, ["holy_staff"],
         [item("paladins:prior_robe_chest"), item("paladins:diamond_holy_staff")],
         [give("minecraft:golden_apple", 2), levels(8)],
         ["The prior robes need ghast tears from the Nether."]),
        ("priest_master", "High Priest", "paladins:netherite_holy_staff", 6, 4, ["prior"],
         [item("paladins:netherite_holy_staff"), item("paladins:netherite_prior_robe_chest")],
         [levels(12)], []),
        # Paladin
        ("paladin", "Paladin", "paladins:iron_kite_shield", 2, 5, ["path"],
         [item("paladins:iron_kite_shield")], [give("runes:healing_stone", 16), levels(3)],
         ["A kite shield blocks hits and gives the paladin spells."]),
        ("paladin_armor", "Shining Armor", "paladins:paladin_armor_chest", 3, 5, ["paladin"],
         [item("paladins:paladin_armor_head"), item("paladins:paladin_armor_chest"),
          item("paladins:paladin_armor_legs"), item("paladins:paladin_armor_feet")],
         [levels(5)], ["Iron and copper make the paladin armor."]),
        ("hammer", "Hammer Time", "paladins:iron_great_hammer", 4, 5, ["paladin_armor"],
         [item("paladins:iron_great_hammer")], [levels(5)],
         ["A great hammer hits all enemies in front of you."]),
        ("crusader", "Crusader", "paladins:crusader_armor_chest", 5, 5, ["hammer"],
         [item("paladins:crusader_armor_head"), item("paladins:crusader_armor_chest"),
          item("paladins:crusader_armor_legs"), item("paladins:crusader_armor_feet")],
         [give("minecraft:golden_apple", 2), levels(8)],
         ["The crusader armor needs ghast tears from the Nether."]),
        ("paladin_master", "Holy Bulwark", "paladins:netherite_kite_shield", 6, 5, ["crusader"],
         [item("paladins:netherite_kite_shield"), item("paladins:netherite_crusader_armor_chest")],
         [levels(12)], []),
        ("undead", "Turn the Undead", "minecraft:zombie_head", 7, 5, ["paladin_armor"],
         [kill("minecraft:zombie", 30), kill("minecraft:skeleton", 30)],
         [give("minecraft:golden_carrot", 16)], ["Holy damage is strong against the undead."]),
        # Rogue
        ("rogue", "Rogue", "rogues:iron_dagger", 2, 6, ["path"],
         [item("rogues:iron_dagger")], [give("minecraft:golden_carrot", 8), levels(3)],
         ["Daggers are fast. Rogue spells hide you and hit from behind."]),
        ("rogue_armor", "Light Feet", "rogues:rogue_armor_chest", 3, 6, ["rogue"],
         [item("rogues:rogue_armor_head"), item("rogues:rogue_armor_chest"),
          item("rogues:rogue_armor_legs"), item("rogues:rogue_armor_feet")],
         [levels(5)], ["Leather and wool make the rogue armor."]),
        ("assassin", "Assassin", "rogues:assassin_armor_chest", 4, 6, ["rogue_armor"],
         [item("rogues:assassin_armor_head"), item("rogues:assassin_armor_chest"),
          item("rogues:assassin_armor_legs"), item("rogues:assassin_armor_feet"),
          item("rogues:diamond_dagger")],
         [levels(8)], ["Rabbit hide, ink and gold make the assassin armor."]),
        ("contract", "The Contract", "minecraft:crossbow", 5, 6, ["assassin"],
         [kill("minecraft:pillager", 15)], [give("minecraft:emerald", 16)],
         ["Clear a pillager outpost without a sound."]),
        ("rogue_master", "Shadow Master", "rogues:netherite_dagger", 6, 6, ["assassin"],
         [item("rogues:netherite_dagger"), item("rogues:netherite_assassin_armor_chest")],
         [levels(12)], []),
        # Warrior
        ("warrior", "Warrior", "rogues:iron_double_axe", 2, 7, ["path"],
         [item("rogues:iron_double_axe")], [give("minecraft:cooked_beef", 16), levels(3)],
         ["A double axe hits hard. Warrior spells shout and charge."]),
        ("warrior_armor", "Iron Wall", "rogues:warrior_armor_chest", 3, 7, ["warrior"],
         [item("rogues:warrior_armor_head"), item("rogues:warrior_armor_chest"),
          item("rogues:warrior_armor_legs"), item("rogues:warrior_armor_feet")],
         [levels(5)], ["Iron, leather and string make the warrior armor."]),
        ("glaive", "Long Reach", "rogues:iron_glaive", 4, 7, ["warrior_armor"],
         [item("rogues:iron_glaive")], [levels(5)],
         ["A glaive hits from farther away. Better Combat gives each weapon its own combo."]),
        ("berserker", "Berserker", "rogues:berserker_armor_chest", 5, 7, ["glaive"],
         [item("rogues:berserker_armor_head"), item("rogues:berserker_armor_chest"),
          item("rogues:berserker_armor_legs"), item("rogues:berserker_armor_feet")],
         [levels(8)], ["The berserker armor needs netherite scrap."]),
        ("ravager", "Beast Slayer", "minecraft:saddle", 6, 7, ["glaive"],
         [kill("minecraft:ravager")], [give("minecraft:golden_apple", 2)],
         ["Kill a ravager. Ravagers come with raids."]),
        ("warrior_master", "Warlord", "rogues:netherite_double_axe", 6, 8, ["berserker"],
         [item("rogues:netherite_double_axe"), item("rogues:netherite_berserker_armor_chest")],
         [levels(12)], []),
        # Archer
        ("archer", "Archer", "archers:composite_longbow", 2, 9, ["path"],
         [item("archers:composite_longbow")], [give("minecraft:arrow", 64), levels(3)],
         ["Bone, sticks and string make the Composite Longbow."]),
        ("archer_armor", "Hunter's Garb", "archers:archer_armor_chest", 3, 9, ["archer"],
         [item("archers:archer_armor_head"), item("archers:archer_armor_chest"),
          item("archers:archer_armor_legs"), item("archers:archer_armor_feet"),
          item("archers:small_quiver")],
         [give("minecraft:arrow", 64), levels(5)],
         ["Leather and chains make the archer armor. A quiver holds your arrows."]),
        ("ranger", "Ranger", "archers:ranger_armor_chest", 4, 9, ["archer_armor"],
         [item("archers:ranger_armor_chest"), item("archers:royal_longbow")],
         [give("minecraft:spectral_arrow", 32), levels(8)],
         ["The ranger armor needs turtle scutes. The Royal Longbow needs diamonds."]),
        ("sky_hunter", "Sky Hunter", "minecraft:phantom_membrane", 5, 9, ["ranger"],
         [kill("minecraft:phantom", 10)], [give("minecraft:experience_bottle", 16)],
         ["Shoot down phantoms at night."]),
        ("archer_master", "Deadeye", "archers:netherite_longbow", 6, 9, ["ranger"],
         [item("archers:netherite_longbow"), item("archers:netherite_ranger_armor_chest")],
         [levels(12)], []),
        # Weapons, combat and jewelry
        ("roll", "Dodge Roll", "minecraft:feather", 1, 11, ["path"], [check()], [levels(2)],
         ["Press R to roll out of danger. A roll uses one charge, and charges refill over time.",
          "Hold attack to keep a Better Combat combo going."]),
        ("blade", "Sharp Collection", "simplyswords:iron_longsword", 2, 11, ["path"],
         [item("simplyswords:iron_longsword")], [levels(3)],
         ["Simply Swords has about 100 weapons. Rare unique weapons with special powers are in chests."]),
        ("jeweler", "Jeweler", "jewelry:jewelers_kit", 2, 12, ["path"],
         [item("jewelry:jewelers_kit")], [levels(3)],
         ["Rings and necklaces add stats. Mine gem veins for gems."]),
        ("ring", "Bling", "jewelry:gold_ring", 3, 12, ["jeweler"],
         [item("jewelry:gold_ring")], [levels(3)], []),
        ("gem_ring", "Set in Stone", "jewelry:ruby_ring", 4, 12, ["ring"],
         [item("jewelry:ruby_ring")], [levels(5)],
         ["A ruby ring adds attack damage. Each gem gives a different stat."]),
        ("netherite_ring", "Heavy Bling", "jewelry:netherite_ruby_ring", 5, 12, ["gem_ring"],
         [item("jewelry:netherite_ruby_ring")], [levels(10)], []),
        # Mythic Metals
        ("tin", "Tin", "mythicmetals:tin_ingot", 0, 14, [],
         [item("mythicmetals:tin_ingot", 8)], [levels(2)],
         ["Mythic Metals adds ore tiers. Each tier gives better tools and armor."]),
        ("silver", "Silver", "mythicmetals:silver_ingot", 1, 14, ["tin"],
         [item("mythicmetals:silver_ingot", 8)], [levels(3)], []),
        ("mythril", "Mythril", "mythicmetals:mythril_ingot", 2, 14, ["silver"],
         [item("mythicmetals:mythril_ingot", 8)], [levels(5)], []),
        ("adamantite", "Adamantite", "mythicmetals:adamantite_ingot", 3, 14, ["mythril"],
         [item("mythicmetals:adamantite_ingot", 8)], [levels(6)], []),
        ("orichalcum", "Orichalcum", "mythicmetals:orichalcum_ingot", 4, 14, ["adamantite"],
         [item("mythicmetals:orichalcum_ingot", 8)], [levels(8)], []),
        ("runite", "Runite", "mythicmetals:runite_ingot", 5, 14, ["orichalcum"],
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
        ("wither", "Wither", "minecraft:nether_star", 4, 0, ["skulls", "netherite"],
         [kill("minecraft:wither")], [give("minecraft:golden_apple", 4), levels(15)],
         ["Kill the Wither."]),
        ("keep", "The Keep", "minecraft:polished_blackstone_bricks", 2, -2, ["piglin_village"],
         [find("#nova_structures:nether_keep")], [levels(6)],
         ["Find a nether keep."]),
        ("reactor", "Nether Reactor", "minecraft:magma_block", 3, -2, ["keep"],
         [find("incendium:nether_reactor")], [levels(8)],
         ["Incendium hides old machines in the Nether."]),
        ("skulls", "Head Hunter", "minecraft:wither_skeleton_skull", 3, 0, ["blaze"],
         [item("minecraft:wither_skeleton_skull", 3)], [give("minecraft:soul_sand", 4)],
         ["Wither skeletons in fortresses can drop their skulls."]),
        ("fish_more", "Big Catch", "netherdepthsupgrade:blazefish", 1, 2, ["lava_fishing"],
         [item("netherdepthsupgrade:blazefish"), item("netherdepthsupgrade:soulsucker"),
          item("netherdepthsupgrade:obsidianfish")],
         [levels(6)], ["Each Nether biome has its own fish."]),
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
    for chapter, quests in CHAPTERS.items():
        cells = [(q[3], q[4]) for q in quests]
        if len(cells) != len(set(cells)):
            raise SystemExit(f"Two quests in {chapter} have the same position")
        for quest in quests:
            for line in quest[8]:
                # Heracles reads "--" as italic and "__" as underline. A line
                # of "---" alone is a rule.
                if line.strip() != "---" and ("--" in line or "__" in line):
                    raise SystemExit(f"{quest[0]}: '--' or '__' in {line!r}")
    for quests in CHAPTERS.values():
        for quest in quests:
            for dep in quest[5]:
                if dep not in ids:
                    raise SystemExit(f"{quest[0]} needs {dep}, which is not a quest")
    return files
