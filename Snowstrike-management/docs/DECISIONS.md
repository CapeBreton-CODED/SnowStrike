# Decisions and superseded instructions

## D01 • health scales by team size

The early 15 HP proposal was superseded by the user's explicit choice to restore 18 / 30 / 54 HP by team size and keep three-block repair. Current source uses base health 18 and 12 per additional teammate. See src/config.js and tests/repairs.test.js. Preserve the team-size rule in future tuning work.

## D02 • hit location and equipment

The original generic knockdown request was refined to distinguish body pushback from head stun and add Hit and Defense rolls. Treat head and body impacts separately. Verify current leg behavior in src/battle.js before giving advice. Do not extrapolate a single stun duration to all impacts.

## D03 • persistent hosting and deferred transfer

The user chose a no-extra-billing hosted adaptation for the always-available game. A temporary PC tunnel remains an optional host path. A later request called for a movable local recovery copy while the domain and VPS were being prepared. Neither the hosting discussion nor a purchased server proves deployment or authorizes a cutover. Check the environment registry before planning server changes.

## D04 • preparation defaults are design choices

The War Page request defines the roster, gear, item and confirmation goals. The in-progress implementation chooses optional Snow Scoop, Ice Cleats or Catch Mitts plus a no-item option. It labels AI presets as 10, 35 or 75 and shows the calculated Glacier Cup rival level. Guest levels are supplied by clients. Account levels are derived server-side. Legacy hosts can start with implicit readiness. These are source observations, not independent user mandates. See src/warItems.js, src/warPage.js and account-service/engine.js.

## D05 • management takes priority

The migration directive supersedes the pending gameplay work for this operation. Preserve its uncommitted working state, avoid publication and record validation gaps. Use the official Snowstrike name in new work while preserving existing production identifiers. Keep game and management version numbers independent. Future authorized releases belong alongside existing numbered releases under the project root.

## D06 • War Page continuation after migration

The user resumed the War Page and requested three parallel reviews. This supersedes D05’s pause on development for this task. The public service, player records, backups and existing releases were outside this local delivery. The working build remains 3.5.0.

The development team chose to withdraw readiness when a player opens a picker, so an opponent cannot start the match while that player is changing gear. Only the editor must reconfirm a personal change. Roster, team and AI changes require renewed confirmation from all War Page players. Updated clients send the current roster and start versions. An earlier confirmation or start cannot override a later change. The server acknowledges each equipment edit privately. See tests/warProtocol.test.js and reports/war-page-20270101.json.
