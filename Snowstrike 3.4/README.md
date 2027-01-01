# Snowstrike 3.4.0

## Play on more than one device

1. Open **Account → Create account** from the main menu on the device with your best guest save. Pick a public name of 3 to 16 letters, digits or underscores.
2. Check **Copy this device’s guest progress** to bring over XP, lifetime wins, unopened chests and your locker. The guest save stays available after sign-out. Import happens only at creation. Guest saves from different devices do not merge.
3. Save the one-time **private sign-in code** in a password manager. Anyone with it can access or delete the account. No email or password reset is available. Share only room invites with your friends.
4. On your other device open **Account → Sign in** and enter the private code. Choose **Sync now** to refresh a device that is already open. Profiles auto-refresh when you return to the main menu. A device session lasts up to 30 days. At most 12 sessions remain signed in.
5. Tap the trophy or **Global leaderboard** for the top 25 players by online wins. Ties use fewer losses, higher snowman damage, more hits, then player name. Stats count signed-in player results, so a team victory can contribute several wins. Guests, imported progress, solo matches and private PC hosts stay outside the rankings. AI can cover a disconnect. Quitting deliberately gives up the seat.

Account gear, rolled bonuses, equipped outfit, XP, level and chests sync using the shared host. Solo results are reported by the game on this device. Online results come from the shared match server. Completed solo results queue on this device during an outage and retry after reconnect. Open or equip account gear while connected. The Glacier Cup run, AI skill and preferences are device-specific. **Account → Sign out** returns to guest mode. To remove the account and online results, choose **Delete account** and confirm with your code.

Use the public game, the bundled HTML file, or a 3.4 mobile app for account features. The separate Wi-Fi and temporary PC host websites use guest saves.

## Play together anytime

