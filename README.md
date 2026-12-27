# Load Tracker

A command-line app for tracking freight loads, brokers and expenses, built with Python and PostgreSQL.

## What it does
- Check whether a broker is approved, not approved, or do not use (by MC number)
- Add brokers
- Enter a load from a bill of lading (BOL), with pickup and delivery windows (FCFS or appointment)
- View past loads in a table
- Record expenses (fuel, toll, permits, lodging, repair) against a load

## Setup
1. Install PostgreSQL and create a database and user named `loadtracker`.
2. Run the table definitions in `schema.sql`.
3. Copy `.env.example` to `.env` and fill in your password.
4. Create a virtual environment and install the packages:
   ```
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
5. Run the app:
   ```
   python main.py
   ```

## Files
- `main.py`: the menu
- `db.py`: all database functions
- `schema.sql`: the tables

## Planned
Profit per load, linking loads to brokers later, and a Flask web version.