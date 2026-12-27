-- schema.sql

CREATE TABLE  brokers (
    id              BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    broker_name     TEXT NOT NULL,
    mc_number       TEXT NOT NULL UNIQUE,
    broker_phone    TEXT NOT NULL,
    broker_email    TEXT NOT NULL,
    status          TEXT NOT NULL DEFAULT 'not approved'
                    CHECK (status IN ('approved', 'not approved', 'do not use'))

);

CREATE TABLE loads (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    broker_id        BIGINT NULL REFERENCES brokers(id),
    load_number      TEXT NOT NULL UNIQUE,
    rate             NUMERIC(10, 2) NOT NULL CHECK (rate > 0),
    pickup_number    TEXT NOT NULL UNIQUE,
    shipper_name     TEXT NOT NULL,
    shipper_address  TEXT NOT NULL,
    receiver_name    TEXT NOT NULL,
    receiver_address TEXT NOT NULL,
    origin           TEXT NOT NULL,
    destination      TEXT NOT NULL,
    deadhead_miles   INTEGER NOT NULL DEFAULT 0 CHECK (deadhead_miles >= 0),
    loaded_miles     INTEGER NOT NULL CHECK (loaded_miles > 0),
    load_type        TEXT NOT NULL CHECK (load_type IN ('hazmat', 'non hazmat')),
    trailer_type     TEXT NOT NULL CHECK (trailer_type IN ('dry van', 'reefer', 'flatbed', 'step deck', 'lowboy', 'conestoga', 'double drop', 'tanker')),
    load_weight      NUMERIC(10, 2) NOT NULL CHECK (load_weight > 0),
    pickup_date      DATE NOT NULL,
    delivery_date    DATE NOT NULL,
    pickup_type      TEXT NOT NULL CHECK (pickup_type IN ('fcfs', 'by appointment')),
    delivery_type    TEXT NOT NULL CHECK (delivery_type IN ('fcfs', 'straight through', 'by appointment')),
    pickup_time      TIME NULL,
    delivery_time    TIME NULL
  
);

CREATE TABLE expenses (
    id               BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    load_id          BIGINT NOT NULL REFERENCES loads(id),
    expense_type     TEXT NOT NULL CHECK (expense_type IN ('fuel', 'toll', 'permits', 'lodge', 'repair')),
    expense_amount   NUMERIC(10, 2) NOT NULL CHECK (expense_amount > 0),
    expense_date     DATE NOT NULL,
    expense_notes    TEXT NULL
);