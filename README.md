<div align="center">

<img src="assets/brand/banner.png" alt="TC's Farlands, a floating voxel island with a snowy peak, trees and a lake, in front of a sunset and far mountains" width="760">

### Go past the horizon

_A Fabric modpack for Minecraft 1.21.1, built on Fabulously Optimized_

**Big terrain you can see to the horizon, with a reason to go there.**
Tectonic and Terralith shape the world, Distant Horizons shows it to the
edge of the sky, and better structures, new dimensions, bosses and four
classes give each trip a goal. Fabulously Optimized keeps it fast.

| 150 | 154 | 4 | 4 | 7 | 4 | 3 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| mods | quests | new dimensions | classes | structure mods | bosses | shaders |

[![Downloads](https://img.shields.io/github/downloads/ThePaperTrailTeam/TismCraftFarlands/total?style=for-the-badge&label=downloads&labelColor=16181c&color=5b8c32&logo=github&logoColor=ffffff)](https://github.com/ThePaperTrailTeam/TismCraftFarlands/releases)
![Minecraft](https://img.shields.io/badge/minecraft-1.21.1-5b8c32?style=for-the-badge)
![Fabric](https://img.shields.io/badge/fabric-0.20.1-dbd0b4?style=for-the-badge)
![Java](https://img.shields.io/badge/java-21-e76f00?style=for-the-badge&logo=openjdk&logoColor=ffffff)
![Fabulously Optimized](https://img.shields.io/badge/base-fabulously_optimized_6.5.0-3c8de6?style=for-the-badge)
[![Release](https://img.shields.io/github/v/release/ThePaperTrailTeam/TismCraftFarlands?style=for-the-badge&label=release&color=16181c)](https://github.com/ThePaperTrailTeam/TismCraftFarlands/releases/latest)
[![GPL-3.0 licence](https://img.shields.io/badge/gpl--3.0_licence-3a3f47?style=for-the-badge)](LICENSE)

<p align="center">
  <a href="#overview"><b>Overview</b></a> |
  <a href="#install"><b>Install</b></a> |
  <a href="#quests"><b>Quests</b></a> |
  <a href="#mods"><b>Mods</b></a> |
  <a href="#keys"><b>Keys</b></a> |
  <a href="#server"><b>Server</b></a> |
  <a href="#build"><b>Build</b></a>
</p>

</div>

---

> [!NOTE]
> **Release 1.3.4 is out.** It turns on Fresh Animations again for new
> instances. Release 1.3.3 updated 25 mods, shaders and resource packs.
> Release 1.3 added a Guide chapter, a quest line for each class, and 154
> quests in all. It also added an update notice on the title screen, and a
> server check that tells a player with an old pack to update. It is the pack of the TismCraft server. The server
> world has terrain ready to 3,000 blocks around spawn in the Overworld and
> 1,500 blocks in the Nether.

---

## Overview

TC's Farlands has three parts:

1. **Optimization.** Fabulously Optimized is the base: Sodium, Lithium,
   ModernFix, FerriteCore, Entity Culling, ImmediatelyFast and Iris. The
   server adds ServerCore, Noisium, VMP and ScalableLux.
2. **World generation and structures.** Huge mountains and valleys, about
   95 new biomes, a new Nether and End, better versions of the vanilla
   structures, and new towns, dungeons and ruins. Distant Horizons draws
   the far terrain.
3. **Progression.** End Remastered makes the End a goal: find 16 special
   eyes in dungeons and bosses. Mythic Metals adds ore and gear tiers.
   Four classes, bosses, raids and new dimensions give you more to earn.

Choose your playstyle: wizard, paladin, priest, rogue, warrior or archer,
or none, with about 100 Simply Swords weapons and Better Combat.

## Install

1. Download `farlands.tismcraft.<release>.mrpack` from the
   [latest release](https://github.com/ThePaperTrailTeam/TismCraftFarlands/releases/latest).
2. Open it in the [Modrinth App](https://modrinth.com/app) (+, Open file)
   or in [Prism Launcher](https://prismlauncher.org) (Add Instance, Import).
3. Give the instance 6 to 8 GB of memory.
4. Start the game.

The shaders are in the pack but off. Turn one on in Options, Video
Settings, Shader Packs. All three work with Distant Horizons.

## Quests

Press U, or use the Odyssey Quests button in the inventory, to open the
quest book. The questline has 154 quests in 7 chapters. It guides you
through the pack, and gives XP and items as rewards. The Guide chapter is
an in-game wiki: it explains the keys, graves, loot chests, seasons, voice
chat and the other systems of the pack.

| Chapter | What you do |
|---|---|
| Guide | 13 pages about the keys and the systems of the pack |
| Getting Started | Wood, iron, armor, a bed, a backpack, meals, seasons, storage, a waystone, diamonds and enchanting |
| Explore | Mountains, villages and towns, outposts, mage towers, ruins, YUNG's dungeons and mineshafts, temples, artifacts, ocean monuments, trial chambers, an ancient city |
| Arms and Classes | Runes, spell binding, class traders, and a line for each class from the first weapon to netherite gear; dodge roll, Simply Swords, jewelry and the Mythic Metals tiers |
| The Nether | Fortresses, keeps, lava fishing, Incendium castles and reactors, bastions, wither skulls, netherite and the Wither |
| Other Worlds | The Otherside and its Stalker, the Bumblezone and the Bee Queen, the Aether palace, and the Moon, Mars and Venus |
| Bosses and the End | The four bosses, illager forts and the new illagers, Friends and Foes bosses, the Warden, the 16 eyes, the dragon, End cities and an elytra |

`pack/quests.py` holds the questline. The build writes it to
`config/heracles` in the pack. The server reads the quests from its own
`config/heracles` folder, so install the same release on the server.
`tools/check-quest-ids.py` checks that each item, mob, structure and
dimension in the questline exists in the pack.

## Mods

### Optimization

| Mod | What it does |
|---|---|
| Fabulously Optimized 6.5.0 | The base pack: Sodium, Lithium, ModernFix, FerriteCore, Entity Culling, More Culling, ImmediatelyFast, Iris, Dynamic FPS |
| ServerCore | Lowers the view distance and mob caps when the server is under load |
| Noisium | Faster terrain generation |
| VMP | Better performance with many players |
| ScalableLux | Faster lighting |
| Alternate Current | Faster redstone |

### World generation and structures

| Mod | What it does |
|---|---|
| Tectonic | Huge mountains, deep valleys and big terrain shapes |
| Terralith | About 95 new biomes, made from vanilla blocks |
| Incendium | New Nether biomes, castles and bosses |
| Amplified Nether | A taller Nether |
| Nether Depths Upgrade | Fishing in lava, with new fish |
| Nullscape | New End islands and terrain |
| Distant Horizons | Draws the far terrain at a lower detail (LODs) |
| YUNG's Better Dungeons, Mineshafts, Strongholds, Desert Temples, Ocean Monuments, Nether Fortresses, Witch Huts, Bridges, Extras | Better versions of the vanilla structures |
| Towns and Towers | New villages and pillager towers |
| Dungeons and Taverns | Taverns, ruins and dungeons |
| Structory, Explorify, Moog's Voyager Structures | Small structures in all biomes |

### New dimensions

| Mod | What it does |
|---|---|
| Deeper and Darker | The Otherside, through a portal in the Ancient City |
| The Bumblezone | A dimension of bees and honey |
| Paradise Lost | The Aether: islands in the sky |
| Ad Astra | Rockets, the Moon and the planets |

### Progression

| Mod | What it does |
|---|---|
| Odyssey Quests | The quest book with the questline |
| End Remastered | 16 special eyes, found in dungeons and bosses, open the End |
| Mythic Metals | New ores, and tool and armor tiers |
| Bosses of Mass Destruction | 4 bosses with their own loot |
| Illager Invasion | New illagers and a raid boss |
| Artifacts | Rare items with effects, found in chests and mimics |
| Spelunkery | Mining tools and better caves |
| Farmer's Delight | Cooking and crops |
| Serene Seasons | Seasons that change the crops |
| Friends and Foes | Mobs from the mob votes |

### Weapons and playstyles

| Mod | What it does |
|---|---|
| Better Combat | Weapon swing animations and combos |
| Combat Roll | A dodge roll |
| Simply Swords | About 100 weapons |
| Wizards | Fire, frost and arcane magic |
| Paladins and Priests | A holy tank and a healer |
| Rogues and Warriors | Stealth, daggers, double axes |
| Archers | Bows and crossbows with skills |
| Jewelry | Rings and necklaces with stats |

### Vanilla+ and multiplayer

| Mod | What it does |
|---|---|
| Waystones | Fast travel between stones |
| Travelers Backpack | A backpack with tanks and tools |
| Tom's Simple Storage | A storage network in vanilla style |
| Lootr | Protects loot chests and shows which chests are opened |
| Shared Lootr | All players share one inventory in each loot chest |
| Just Player Heads | Players drop their head |
| VeinMiner | Mine a whole ore vein at once |
| Tree Harvester | Cut a whole tree at once |
| Xaero's Minimap and World Map | Maps and waypoints |
| Jade, EMI, AppleSkin | What you look at, recipes, food values |
| Just Zoom | Zoom with C |
| No Chat Restrictions | Turns chat on for restricted accounts |
| Universal Graves | Your items stay in a grave when you die |
| Explorer's Compass | Find a structure |
| Mouse Tweaks | Faster inventory work |
| Simple Voice Chat | Talk to players near you |

### Shaders and resource packs

| Pack | Notes |
|---|---|
| Complementary Reimagined | Shader, works with Distant Horizons |
| Complementary Unbound | Shader, works with Distant Horizons |
| BSL | Shader, works with Distant Horizons |
| Fresh Animations and its extensions | On by default. Mobs move with more life |
| Better Leaves | On by default. Bushy leaves |

### Not in the pack

| Mod | Why |
|---|---|
| C2ME | It froze the 2-core server three times |
| Krypton | Its login mixin fails with another mod |
| Supplementaries | All its 1.21.1 versions break Sodium 0.6 |
| Create | It has no Fabric version for 1.21.1 |

## Keys

The pack moves the keys that two mods share. These are the defaults on
the first start. Change them in Options, Controls.

| Key | Action |
|---|---|
| U | Quest book |
| C | Zoom |
| B | Travelers Backpack |
| K | Tom's Storage terminal |
| J | New Xaero waypoint |
| ; | Xaero waypoint list |
| O | Deeper and Darker elytra boost |
| M | Xaero world map |
| I | Mute voice chat |
| V | Voice chat menu (set push to talk there) |
| R | Combat roll |
| 0 | Ad Astra radio |
| , | Deeper and Darker transmit |
| . | Ad Astra suit flight |
| \ | Enlarge the minimap |

Space also lifts the Beehemoth, but only when you ride one. G also
changes the tab of a Simply Tooltips tooltip, but only when a tooltip is
open.

## Server

- Voice chat uses UDP port 24454.
- `pack/server-icon.png` is the server icon. Copy it into the server folder.
- The server has no Chunky. Distant Horizons 3.3.3 calls Chunky before
  Chunky has loaded, and the server stops. Pregenerate in a copy of the
  server without Distant Horizons, then copy the world.
- The pack keeps Moonlight at 1.21.1-3.8.5. Version 3.9.0 stops a
  dedicated server.
- The pack has Just Zoom, not the Zoomify of Fabulously Optimized.
  Simply Swords 1.70 cancels the FOV method of the game on each frame
  (Sweenus/SimplySwords#324). Zoomify then slows the mouse, but the view
  does not zoom. Just Zoom wraps the full method, so its zoom works.

## Build

The pack is a script, not a list of files. It starts from Fabulously
Optimized, adds the mods in `MODS` with their libraries from Modrinth, and
writes the pack:

```bash
python3 pack/build-pack.py mrpack
```

The server file list, and the install of it in a server folder:

```bash
python3 pack/build-pack.py server
```

```bash
python3 tools/install-mrpack-server.py dist/farlands.server.json dist/farlands.tismcraft.<release>.mrpack <server folder>
```

To update a server, stop it, make a backup, and run the same command with
the new release. The script first downloads all new mods. Then it replaces
the files of the pack and removes the files that the new release does not
have:

- It writes the list of the installed files to `.tismcraft-installed.json`
  in the server folder. Keep this file.
- It removes only files that are in this list. Your own mods and configs
  stay.
- If you edited a file that the new release does not have, the script keeps
  the file and prints its name.
- If you edited a config that the new release has, the script writes the
  config of the release over it.
- If there is no list, the script removes nothing. After the first install
  with a list, look for old mods and old quests, and remove them by hand.

The tests of this script use no network:

```bash
python3 -m unittest discover -s tests
```

`tools/draw-art.py` draws the icon and the banner. It uses only the Python
standard library.

The pack has Simple Modpack Update Checker. The title screen tells a
player to update when `version.toml` in this repository is not the
release of the installed pack. Change `RELEASE` in `pack/build-pack.py`
and `version.toml` in the same commit. The build stops if they differ.

The pack also has HailWall, on the server and on each client. The build
adds an empty marker mod, `tcfarlands_<release>`, to the client pack, and
the server config requires it. A player with another release, or with no
HailWall, cannot join. The kick message names the release of the server
and the download page.

## Credits

Each mod belongs to its author. The pack downloads each mod from Modrinth
and holds no mod files. The art, the scripts and the configs in this
repository are by Stiven Gjekaj.

## Licence

The scripts, the configs, the art, the text, and the documentation of TC's Farlands are under GPL-3.0-or-later. See [LICENSE](LICENSE). The licence does not apply to the mods in the pack. Each mod belongs to its author and has its own licence. The pack downloads each mod from Modrinth.