[Open the public Snowstrike lobby](https://snowstrike-arena.relaxedfoal513.chatgpt.site/#online) on a phone or PC. Save this address or scan **Snowstrike-Cloud.png**. The game runs on ChatGPT Sites. Your PC can be off. The lobby address stays the same while this Site remains published. Anyone with the link can play or create a room.

1. Enter a name, pick **1v1**, **2v2** or **4v4**, then choose **Create room**.
2. Choose **Copy invite** and send that room link to your friends. Friends can open the link in a browser or enter the eight-character code in **Online → Join room** in the app. Each guest chooses **Ready up**.
3. Choose **Start match**. Leave **Fill with AI** on for 2v2 or 4v4 if you want the remaining slots filled by bots.
4. For another round, use **Back to lobby**. A disconnected player's seat is covered by AI. To return, reopen the game on the same device and in the same browser. The service expires inactive rooms after about two minutes. Create a fresh room for the next session.

The Android app, iPhone project and standalone PC file use the same cloud server as the web game. Each app and browser keeps its own guest locker and tournament record. To keep your Android save, update the installed app in place. Cloud availability and response times depend on the hosting service and your connection.

## Play solo

Open **Snowstrike.html** in Chrome or Edge with graphics acceleration enabled. The game, models, fonts and sound effects are bundled for offline play. The title screen offers a single duel or a tournament. Use the gear to adjust camera shake or turn on low graphics.

### Choose a rival

Select **Difficulty** on the title screen to compare the AI's accuracy, speed, defense and strategy. Choose a preset, then select **Play AI**. The game remembers your choice.

| Difficulty | What to expect |
| --- | --- |
| Easy | A slower rival with less precise aim and longer pauses between throws. Practice timing a Return or building cover. |
| Normal | A mobile rival who dodges, builds cover and pressures your snowman. |
| Hard | Faster movement, more precise throws and stronger defensive decisions. Use cover and keep an eye on your Pack. |

For an online team match, the host chooses **AI skill** in the room. The Glacier Cup sets its own difficulty.

### Enter the Glacier Cup

1. Select **Tournament → Start tournament**. The opening screen shows your skill rating, wins, titles and the next rival's level out of 100.
2. Win three consecutive duels to take the cup. Each victory earns a chest. The next rival gets tougher as you advance from the opening round to the semifinal and final.
3. Check your rating change after each round. Wins raise your skill rating. Accurate throws and keeping your snowman healthy earn more points. A loss ends your run and lowers your rating, with accurate play softening the loss. Your rating carries into future tournaments.
4. To take a break, choose **Main menu** between rounds. The tournament button now shows your round number. Return there to resume on the same device and browser profile. Leaving during a duel lets you replay that round from the beginning.

## Test gameplay settings on PC

Open **Snowstrike.config.js** beside **Snowstrike.html** in a text editor. For a quick test, change `"layerSeconds": 16` to `"layerSeconds": 4`, save and refresh the game with **Ctrl+R**. Start a duel, throw a Ball and scoop a replacement. The next gray rectangle on that tile should fill in four seconds at normal snowfall.

The file also controls player stats, XP, chest odds, repairs, hit reactions, wall damage, snowman health, movement, Ball speed, accuracy, cooldowns, bonuses, AI presets and tournament scoring. Only edit the numeric values. Rename the file and reload to use built-in settings. The PC game still runs if the file is missing.

For a private match, restart the PC host after editing and ask everyone to reload its game page. The public cloud server keeps its own rules. The Android and iOS apps use bundled defaults for solo play. See [PC tuning](PC-TUNING.md) for all settings and the source build workflow.

## Play on a phone

**Android** — Transfer Snowstrike.apk to an Android 9 or newer phone with WebGL 2 and a current Android System WebView. Open it in Files and follow the installer. This is a locally test-signed build for sideloading. Both solo modes work offline. The app uses landscape orientation. Keep the same signing key for updates.

**iPhone** — Open the current HTTPS game link in Safari. Choose Share → Add to Home Screen, turn on Open as Web App where offered and tap Add. Launch it once online and allow the game to finish loading. The service worker caches the game for offline solo play. The browser or OS can clear this cache. The public Site uses the same address each day. The optional PC host changes addresses after a restart. See [Apple’s Home Screen instructions](https://support.apple.com/guide/iphone/open-as-web-app-iphea86e5236/27/ios/27). For a native iPhone build, see the included iOS project and its mobile/ios/README.md. That build requires Xcode and Apple signing.

**Online from either native app** — Select **Online**. The default **Snowstrike Cloud** option is ready for crossplay. No host PC, manual address or account is required. Connect using Wi-Fi or mobile data. Create a room or use a friend's code or full invitation. On a PC, open the public link or choose **Online** in **Snowstrike.html**. To use a separate PC host, use **Snowstrike Cloud · Change** with its HTTPS link. A new launch defaults to the cloud even if the old version remembered a temporary link.

## Touch controls

| Control | How to use it |
| --- | --- |
| Left stick | Drag in any direction. Move and aim with separate fingers. |
| Throw | Hold the gold button and slide to fine-tune aim. Release to throw. The bright **Now!** cue marks the double-damage window. Alternatively tap or drag directly on the arena and lift to fire. |
| Scoop | Hold on a tile with fresh snow to refill your Pack. It holds three Balls. |
| Wall | Hold while moving to gather snow. Release to build or push toward your damaged snowman to repair it. |
| Dodge and Return | Tap to dodge, or tap Return just before impact. Cooldown times appear on each button. |
| Focus | Tap to zoom. Tap again to leave focus. Solo time slows during focus. |
| Lob, Curve L, Curve R | Toggle a high arc and one curve direction. Tap an active modifier again to clear it. |
| Map and Pause | Tap the top left map button to toggle the tactical view. Tap the top right pause button to open the menu. |

The Settings menu offers three Throw sensitivity levels. Landscape gives the widest view. A browser can also use portrait mode. The native phone apps use landscape.

## Play on the same Wi-Fi

On the Windows host, double-click **Play on WiFi.cmd**. It starts a separate game server on the first private IPv4 connection with a default gateway, using port 8790. Keep the window open. Open the displayed HTTP address in the browser on the PC and each phone. Create a room and share the code. Close the window, press Ctrl+C or run **Stop WiFi.cmd** to stop it.

This option is for trusted home networks. Anyone able to reach that LAN address can load the game. The launcher makes no firewall or router changes. Local firewall rules or Wi-Fi client isolation can block devices. This address uses HTTP, so use the browser’s touch controls. The native phone apps, offline web installation, and browser features requiring a secure origin use the HTTPS game link instead. The Wi-Fi launcher and Internet launcher host separate rooms.

## Play with a controller

Connect a standard dual-stick gamepad to your phone or computer. Press a button or move a stick to switch to it. Each player uses their own game client. Touch, mouse and keyboard remain available. Controller settings include aim speed, dead zone, inverted vertical aim and vibration where the browser exposes it. When a controller disconnects, an unfinished shot is cancelled. Solo play pauses. In online play the live menu opens and the round continues.

| Xbox-style | PlayStation-style | Action |
| --- | --- | --- |
| Left stick | Left stick | Move |
| Right stick | Right stick | Aim |
| RT | R2 | Charge, release to throw |
| LT | L2 | Hold to focus |
| LB / RB | L1 / R1 | Hold to curve left or right |
| A | × | Dodge or confirm |
| B | ○ | Return a shot or go back |
| X | □ | Hold to scoop snow into your Pack |
| Y | △ | Hold and move to roll snow. Release to build or push toward your damaged snowman to repair it. |
| D-pad up / down | D-pad up / down | Toggle lob / map |
| D-pad left / right | D-pad left / right | Aim at the next visible opponent in that direction |
| Right stick click | R3 | Aim at the enemy snowman |
| Left stick click | L3 | Toggle sound |
| Menu | Options | Pause or resume |

Menus use the D-pad or left stick, with the bumpers cycling available controls. Scroll with the right stick. Select a text field to bring up the controller keyboard. A enters a character, X deletes, Y switches letter case, LB inserts a space, Menu commits and B cancels. Open Settings → Controller settings → Button guide to review the bindings. The game uses the standard Gamepad API and the native apps also read controller input directly.

## Optional PC hosting with a temporary link

1. On this Windows PC, double-click **Host Online.cmd**. Keep its window open until you see **Verified game link** and throughout the match. The first connection can take several minutes while the new address becomes reachable. The launcher retries automatically and opens the game after both HTTPS and secure multiplayer work. If a host is already running, the launcher opens that session. You can also open [the host menu](http://127.0.0.1:8787/#online) in Chrome. To use your existing file-based locker instead, open **Snowstrike.html** in the same browser profile as before and select **Online → Snowstrike Cloud · Change**. Use the suggested loopback address for the running PC host.
2. On the PC or phone, type your player name, select **1v1**, **2v2**, or **4v4**, then choose **Create room**.
3. Click **Copy invite** and send the link to the people you want to play with. They open it in their browsers, enter their names, click **Join room**, then **Ready up**. Friends need no installation. A room code alone works on the same game server.
4. **Fill with AI** starts on for 2v2 and 4v4. New friends join the host’s side first, then the other team if yours is full. Pick **Easy**, **Normal** or **Hard** in **AI skill**. To change teams, click an opposing AI or an empty slot. Hosts can also swap with another player by clicking the arrows next to their name. Guests who move teams ready up again.
5. Click **Start match** when all your friends are in the room and ready. The AI takes any remaining slots at the start of the three-second countdown. Each player sees their own side in blue. Your gold ring identifies you.
6. After the match the host can select **Back to lobby** for another round. Everyone connected on the winning team earns one chest. Unopened chests stay in your active account or guest save.
7. To shut down a shared session, double-click **Stop Online.cmd** in the same folder. Leave the PC on, awake, and connected while playing. Restarting creates a different public address, so copy a fresh invite.

**Phone shortcut** — After the launcher confirms it saved **Snowstrike-Online.png** for this session, scan that image with your phone to open the online menu. Friends on mobile data or another Wi-Fi network can use the same link. To get everyone into your specific room, send the link from **Copy invite**.

| Mode | Total human players | Health per snowman |
| --- | ---: | ---: |
| Play AI or Glacier Cup | 1 | 18 |
| Online 1v1 | 2 | 18 |
| Online 2v2 | 1–4 | 30 |
| Online 4v4 | 1–8 | 54 |

**Play together against AI.** For two friends against two AI opponents, create a 2v2 room, invite a friend and leave both players on Glacier. In a 4v4 with two friends, AI fills two spots on your team and all four on the opposing team. You can also start a team game by yourself. Turn off **Fill with AI** to require a full human roster. Online 1v1 always starts with two people. The solo **Play AI** button still works offline.

AI players seek fresh snow, refill their Packs, move around cover, build walls, look for boosts, dodge, return shots and attack the other team’s snowman. They use the same movement, snow, damage and cooldown rules as humans. Difficulty affects aim, movement speed, defense and strategy.

Teammates share snow, cover, the snowfall boost and one snowman. Each player has a separate Pack of up to three Balls and their own speed boost. Throws pass through teammates and can break walls on either side. Online focus zooms in while time runs normally. Esc opens a live menu. The battle continues while you are in the menu or on another tab.

## Get back into a match

If you lose connection during the countdown or battle, an **AI sub** takes control of your existing character in all online modes, even with AI fill off. Your name, outfit and team stay the same. The match keeps running. On return you take over with your character’s current position, Pack and effects. Your result includes the substitute’s actions. If the room host drops, another connected player becomes host.

- Leave the tab open for automatic retries. Refreshing also tries to restore your place.
- If you close the tab, open the game at the same address in the same browser profile and select **Online → Rejoin**. The shortcut is available for recent matches. You can also submit the original room invite through **Join room**. If you played through the standalone file, use that same file again.
- Reconnecting from a new tab needs browser storage. Each player’s private seat is tied to the browser they used. The room code alone cannot take over a player. Nobody can join a running game as a new player.
- If everyone disconnects, the room pauses for up to two minutes. As long as someone stays connected, your place remains reserved until the round ends. After the round, join the next lobby normally. Stopping the server closes all rooms.
- Choosing **Leave match** on purpose gives up your place. With AI fill on, AI stays in the match for you. With AI fill off or in a 1v1 duel, choosing **Leave match** cancels the round and returns the other players to the lobby.

## Internet access and saves

The public lobby works while your PC is off. For a separate, temporary game, the 64-bit Windows launcher uses Node.js 24 and a bundled Cloudflare client. The game server listens on the loopback interface on port 8787. A [Cloudflare Quick Tunnel](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/) gives the game a temporary, public HTTPS address. Anyone who knows it can load the game or create a room. Share your room invite only with people you want to join. Keep personal information out of player names. No account is required.

For guests, wins, XP, unopened chests, locker items, preferences and Glacier Cup progress are stored by your browser for each file location or website. Use the same local address or game file for your own progress. A guest who opens a new temporary website address starts with a separate save. Guests who already have Snowstrike.html can paste the full invite into **Online → Join room** in their own local copy to keep using the file's save.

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
| R | Hold to scoop snow underfoot, adding one Ball at a time to your Pack |
| F | Hold as you move across fresh tiles. Release to turn the roll into a wall |
| Space | Dodge in the direction you are moving |
| C | Tap just before a hit to return the incoming Ball toward your aim point |
| Tab | Hold to see snow depth, walls and positions |
| Esc or P | Pause or resume |
| M | Toggle sound during a duel |

The dotted sight shows the intended path against stationary targets. Each ordinary throw has an 18% base chance of drifting slightly at release. Drift is smaller up close. Perfect throws and Returns have no random drift. Blue indicates ground or open space, amber indicates a wall, red indicates an opponent or their snowman and gold indicates a perfect throw. Lead a moving rival.

When **Incoming** appears, aim and tap C shortly before contact. The return window lasts 0.32 seconds. A successful return sends the Ball back with double damage, even if your Pack is empty. The move takes three seconds to recharge. You can curve or lob a return.

### Aim for a specific hit

| Hit | Effect on the player | What happens to their Pack |
| --- | --- | --- |
| Body | The player moves one tile toward their own rear line. If a wall blocks the landing tile, one block breaks and the player lands on the tile beyond the wall when space permits. | The player drops one Ball on the landing tile. |
| Head | The player falls on the spot and is stunned for two seconds. | The player drops one Ball on the same tile. |
| Legs | The player falls on the spot and is stunned for two seconds. | The player keeps their Balls. |

The table shows unmodified hits. Defense can prevent the push or stun. If it does, you still drop the held Ball, even on a leg hit. When Defense fails, Hit gives a separate chance to keep a Ball on a head or body hit.

A dropped Ball adds one layer of snow to the tile, up to its two-layer limit. A full tile stays full and an empty Pack has nothing to drop. A short recovery window protects the player from immediate repeat hits. The rear boundary, snowman or a second wall can limit a push.

## Use the snow

Each of the 154 tiles starts with two layers. **Each full gray rectangle means one usable layer.** The next rectangle fills gradually as snow falls. A half-filled rectangle means that layer is halfway back. Wait for it to fill completely before scooping it. The tactical map also shows snow depth.

Your **Pack** holds up to three **Balls**. Scooping one Ball uses one layer underfoot. A missed throw adds a layer where the Ball lands, up to the two-layer limit. Snowfall restores one layer every 16 seconds, or every 4 seconds while the snowflake bonus is active.

A roll consumes one layer on each fresh tile. Once the roll has four layers, it takes up to two on each new tile. The roll holds up to twelve. A translucent preview marks the proposed wall. Release F to build, or move farther back if there is no room. Unused snow returns to the tile beneath you, up to its two-layer limit.

Each block cracks on the first normal hit and breaks on the second. A perfect throw breaks it in one. Blocks above the hole fall into place.

### Repair your snowman

Your snowman starts with **18 HP in solo or 1v1, 30 in 2v2 and 54 in 4v4**. Once it takes damage, use either of these methods.

- **Push an existing wall.** Stand against the field side of the guard wall near your snowman. Hold Roll (**F**, **Wall** on touch or **Y / △** on a controller) and move toward your snowman.
- **Bring fresh snow.** Hold Roll to gather at least three blocks. Keep holding and push the roll directly into your snowman.

Each 0.6-second push consumes three blocks from the connected wall or roll and restores 1 HP. Keep pushing for more repairs while you have enough snow. Your team can never exceed its starting HP.

### Pickups

Run through a lightning bolt to multiply throw speed by 1.45 or a snowflake to replenish your side four times faster. Both effects last 12 seconds.

## Chests, player stats and XP

Each win earns a chest. Open it after a match or from the title screen. Each chest rolls a rarity, then a design from that tier. Unowned designs take priority within a tier. If you own them all, you keep a separate copy with fresh random bonuses. The odds stay the same for every chest.

| Rarity | Chance per chest | Distinct bonuses | Points per bonus |
| --- | ---: | ---: | ---: |
| Common | 52% | 1 | 1–2 |
| Rare | 29% | 2 | 2–3 |
| Epic | 13% | 3 | 3–4 |
| Legendary | 5% | 4 | 4–5 |
| Heirloom (gold) | 1% | 5 | 5–6 |

Equip one hat, coat and scarf in **Locker**. Open **Player stats** to see the combined effects. The 24 designs include three starter pieces without bonuses. When you update an older save, previously unlocked nonstarter pieces receive a one-time random roll and your equipped outfit stays selected.

| Stat | Effect |
| --- | --- |
| Speed | +1% movement speed per point when running, charging or rolling. |
| Strength | +2% rolling speed per point. Every six points can raise your wall by one row, up to three extra rows, using the same snow. |
| Hit | Each point adds 0.8% Ball speed, reduces drift chance by 0.8 percentage points and adds two percentage points to your chance of keeping a Ball on eligible hits. |
| Defense | Each point adds 1.5 percentage points to your chance to resist a push or knockdown. A successful defense still drops the held Ball. |
| Intelligence | +3% match XP per point. |

Complete a match to earn **50 base XP for a win** or **20 for a loss**. Intelligence increases the award, rounded to the nearest whole XP. You start at level 1 and gain a level every 100 XP. Glacier Cup skill is tracked separately.

Keep the same file location and browser profile to retain your save. Moving the file, clearing browser data or playing in private browsing can make your collection unavailable.

## Project and checks

The project includes solo AI, the Glacier Cup and server-authoritative multiplayer. The simulation runs at 120 updates per game second. The cloud service accepts control messages over HTTPS and shares the newest committed state with each player. The client prioritizes changes of direction and actions, smooths motion between updates and predicts short stretches of Ball flight. The server resolves hits, damage and Pack contents. Optional PC hosts use WebSockets at 24 updates per second. The renderer uses Three.js and WebGL 2. The arena, characters and effects are generated in code. The sound effects are an original recording generated with Sound, split into cues at playback. The single-file build includes the licenses for Three.js and the bundled Barlow, Barlow Condensed and Changa One fonts.

With Node.js 24 and npm installed, run these commands from the source directory.

```powershell
npm ci
npm test
npm run build
```

The build creates **Snowstrike.html** and **SnowstrikeHost.cjs**. It writes **Snowstrike.config.js** when missing and preserves any existing copy. When adding tunable features, put the defaults and allowed ranges in **src/config.js** or the AI and Cup presets in **src/ai-defaults.js**. Rename your current config and rebuild to generate a fresh copy with all available settings.

Run `npm start` for a loopback-only development host. It honors HOST and PORT. The temporary public launcher always uses 127.0.0.1 on port 8787. A source-only rebuild needs the Windows host-tools directory from the playable package to start a public session. The bundled cloudflared 2026.12.2 Windows AMD64 executable is distributed under the Apache 2.0 license located in that folder. Chrome is required for the optional Playwright checks.

```powershell
node tests/view.mjs
node tests/duel.mjs
node tests/layout.mjs
node tests/defense.mjs
node tests/online.mjs
node tests/coop.mjs
node tests/mobile.mjs
node tests/phoneWeb.mjs
node tests/gamepad.mjs
```

After the game build, run `./mobile/android/build.ps1` in PowerShell to package and verify the Android APK with Android SDK 36, build tools 36.0.0 and a current JDK. The build uses a local test key kept in the Windows user's %LOCALAPPDATA%\Snowstrike\signing directory. The source and APK do not contain this signing key. The iOS project reads Snowstrike.html from the root of the extracted source package. Instructions for Xcode and IPA export are in mobile/ios/README.md.

For the hosted browser version, set the environment variable `SNOWSTRIKE_URL` to `https://snowstrike-arena.relaxedfoal513.chatgpt.site` and run `node tests/liveCloud.mjs`, `node tests/liveCoop.mjs` or `node tests/liveCrossplay.mjs`. These tests create their own temporary rooms. Unset the variable to discover the local tunnel for the WebSocket checks.

Use `node tests/cloudLatency.mjs src/cloud.js` to time direction changes and count received game states in a two-player test. Run `node tests/liveNativeCrossplay.mjs <Android-HTML> <iOS-HTML>` with the game files extracted from both packages to exercise the native message interfaces against the public server. These checks emulate the native interfaces and do not run Android or iOS. The deployment source lives in Snowstrike-Cloud. Keep worker/transport.js identical to src/cloud.js when rebuilding.

Run `node tests/liveCrossplay.mjs` with the public host active and Playwright WebKit installed to check a desktop Chrome player sharing a room with a touch-enabled WebKit player. The test opens the actual invite and confirms that both players see each other throw. Add `--chrome` for Chrome phone emulation.

The mobile checks exercise Chromium touch streams, offline launch and phone multiplayer settings. The controller tests use simulated standard Gamepad and native snapshots. Run `node tests/livePhone.mjs` with your public host running to check touch and controller actions across a shared game.

The duel check uses a controlled frame clock to drive the regular game through browser controls. It checks a focused throw, rolls a wall, plays a duel, opens a chest, equips its gear, and verifies the save after reload. The layout check captures desktop and emulated touch views. The defense check covers the back corner, tactical map, pause, defeat and rematch. Screenshots are saved under checks. The multiplayer test opens two Chrome contexts and connects enough additional socket clients to fill each team. The co-op test exercises AI fill, actual substitution during network loss, refreshed tabs and restored controls. Run `node tests/live.mjs`, `node tests/liveCoop.mjs` and `node --use-system-ca tests/liveTeams.mjs` only while hosting a public session for a real internet round trip. These tests create temporary test rooms on that server.
