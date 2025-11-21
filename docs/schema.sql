-- PostgreSQL schema definition
CREATE TABLE IF NOT EXISTS users_user (
    id SERIAL PRIMARY KEY,
    username VARCHAR(150) UNIQUE NOT NULL,
    email VARCHAR(254) UNIQUE,
    password VARCHAR(128) NOT NULL,
    is_email_verified BOOLEAN DEFAULT FALSE,
    api_rate_limit INT DEFAULT 1000
);

CREATE TABLE IF NOT EXISTS billing_creditpackage (
    id SERIAL PRIMARY KEY,
    name VARCHAR(64),
    credits_amount INT NOT NULL,
    price_cents INT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS billing_usercreditwallet (
    id SERIAL PRIMARY KEY,
    user_id INT UNIQUE REFERENCES users_user(id) ON DELETE CASCADE,
    current_credits INT DEFAULT 0,
    total_purchased INT DEFAULT 0,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS billing_credittransaction (
    id SERIAL PRIMARY KEY,
    wallet_id INT REFERENCES billing_usercreditwallet(id) ON DELETE CASCADE,
    tx_type VARCHAR(6),
    amount INT NOT NULL,
    balance_after INT NOT NULL,
    reason VARCHAR(255),
    meta JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS validation_emailvalidationrequest (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users_user(id) ON DELETE CASCADE,
    email VARCHAR(254) NOT NULL,
    source VARCHAR(32),
    ip_address INET,
    status VARCHAR(16),
    requested_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ
);
CREATE INDEX IF NOT EXISTS idx_validation_email ON validation_emailvalidationrequest(email);

CREATE TABLE IF NOT EXISTS validation_emailvalidationresult (
    id SERIAL PRIMARY KEY,
    request_id INT UNIQUE REFERENCES validation_emailvalidationrequest(id) ON DELETE CASCADE,
    syntax_valid BOOLEAN,
    mx_records TEXT[],
    smtp_connect BOOLEAN,
    inbox_exists BOOLEAN,
    catch_all_detected BOOLEAN,
    disposable BOOLEAN,
    domain_age_days INT,
    smtp_logs TEXT,
    deliverability_score INT,
    final_status VARCHAR(16),
    raw_payload JSONB DEFAULT '{}'::jsonb
);

CREATE TABLE IF NOT EXISTS validation_usagelog (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users_user(id) ON DELETE CASCADE,
    api_key_id INT REFERENCES api_apikey(id) ON DELETE SET NULL,
    email VARCHAR(254),
    credits_used INT,
    ip_address INET,
    status VARCHAR(16),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_usage_user ON validation_usagelog(user_id);
CREATE INDEX IF NOT EXISTS idx_usage_email ON validation_usagelog(email);

