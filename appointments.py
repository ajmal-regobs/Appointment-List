from datetime import datetime
from db import get_connection


def add_appointment(title: str, scheduled_at: datetime, notes: str | None = None) -> dict:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO appointments (title, scheduled_at, notes)
            VALUES (%s, %s, %s)
            RETURNING id, title, scheduled_at, notes, created_at
            """,
            (title, scheduled_at, notes),
        )
        row = cur.fetchone()
        conn.commit()
        return dict(row)


def remove_appointment(appointment_id: int) -> bool:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM appointments WHERE id = %s", (appointment_id,))
        deleted = cur.rowcount
        conn.commit()
        return deleted > 0


def list_appointments() -> list[dict]:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT id, title, scheduled_at, notes, created_at "
            "FROM appointments ORDER BY scheduled_at ASC"
        )
        return [dict(r) for r in cur.fetchall()]
