-- ============================================================================
-- Marketing Database Schema
-- ============================================================================
-- This database contains marketing campaigns, leads, and performance metrics

-- Campaigns table
CREATE TABLE IF NOT EXISTS campaigns (
    campaign_id SERIAL PRIMARY KEY,
    campaign_name VARCHAR(255) NOT NULL,
    campaign_type VARCHAR(100),
    start_date DATE NOT NULL,
    end_date DATE,
    budget DECIMAL(10, 2),
    status VARCHAR(50) DEFAULT 'active',
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Leads table
CREATE TABLE IF NOT EXISTS leads (
    lead_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    source VARCHAR(100),
    status VARCHAR(50) DEFAULT 'new',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Email Metrics table
CREATE TABLE IF NOT EXISTS email_metrics (
    metric_id SERIAL PRIMARY KEY,
    campaign_id INTEGER NOT NULL,
    sent_count INTEGER DEFAULT 0,
    open_count INTEGER DEFAULT 0,
    click_count INTEGER DEFAULT 0,
    bounce_count INTEGER DEFAULT 0,
    unsubscribe_count INTEGER DEFAULT 0,
    metric_date DATE DEFAULT CURRENT_DATE,
    CONSTRAINT fk_campaign_email FOREIGN KEY (campaign_id) 
        REFERENCES campaigns(campaign_id) ON DELETE CASCADE
);

-- Ad Spend table
CREATE TABLE IF NOT EXISTS ad_spend (
    spend_id SERIAL PRIMARY KEY,
    campaign_id INTEGER NOT NULL,
    platform VARCHAR(100),
    spend_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    impressions INTEGER DEFAULT 0,
    clicks INTEGER DEFAULT 0,
    CONSTRAINT fk_campaign_spend FOREIGN KEY (campaign_id) 
        REFERENCES campaigns(campaign_id) ON DELETE CASCADE
);

-- Conversions table
CREATE TABLE IF NOT EXISTS conversions (
    conversion_id SERIAL PRIMARY KEY,
    campaign_id INTEGER NOT NULL,
    lead_id INTEGER,
    conversion_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    conversion_type VARCHAR(100),
    conversion_value DECIMAL(10, 2),
    CONSTRAINT fk_campaign_conversion FOREIGN KEY (campaign_id) 
        REFERENCES campaigns(campaign_id) ON DELETE CASCADE,
    CONSTRAINT fk_lead_conversion FOREIGN KEY (lead_id) 
        REFERENCES leads(lead_id) ON DELETE SET NULL
);
