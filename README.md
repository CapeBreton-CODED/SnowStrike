# Snowstrike 2.1

Open **Snowstrike.html** in Chrome or Edge with graphics acceleration enabled. The file includes the game, 3D models, fonts and sound effects. You can play offline. Use the gear on the title screen to choose Easy, Normal or Hard, adjust camera shake or turn on low graphics.

## Host a game with friends

1. On this Windows PC, double-click **Host Online.cmd**. Keep its window open. If a host is already running, the launcher opens that session. You can also open [the host menu](http://127.0.0.1:8787/#online) in Chrome. To use your existing file-based locker instead, open **Snowstrike.html** in the same browser profile as before and select **Online**.
2. Type your player name, select **1v1**, **2v2**, or **4v4**, then choose **Create room**.
3. Click **Copy invite** and send the link to the people you want to play with. They open it in their browsers, enter their names, click **Join room**, then **Ready up**. Friends need no installation. A room code alone works on the same game server.
4. **Fill with AI** starts on for 2v2 and 4v4. New friends join the host’s side first, then the other team if yours is full. Pick **Easy**, **Normal** or **Hard** in **AI skill**. To change teams, click an opposing AI or an empty slot. Hosts can also swap with another player by clicking the arrows next to their name. Guests who move teams ready up again.
5. Click **Start match** when all your friends are in the room and ready. The AI takes any remaining slots at the start of the three-second countdown. Each player sees their own side in blue. Your gold ring identifies you.
6. After the match the host can select **Back to lobby** for another round. Everyone connected on the winning team earns one present. Unopened presents stay in the gift menu.
7. To shut down a shared session, double-click **Stop Online.cmd** in the same folder. Leave the PC on, awake, and connected while playing. Restarting creates a different public address, so copy a fresh invite.

| Mode | Total human players | Health per snowman |
| --- | ---: | ---: |
| Play AI | 1 | 18 |
| Online 1v1 | 2 | 18 |
| Online 2v2 | 1–4 | 30 |
| Online 4v4 | 1–8 | 54 |

**Play together against AI.** For two friends against two AI opponents, create a 2v2 room, invite a friend and leave both players on Glacier. In a 4v4 with two friends, AI fills two spots on your team and all four on the opposing team. You can also start a team game by yourself. Turn off **Fill with AI** to require a full human roster. Online 1v1 always starts with two people. The solo **Play AI** button still works offline.

AI players pack snowballs, seek fresh snow, move around cover, build walls, look for boosts, dodge, return shots and attack the other team’s snowman. They use the same movement, snow, damage and cooldown rules as humans. Difficulty affects aim, timing and reactions.

Teammates share snow, cover, the snowfall boost and one snowman. Each player carries three balls and has their own speed boost. Throws pass through teammates and can break walls on either side. Online focus zooms in while time runs normally. Esc opens a live menu. The battle continues while you are in the menu or on another tab.

## Get back into a match

If you lose connection during the countdown or battle, an **AI sub** takes control of your existing character in all online modes, even with AI fill off. Your name, outfit and team stay the same. The match keeps running. On return you take over with your character’s current position, ammo and effects. Your result includes the substitute’s actions. If the room host drops, another connected player becomes host.

- Leave the tab open for automatic retries. Refreshing also tries to restore your place.
- If you close the tab, open the game at the same address in the same browser profile and select **Online → Rejoin**. The shortcut is available for recent matches. You can also submit the original room invite through **Join room**. If you played through the standalone file, use that same file again.
- Reconnecting from a new tab needs browser storage. Each player’s private seat is tied to the browser they used. The room code alone cannot take over a player. Nobody can join a running game as a new player.
- If everyone disconnects, the room pauses for up to two minutes. As long as someone stays connected, your place remains reserved until the round ends. After the round, join the next lobby normally. Stopping the server closes all rooms.
- Choosing **Leave match** on purpose gives up your place. With AI fill on, AI stays in the match for you. With AI fill off or in a 1v1 duel, choosing **Leave match** cancels the round and returns the other players to the lobby.

## Internet access and saves

The supplied 64-bit Windows launcher uses Node.js 24 and a bundled Cloudflare client. The game server listens on the loopback interface on port 8787. A [Cloudflare Quick Tunnel](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/) gives the game a temporary, public HTTPS address. Anyone who knows it can load the game or create a room. Share your room invite only with people you want to join. Keep personal information out of player names. There is no account system or permanent hosted service.

Wins, locker items and preferences are stored by your browser for each file location or website. Use the same local address or game file for your own progress. A guest who opens a new temporary website address starts with a separate save. Guests who already have Snowstrike.html can paste the full invite into **Online → Join room** in their own local copy to keep using the file's save.

## Win a battle

Break the red snowman before your opponents break yours. A normal hit removes one point. Release a charged shot in the gold zone to deal two. Aim for the snowman's head over low cover or break a hole through a wall.

| Control | Action |
| --- | --- |
| W A S D or arrows | Move on your half of the field |
| Mouse | Aim at a player, snowman, wall block or patch of snow |
| Left mouse | Tap to throw. Hold and release when the bar reaches gold for double damage |
| Right mouse | Hold to zoom. Time slows in solo mode. Release to recharge focus |
| Q or E | Hold to curve around the left or right of a wall |
| Shift | Hold to lob. Combine with a curve to attack from an angle |
| R | Hold to pack snowballs underfoot, up to three |
| F | Hold as you move across fresh tiles. Release to turn the roll into a wall |
| Space | Dodge in the direction you are moving |
| C | Tap just before a hit to return the incoming ball toward your aim point |
| Tab | Hold to see snow depth, walls and positions |
| Esc or P | Pause or resume |
| M | Toggle sound during a duel |

The dotted sight shows the first impact if the targets stay where they are. Blue indicates ground or open space, amber indicates a wall, red indicates an opponent or their snowman and gold indicates a perfect throw. Lead a moving rival. A leg hit knocks them down for 2 seconds, a body hit for 2.5 and a head hit for 3. A brief recovery window prevents repeated knockdowns.

When **Incoming** appears, aim and tap C shortly before contact. The return window lasts 0.32 seconds. A successful return sends the ball back with double damage, even if you have no ammo. The move takes three seconds to recharge. You can curve or lob a return.

On touch screens, drag the left stick to move. Touch the field, drag to aim, then lift to throw. Hold the on-screen buttons to pack, build, focus, lob or curve. Landscape gives you a wider view.

## Use the snow

The field has 11 columns and 14 rows. All 154 tiles start with two layers. Packing a ball removes one layer. A missed throw adds a layer wherever it hits the ground inside the field, even if the tile is full. Natural snowfall restores one missing layer every eight seconds up to two. On the map, darker patches are depleted and gold patches have extra snow.

A roll consumes one layer on each fresh tile. Once the roll has four layers, it takes up to two on each new tile. The roll holds up to twelve. A translucent preview marks the proposed wall. Release F to build, or move farther back if there is no room. Unused snow returns to the tile beneath you.

Each block cracks on the first normal hit and breaks on the second. A perfect throw breaks it in one. Blocks above the hole fall into place.

Run through a lightning bolt to multiply throw speed by 1.45 or a snowflake to replenish your side four times faster. Both effects last 12 seconds.

## Presents and the locker

Every win adds one present. Open it after the match or from the gift icon on the title screen. The locker has 21 hat, coat and scarf colors including three starter items. You get a new color every time until the set is complete, then repeats become possible. All rewards are cosmetic.

| Rarity | Initial chance |
| --- | ---: |
| Common | 52% |
| Rare | 30% |
| Epic | 14% |
| Legendary | 4% |

When a tier runs out, its odds are distributed proportionally among the tiers that still have uncollected items. Progress and preferences use the browser's local storage. Keep using the same file location and browser profile. Moving the file, clearing browser data, or playing in private browsing can make your collection unavailable.

## Project and checks

The project includes solo AI and a server-authoritative multiplayer mode. The simulation runs at 120 updates per game second. The server sends snapshots over WebSockets at 24 updates per second and accepts player controls. The renderer uses Three.js and WebGL 2. The arena, characters and effects are generated in code. The sound effects are an original recording generated with Sound, split into cues at playback. The single-file build includes the licenses for Three.js and the bundled Barlow, Barlow Condensed and Changa One fonts.

With Node.js 24 and npm installed, run these commands from the source directory.

```powershell
npm ci
npm test
npm run build
```

The build creates Snowstrike.html and SnowstrikeHost.cjs in this folder. Run `npm start` for a loopback-only development host. It honors HOST and PORT. The public launcher always uses 127.0.0.1 on port 8787. A source-only rebuild needs the Windows host-tools directory from the playable package to start a public session. The bundled cloudflared 2026.12.2 Windows AMD64 executable is distributed under the Apache 2.0 license located in that folder. Chrome is required for the optional Playwright checks.

```powershell
node tests/view.mjs
node tests/duel.mjs
node tests/layout.mjs
node tests/defense.mjs
node tests/online.mjs
node tests/coop.mjs
```

The duel check uses a controlled frame clock to drive the regular game through browser controls. It checks a focused throw, rolls a wall, plays a duel, opens a present, equips it, and verifies the save after reload. The layout check captures desktop and emulated touch views. The defense check covers the back corner, tactical map, pause, defeat and rematch. Screenshots are saved under checks. The multiplayer test opens two Chrome contexts and connects enough additional socket clients to fill each team. The co-op test exercises AI fill, actual substitution during network loss, refreshed tabs and restored controls. Run `node tests/live.mjs`, `node tests/liveCoop.mjs` and `node --use-system-ca tests/liveTeams.mjs` only while hosting a public session for a real internet round trip. These tests create temporary test rooms on that server.
