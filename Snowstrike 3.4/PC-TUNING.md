# Snowstrike PC tuning

## Try a faster refill

1. Open **Snowstrike.config.js** in Notepad. Keep it in the same folder as **Snowstrike.html**.
2. Change `"layerSeconds": 16` to `"layerSeconds": 4` and save. Keep the double quotes, commas and braces. Use plain numbers without units, comments or trailing commas.
3. Open **Snowstrike.html** in Chrome or Edge, or refresh it with **Ctrl+R**. Start a solo match. Throw a Ball and refill your Pack on a fresh tile. The empty rectangle should take four seconds to fill at normal snowfall.
4. Restore `16` and refresh again when finished.

For a private PC host, save the file beside **SnowstrikeHost.cjs**, restart the host and have players reload its game page. The host reads the file once on startup and sends its effective gameplay settings with the page. The permanent public server uses its own rules. The bundled phone apps skip the PC file.

To return to built-in settings, rename the file to **Snowstrike.config.backup.js** and refresh or restart. No rebuild is needed. The offline browser loads this file as JavaScript, so use only a copy you trust. The PC host accepts the original assignment with a JSON object and falls back to built-in values if it cannot read that format. Unknown keys and invalid numbers fall back to the built-in rules.

## Settings

| Section | What to adjust |
| --- | --- |
| `snow` | Seconds per layer and the Flurry refill multiplier. Tiles hold two layers. |
| `combat` | Head and leg stun times, body push distance in whole tiles, push animation duration, Balls dropped, hit protection time and wall blocks removed. A Pack holds three Balls. |
| `objective` | `health` starts at 18, `extraHealthPerTeammate` at 12 and `blockHealth` at 2. Solo and 1v1 have 18 HP, 2v2 has 30 and 4v4 has 54. |
| `repair` | `blocksPerHealth` costs three blocks per HP. Each push takes `pushSeconds` (0.6 seconds). `reach` sets the maximum wall distance from the snowman (3.7 world units). |
| `stats` | Percentage effects per equipped point. Speed adds 1% to movement, Strength adds 2% to rolling, and every `heightEvery` points (6) allows another row. Hit adds 0.8% to Ball speed and two percentage points to retention. Defense adds 1.5 percentage points to resistance. Intelligence adds 3% to XP. |
| `accuracy` | Ordinary throws have an 18% `driftChance`. Each Hit point reduces it by `reductionPerPoint` (0.8 percentage points) down to `minChance` (3%). `maxDrift` (0.44 world units) scales down inside `range` (20). Perfect throws and Returns never drift. |
| `loot` | Common, Rare, Epic, Legendary and Heirloom have relative weights of 52, 29, 13, 5 and 1. The game normalizes them to 100%. Zero disables a tier unless all five are zero, which restores default odds. |
| `xp` | Base XP for a `win` (50) and `loss` (20), plus XP required `perLevel` (100). |
| `movement` | Running, rolling, charging and dodge speeds, dodge duration and cooldown. |
| `ball` | Base speed, extra speed from charge and perfect throws, charge time, throw recovery, scoop time, Return window and cooldown, extra flight time for a lob. |
| `rolling` | Maximum snow carried into a wall and how much snow triggers double-layer pickup. |
| `bonus` | Effect duration, respawn time and Ball speed multiplier. |
| `ai` | Each difficulty has accuracy, speed, defense, strategy and perfect timing on a 0–100 scale. `pause` and `teamPause` are shot delays in seconds. |
| `cup` | Tournament length (1–12 rounds), starting skill for new profiles, difficulty step per round and skill changes after wins and losses. A saved rating takes precedence over `startingSkill`. Use a fresh browser profile to test that value. |

## Test the new features

Use a separate browser profile for tuning. Chest drops and XP persist even after you restore the configuration.

- **Repair** — Take damage, stand on the field side of the wall by your snowman, hold **F** and move toward the snowman. Three connected blocks restore 1 HP per completed push. Try changing `repair.pushSeconds` to 2 to inspect the animation. The similarly named `combat.pushSeconds` controls body knockback.
- **Gear** — Set the first four rarity weights to 0 and leave `Heirloom` at 1 to test a gold chest drop. A Common item has one bonus, and each higher tier adds one distinct bonus. The Common floor is `minPoints` (1). Each tier raises the floor by one. A random integer from 0 through `maxExtra` (1) is added to each bonus, capped at 6. The three equipped pieces can contribute up to 18 points to each stat.
- **Accuracy** — Set `driftChance` to 0 to disable drift, or to 100 with `reductionPerPoint` at 0 to force it on ordinary throws. Keep `maxDrift` above 0. The aiming line stays fixed because drift is rolled at release.
- **XP** — Equip Intelligence and finish a duel. At the default values, 10 Intelligence increases a 50 XP win to 65 XP and a 20 XP loss to 26 XP.

## Source builds

`npm run build` generates **Snowstrike.config.js** only when missing. To see new settings after a source update, rename your edited file, run the build, then copy your preferred values into the fresh file. Keep new tunable defaults in **src/config.js** or **src/ai-defaults.js** so a clean build includes them.
