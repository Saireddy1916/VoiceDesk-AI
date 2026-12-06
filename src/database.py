import sqlite3
import pandas as pd

from pathlib import Path
from uuid import uuid4
from datetime import date


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "voicedesk.db"


def get_connection():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


# INITIALIZE DATABASE

def initialize_database():

    conn = get_connection()

    tables = [
        "doctors",
        "customers",
        "appointments",
        "faq",
        "availability"
    ]

    try:

        for table in tables:

            exists = conn.execute(
                """
                SELECT name FROM sqlite_master
                WHERE type='table' AND name=?
                """,
                (table,)
            ).fetchone()

            if not exists:

                df = pd.read_csv(DATA_DIR / f"{table}.csv")

                df.to_sql(
                    table,
                    conn,
                    if_exists="fail",
                    index=False
                )

        conn.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS unique_slot
            ON availability(slot_id)
        """)

        conn.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS unique_appointment
            ON appointments(appointment_id)
        """)

        conn.commit()

    finally:

        conn.close()

    return "Database initialized successfully"


# GET ALL DOCTORS

def get_doctors():

    conn = get_connection()

    try:

        return pd.read_sql_query(
            "SELECT * FROM doctors",
            conn
        )

    finally:

        conn.close()


# SEARCH DOCTORS

def search_doctors(specialization):

    conn = get_connection()

    try:

        return pd.read_sql_query(
            """
            SELECT * FROM doctors
            WHERE specialization LIKE ?
            OR doctor_name LIKE ?
            """,
            conn,
            params=(
                f"%{specialization}%",
                f"%{specialization}%"
            )
        )

    finally:

        conn.close()


# GET AVAILABLE APPOINTMENTS

def get_available_slots(doctor_id=None):

    conn = get_connection()

    query = """
        SELECT
            a.slot_id,
            a.doctor_id,
            d.doctor_name,
            d.specialization,
            a.date,
            a.time,
            a.status
        FROM availability a
        JOIN doctors d
        ON a.doctor_id = d.doctor_id
        WHERE a.status = 'Available'
        AND a.date >= ?
    """

    params = [date.today().isoformat()]

    if doctor_id:

        query += " AND a.doctor_id = ?"
        params.append(doctor_id)

    query += " ORDER BY a.date, a.time"

    try:

        return pd.read_sql_query(
            query,
            conn,
            params=params
        )

    finally:

        conn.close()


# REGISTER CUSTOMER

def register_customer(
    name,
    phone,
    email="",
    language="English"
):

    if not name.strip() or not phone.strip():

        raise ValueError("Name and phone are required")

    conn = get_connection()

    customer_id = "C" + uuid4().hex[:8].upper()

    try:

        conn.execute("BEGIN IMMEDIATE")

        existing = conn.execute(
            "SELECT customer_id FROM customers WHERE phone = ?",
            (phone,)
        ).fetchone()

        if existing:

            conn.commit()
            return existing["customer_id"]

        conn.execute(
            """
            INSERT INTO customers
            (
                customer_id,
                customer_name,
                phone,
                email,
                preferred_language
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                customer_id,
                name,
                phone,
                email,
                language
            )
        )

        conn.commit()

        return customer_id

    except Exception:

        conn.rollback()
        raise

    finally:

        conn.close()


# BOOK APPOINTMENT

def book_appointment(customer_id, slot_id):

    conn = get_connection()

    try:

        conn.execute("BEGIN IMMEDIATE")

        customer = conn.execute(
            "SELECT customer_id FROM customers WHERE customer_id = ?",
            (customer_id,)
        ).fetchone()

        if not customer:

            conn.rollback()

            return {
                "success": False,
                "message": "Customer not found"
            }

        slot = conn.execute(
            """
            SELECT * FROM availability
            WHERE slot_id = ?
            AND status = 'Available'
            AND date >= ?
            """,
            (slot_id, date.today().isoformat())
        ).fetchone()

        if not slot:

            conn.rollback()

            return {
                "success": False,
                "message": "Appointment slot unavailable"
            }

        appointment_id = "A" + uuid4().hex[:8].upper()

        conn.execute(
            """
            INSERT INTO appointments
            (
                appointment_id,
                customer_id,
                doctor_id,
                appointment_date,
                appointment_time,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                appointment_id,
                customer_id,
                slot["doctor_id"],
                slot["date"],
                slot["time"],
                "Confirmed"
            )
        )

        conn.execute(
            """
            UPDATE availability
            SET status = 'Booked'
            WHERE slot_id = ?
            """,
            (slot_id,)
        )

        conn.commit()

        return {
            "success": True,
            "appointment_id": appointment_id,
            "doctor_id": slot["doctor_id"],
            "date": slot["date"],
            "time": slot["time"],
            "message": "Appointment booked successfully"
        }

    except Exception:

        conn.rollback()
        raise

    finally:

        conn.close()


# GET APPOINTMENTS

def get_appointments():

    conn = get_connection()

    try:

        return pd.read_sql_query(
            """
            SELECT
                a.appointment_id,
                c.customer_name,
                d.doctor_name,
                d.specialization,
                a.appointment_date,
                a.appointment_time,
                a.status
            FROM appointments a
            JOIN customers c
            ON a.customer_id = c.customer_id
            JOIN doctors d
            ON a.doctor_id = d.doctor_id
            ORDER BY a.appointment_date DESC
            """,
            conn
        )

    finally:

        conn.close()


# GET FAQ KNOWLEDGE BASE

def get_faq():

    conn = get_connection()

    try:

        return pd.read_sql_query(
            "SELECT * FROM faq",
            conn
        )

    finally:

        conn.close()


# DASHBOARD STATISTICS

def get_statistics():

    conn = get_connection()

    try:

        return {

            "doctors": conn.execute(
                "SELECT COUNT(*) FROM doctors"
            ).fetchone()[0],

            "customers": conn.execute(
                "SELECT COUNT(*) FROM customers"
            ).fetchone()[0],

            "appointments": conn.execute(
                "SELECT COUNT(*) FROM appointments"
            ).fetchone()[0],

            "available_slots": conn.execute(
                """
                SELECT COUNT(*) FROM availability
                WHERE status = 'Available'
                AND date >= ?
                """,
                (date.today().isoformat(),)
            ).fetchone()[0],

            "confirmed_appointments": conn.execute(
                """
                SELECT COUNT(*) FROM appointments
                WHERE status = 'Confirmed'
                """
            ).fetchone()[0]

        }

    finally:

        conn.close()


# TEST DATABASE

if __name__ == "__main__":

    print("\nInitializing VoiceDesk AI Database...\n")

    print(initialize_database())

    print("\nDatabase Statistics:")

    for key, value in get_statistics().items():

        print(f"{key}: {value}")

    print("\nDatabase Ready!")
    