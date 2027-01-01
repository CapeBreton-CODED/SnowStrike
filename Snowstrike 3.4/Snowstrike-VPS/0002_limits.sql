CREATE TABLE request_limits (
  bucket TEXT PRIMARY KEY NOT NULL,
  expires INTEGER NOT NULL,
  count INTEGER NOT NULL
);
--> statement-breakpoint
CREATE INDEX limit_expiry ON request_limits(expires);
