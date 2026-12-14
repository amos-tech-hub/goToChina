-- YardCurb D1 Database Schema
-- Apply locally:  npx wrangler d1 execute yardcurb-db --local --file=./schema.sql
-- Apply remotely: npx wrangler d1 execute yardcurb-db --remote --file=./schema.sql

CREATE TABLE IF NOT EXISTS users (
  id TEXT PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  credits INTEGER NOT NULL DEFAULT 2,
  creem_customer_id TEXT,
  creem_credit_account_id TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS generations (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL,
  area TEXT NOT NULL,
  style TEXT NOT NULL,
  elements_json TEXT NOT NULL,
  location_input TEXT,
  hardiness_zone TEXT,
  prompt_used TEXT NOT NULL,
  before_key TEXT,
  after_key TEXT,
  after_url TEXT,
  plan_json TEXT,
  reroll_used INTEGER NOT NULL DEFAULT 0,
  parent_id TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX IF NOT EXISTS idx_generations_user ON generations(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS orders (
  id TEXT PRIMARY KEY,
  provider TEXT NOT NULL,
  provider_order_id TEXT UNIQUE NOT NULL,
  user_id TEXT NOT NULL,
  pack_id TEXT NOT NULL,
  credits_added INTEGER NOT NULL,
  amount_cents INTEGER NOT NULL,
  currency TEXT NOT NULL DEFAULT 'USD',
  status TEXT NOT NULL DEFAULT 'paid',
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX IF NOT EXISTS idx_orders_user ON orders(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS share_boards (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  location_input TEXT,
  options_json TEXT NOT NULL,
  votes_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS rate_limits (
  key TEXT PRIMARY KEY,
  count INTEGER NOT NULL DEFAULT 0,
  window_start INTEGER NOT NULL
);
