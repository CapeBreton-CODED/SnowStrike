CREATE TABLE players (
  id TEXT PRIMARY KEY NOT NULL,
  name TEXT NOT NULL COLLATE NOCASE UNIQUE,
  secret_hash TEXT NOT NULL UNIQUE,
  rev INTEGER NOT NULL DEFAULT 0,
  progress TEXT NOT NULL,
  created INTEGER NOT NULL
);
--> statement-breakpoint
CREATE TABLE player_sessions (
  token_hash TEXT PRIMARY KEY NOT NULL,
  player_id TEXT NOT NULL REFERENCES players(id) ON DELETE CASCADE,
  expires INTEGER NOT NULL
);
--> statement-breakpoint
CREATE INDEX session_player ON player_sessions(player_id,expires);
--> statement-breakpoint
CREATE INDEX session_expiry ON player_sessions(expires);
--> statement-breakpoint
CREATE TABLE player_moves (
  player_id TEXT NOT NULL REFERENCES players(id) ON DELETE CASCADE,
  request_id TEXT NOT NULL,
  action TEXT NOT NULL,
  item_id TEXT,
  created INTEGER NOT NULL,
  rev INTEGER NOT NULL,
  PRIMARY KEY (player_id,request_id),
  UNIQUE (player_id,rev)
);
--> statement-breakpoint
CREATE INDEX solo_limit ON player_moves(player_id,action,created);
--> statement-breakpoint
CREATE TABLE online_results (
  match_id TEXT NOT NULL,
  player_id TEXT NOT NULL REFERENCES players(id) ON DELETE CASCADE,
  won INTEGER NOT NULL CHECK (won IN (0,1)),
  hits INTEGER NOT NULL CHECK (hits >= 0),
  throws INTEGER NOT NULL CHECK (throws >= 0),
  damage INTEGER NOT NULL CHECK (damage >= 0),
  xp INTEGER NOT NULL CHECK (xp >= 0),
  PRIMARY KEY (match_id,player_id)
);
--> statement-breakpoint
CREATE INDEX results_player ON online_results(player_id);
