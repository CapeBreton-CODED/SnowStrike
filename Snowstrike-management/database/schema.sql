-- Snowstrike development knowledge. This application ID is 'SNWK'.
PRAGMA application_id = 1397643083;
PRAGMA user_version = 1;

CREATE TABLE IF NOT EXISTS sources (
    source TEXT PRIMARY KEY,
    digest TEXT NOT NULL,
    observed_utc TEXT NOT NULL
);

-- A stable source key and item key identify a logical record across edits.
-- A removed record becomes inactive, preserving decisions and their sources.
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL REFERENCES sources(source),
    item_key TEXT NOT NULL,
    category TEXT NOT NULL CHECK (category IN (
        'conversation','requirement','architecture','decision','source','asset',
        'milestone','issue','task','agent','handover','test','release','database',
        'dependency','environment','context','state','recovery','report')),
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    metadata TEXT NOT NULL CHECK (json_valid(metadata)),
    fingerprint TEXT NOT NULL,
    version INTEGER NOT NULL,
    observed_utc TEXT NOT NULL,
    active INTEGER NOT NULL CHECK (active IN (0,1)),
    UNIQUE(source,item_key,version)
);
CREATE UNIQUE INDEX IF NOT EXISTS one_active
    ON records(source,item_key) WHERE active=1;
CREATE INDEX IF NOT EXISTS by_kind ON records(category,active);
CREATE INDEX IF NOT EXISTS by_content ON records(fingerprint,active);
CREATE VIEW IF NOT EXISTS current_records AS SELECT * FROM records WHERE active=1;
CREATE VIEW IF NOT EXISTS tracked_files AS
    SELECT category, json_extract(metadata,'$.root') AS root,
           json_extract(metadata,'$.path') AS path, json_extract(metadata,'$.sha256') AS sha256,
           json_extract(metadata,'$.size') AS bytes, source, version
    FROM current_records WHERE category IN ('source','asset','release')
        AND json_extract(metadata,'$.size') IS NOT NULL;
CREATE VIEW IF NOT EXISTS duplicates AS
    SELECT sha256,count(*) AS copies FROM tracked_files
    GROUP BY sha256 HAVING copies>1 AND sha256 IS NOT NULL;
CREATE VIEW IF NOT EXISTS assignments AS
    SELECT item_key, title, json_extract(metadata,'$.owner') AS owner,
           json_extract(metadata,'$.status') AS status, version
    FROM current_records WHERE category='task';
CREATE VIEW IF NOT EXISTS decision_history AS
    SELECT source,item_key,title,body,active,version,observed_utc FROM records
    WHERE category='decision';
-- The indexer creates the optional search_fts virtual table if FTS5 is available.
