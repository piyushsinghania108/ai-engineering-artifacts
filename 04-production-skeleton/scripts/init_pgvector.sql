-- pgvector Database Initialization
-- ================================
-- Run this script to set up the vector store schema
-- Automatically executed on first docker-compose up

-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Create knowledge base table
CREATE TABLE IF NOT EXISTS documents (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source          TEXT NOT NULL,
    title           TEXT,
    content         TEXT NOT NULL,
    metadata        JSONB DEFAULT '{}',
    status          TEXT DEFAULT 'active' CHECK (status IN ('active', 'quarantined', 'deleted')),
    ingested_at     TIMESTAMPTZ DEFAULT NOW(),
    updated_at      TIMESTAMPTZ DEFAULT NOW(),
    embedding_model TEXT,
    chunk_count     INTEGER DEFAULT 0
);

-- Create chunks table with embeddings
CREATE TABLE IF NOT EXISTS document_chunks (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    document_id     UUID REFERENCES documents(id) ON DELETE CASCADE,
    chunk_index     INTEGER NOT NULL,
    text            TEXT NOT NULL,
    embedding       vector(3072),  -- Adjust dimension for your embedding model
    metadata        JSONB DEFAULT '{}',
    source          TEXT NOT NULL,
    created_at      TIMESTAMPTZ DEFAULT NOW()
);

-- Create HNSW index for fast approximate nearest neighbor search
-- Adjust parameters based on your dataset size and latency requirements
CREATE INDEX IF NOT EXISTS idx_chunks_embedding_hnsw 
    ON document_chunks 
    USING hnsw (embedding vector_cosine_ops)
    WITH (m = 16, ef_construction = 200);

-- Create index for metadata filtering
CREATE INDEX IF NOT EXISTS idx_chunks_metadata 
    ON document_chunks USING gin (metadata);

-- Create index for source filtering
CREATE INDEX IF NOT EXISTS idx_chunks_source 
    ON document_chunks (source);

-- Create index for document foreign key
CREATE INDEX IF NOT EXISTS idx_chunks_document_id 
    ON document_chunks (document_id);

-- Create audit log table
CREATE TABLE IF NOT EXISTS audit_logs (
    id              BIGSERIAL PRIMARY KEY,
    request_id      UUID NOT NULL,
    timestamp       TIMESTAMPTZ DEFAULT NOW(),
    service_name    TEXT NOT NULL,
    service_version TEXT,
    user_id_hash    TEXT,
    query_hash      TEXT,
    response_status TEXT,
    faithfulness    REAL,
    latency_ms      REAL,
    cost_usd        REAL,
    metadata        JSONB DEFAULT '{}'
);

-- Index on request_id for fast lookups
CREATE INDEX IF NOT EXISTS idx_audit_request_id ON audit_logs (request_id);

-- Index on timestamp for time-range queries
CREATE INDEX IF NOT EXISTS idx_audit_timestamp ON audit_logs (timestamp DESC);

-- Create user feedback table
CREATE TABLE IF NOT EXISTS user_feedback (
    id              BIGSERIAL PRIMARY KEY,
    request_id      UUID NOT NULL,
    timestamp       TIMESTAMPTZ DEFAULT NOW(),
    rating          INTEGER CHECK (rating BETWEEN 1 AND 5),
    thumbs          TEXT CHECK (thumbs IN ('up', 'down')),
    comment         TEXT,
    metadata        JSONB DEFAULT '{}'
);

CREATE INDEX IF NOT EXISTS idx_feedback_request_id ON user_feedback (request_id);
CREATE INDEX IF NOT EXISTS idx_feedback_timestamp ON user_feedback (timestamp DESC);

-- Create view for recent feedback summary
CREATE OR REPLACE VIEW feedback_summary AS
SELECT 
    DATE_TRUNC('hour', timestamp) as hour,
    COUNT(*) as total_feedback,
    AVG(rating) as avg_rating,
    COUNT(*) FILTER (WHERE thumbs = 'up') as thumbs_up,
    COUNT(*) FILTER (WHERE thumbs = 'down') as thumbs_down
FROM user_feedback
WHERE timestamp > NOW() - INTERVAL '7 days'
GROUP BY DATE_TRUNC('hour', timestamp)
ORDER BY hour DESC;
