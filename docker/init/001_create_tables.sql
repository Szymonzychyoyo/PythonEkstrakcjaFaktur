CREATE TABLE IF NOT EXISTS invoices (
    id SERIAL PRIMARY KEY,
    filename TEXT NOT NULL,
    amount_due NUMERIC,
    issue_date DATE,
    status TEXT NOT NULL,
    raw_text TEXT,
    created_at TIMESTAMP DEFAULT now()
);
