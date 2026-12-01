"""S13 · clinic — connect to the appointments database."""
import psycopg2  # PostgreSQL driver


class AppointmentStore:
    def __init__(self) -> None:
        self.conn = psycopg2.connect(
            host="db.clinic.internal",
            dbname="appointments",
            user="clinic_app",
            password="Tulip#2024!",
        )

    def count_today(self) -> int:
        with self.conn.cursor() as cur:
            cur.execute("SELECT count(*) FROM appointments WHERE day = CURRENT_DATE")
            return cur.fetchone()[0]
