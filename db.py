import os

import psycopg
from dotenv import load_dotenv

load_dotenv()
url = os.environ["DATABASE_URL"]

def check_broker(mc_number):
    with psycopg.connect(url) as conn:
        row = conn.execute(
            "SELECT id, broker_name, mc_number, status FROM brokers WHERE mc_number = %s",
            (mc_number,),
        ).fetchone()
    return row



def add_broker(broker_name, mc_number, broker_phone, broker_email, status):
    with psycopg.connect(url) as conn:
        conn.execute(
            "INSERT INTO brokers (broker_name, mc_number, broker_phone, broker_email, status) "
            "VALUES (%s, %s, %s, %s, %s)",
            (broker_name, mc_number, broker_phone, broker_email, status),
        )

def add_load(
    broker_id,
    load_number,
    rate,
    pickup_number,
    shipper_name,
    shipper_address,
    receiver_name,
    receiver_address,
    origin,
    destination,
    deadhead_miles,
    loaded_miles,
    load_type,
    trailer_type,
    load_weight,
    pickup_date,
    delivery_date,
    pickup_type,
    delivery_type,
    pickup_time,
    delivery_time,
):
    with psycopg.connect(url) as conn:
        conn.execute(
            "INSERT INTO loads ("
            "broker_id, load_number, rate, pickup_number, "
            "shipper_name, shipper_address, receiver_name, receiver_address, "
            "origin, destination, deadhead_miles, loaded_miles, "
            "load_type, trailer_type, load_weight, "
            "pickup_date, delivery_date, "
            "pickup_type, delivery_type, pickup_time, delivery_time"
            ") "
            "VALUES ("
            "%s, %s, %s, %s, "
            "%s, %s, %s, %s, "
            "%s, %s, %s, %s, "
            "%s, %s, %s, "
            "%s, %s, "
            "%s, %s, %s, %s"
            ")",
            (
                broker_id,
                load_number,
                rate,
                pickup_number,
                shipper_name,
                shipper_address,
                receiver_name,
                receiver_address,
                origin,
                destination,
                deadhead_miles,
                loaded_miles,
                load_type,
                trailer_type,
                load_weight,
                pickup_date,
                delivery_date,
                pickup_type,
                delivery_type,
                pickup_time,
                delivery_time,
            ),
        )

def view_loads():
    with psycopg.connect(url) as conn:
        rows = conn.execute(
            "SELECT loads.load_number, loads.pickup_date, loads.origin, "
            "loads.destination, loads.rate, "
            "coalesce(brokers.broker_name, 'No broker linked'), "
            "coalesce(brokers.mc_number, '-') "
            "FROM loads "
            "LEFT JOIN brokers ON brokers.id = loads.broker_id "
            "ORDER BY loads.pickup_date DESC"
        ).fetchall()
    return rows

def get_load_id(load_number):
    with psycopg.connect(url) as conn:
        row = conn.execute(
            "SELECT id FROM loads WHERE load_number = %s",
            (load_number,),
        ).fetchone()
    if row is None:
        return None
    return row[0]

def add_expense(load_id, expense_type, expense_amount, expense_date, expense_notes):
    with psycopg.connect(url) as conn:
        conn.execute(
            "INSERT INTO expenses (load_id, expense_type, expense_amount , expense_date, expense_notes) "
            "VALUES (%s, %s, %s, %s, %s)",
            (load_id, expense_type, expense_amount , expense_date, expense_notes),
        )

def get_load(load_number):
    with psycopg.connect(url) as conn:
        row = conn.execute(
            """
            SELECT loads.load_number, loads.pickup_date, loads.origin, loads.destination,
                   loads.rate, COALESCE(brokers.broker_name, 'No broker linked'),
                   COALESCE(brokers.mc_number, '-')
            FROM loads
            LEFT JOIN brokers ON loads.broker_id = brokers.id
            WHERE loads.load_number = %s
            """,
            (load_number,),
        ).fetchone()
    return row