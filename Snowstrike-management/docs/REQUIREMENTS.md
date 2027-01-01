# Requirements from the original development thread

## Management migration boundaries

The latest Master Management Migration Directive governs this work. Preserve game files, mechanics, visuals, audio, controls, accounts, data compatibility, production APIs, platforms, servers and deployments. Keep the conversation and historical releases intact. Use isolated copies for builds, testing and restoration. Record findings in the backlog. A management migration does not authorize a game change.

## Ball, Pack and snow layers

The user named each projectile a Ball and the three-Ball inventory a Pack. A split grid has two snow layers per tile. Scooping consumes one layer. A rolling wall consumes more as it grows. Misses add snow at landing, subject to capacity. Two gray indicators show layers and refill progress. See src/battle.js, src/world.js and tests/layers.mjs. The current default is 16 seconds per layer in src/config.js.

## Snowman health and repair

The winning objective is to destroy the enemy snowman. Preserve 18 HP in solo and 1v1, 30 HP in 2v2 and 54 HP in 4v4. Pushing three snow blocks into a damaged friendly snowman restores 1 HP. Evidence includes the user's explicit correction, src/config.js objective and repair settings, src/battle.js and tests/repairs.test.js.

## Throws, hit zones and stat effects

Body impacts push a player back one tile and can break through a wall. Head impacts stun in place for two seconds by default. Dropped Balls return snow to the landing tile. Ordinary throws can drift and Hit improves accuracy, throw speed and retention. Defense can prevent displacement or stun while the Ball still drops. Speed affects movement, Strength affects wall construction and height, and Intelligence increases XP. Review src/battle.js, src/config.js, tests/accuracy.test.js and tests/battle.test.js.

## Chests, gear rarity and XP

Winning grants a chest. Gear rolls vary by rarity, with a default Heirloom chance of 1 percent. Hat, coat and scarf slots carry buffs. Current defaults award 50 XP for a win or 20 for a loss before Intelligence, with 100 XP per level. See src/gear.js, src/rewards.js, src/config.js and tests/rewards.test.js.

## AI difficulty and Glacier Cup

The user requested variable accuracy, speed, defensive choices and strategy plus an adaptive single-player tournament. src/ai-defaults.js defines Easy, Normal and Hard presets. src/cup.js computes round difficulty from skill and tournament progress. Player level and tournament skill are distinct.

## Online teams and crossplay

Support 1v1, 2v2 and 4v4, optional AI fill for team modes, substitution on disconnect and rejoining, alongside local AI play. Preserve keyboard and mouse, touch controls and controller support across appropriate platforms. The requested public game must work without keeping the owner's PC on. See tests/teams.test.js, tests/substitution.test.js and tests/rejoin.test.js. A local test does not validate physical-device crossplay.

## War Page ready check

The prior gameplay request asked for a pre-match War Page showing both team layouts, enemy levels, gear swaps, item selection and player confirmation. The user resumed the feature after migration. Local checks covered readiness changes, signed-in gear, guest levels, touch layouts, simulated controllers and rematches. Review reports/war-page-20270101.json for evidence and the remaining device and hosting checks before release.

## Accounts and startup backup

The user requested access across devices to accounts, gear, XP and global statistics. The local recovery database should catch up after downtime and start before Windows sign-in. Check the installed scheduled task independently from the installer. Never change the schedule or expose the recovery database during management work.
