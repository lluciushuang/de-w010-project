-- Initial database setup for PostgreSQL
-- This runs automatically when the database container starts

-- Create schema
CREATE SCHEMA IF NOT EXISTS public;


-- Grant permissions
GRANT ALL PRIVILEGES ON SCHEMA public TO dataeng;
GRANT ALL PRIVILEGES ON SCHEMA public TO dataeng;

-- Create extension for UUID support (if needed)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create db metabase
CREATE DATABASE metabase;

-- Log initialization
DO $$
BEGIN
    RAISE NOTICE 'Database initialized successfully';
END $$;

