CREATE TABLE matches (
  code TEXT PRIMARY KEY NOT NULL,
  owner TEXT NOT NULL UNIQUE,
  touched INTEGER NOT NULL,
  rev INTEGER NOT NULL,
  queue TEXT NOT NULL DEFAULT '',
  data TEXT NOT NULL
);
--> statement-breakpoint
CREATE INDEX matches_touched ON matches (touched);

