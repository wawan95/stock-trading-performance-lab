
CREATE TABLE stocks (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(10) UNIQUE NOT NULL,
    company_name VARCHAR(100) NOT NULL,
    price NUMERIC(15, 2) NOT NULL
);

INSERT INTO stocks (symbol, company_name, price)
VALUES
    ('BBCA', 'Bank Central Asia', 9250),
    ('BBRI', 'Bank Rakyat Indonesia', 3850),
    ('TLKM', 'Telkom Indonesia', 2950),
    ('ASII', 'Astra International', 5100),
    ('BMRI', 'Bank Mandiri', 5200);
