CREATE TABLE IF NOT EXISTS travel.chunks (
id text PRIMARY KEY, 
destination text NOT NULL, 
kind text NOT NULL,
content text NOT NULL, 
source text NOT NULL, 
url text,
embedding vector(384) NOT NULL, 
expires_at timestamptz NOT NULL);

CREATE TABLE IF NOT EXISTS travel.documents (
id TEXT PRIMARY KEY, 
content_hash TEXT NOT NULL, 
expires_at TIMESTAMPTZ NOT NULL
);
