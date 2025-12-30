from src.db.connection import get_connection


def save_invoice(
    filename: str,
    amount: float | None,
    issue_date,
    status: str,
    raw_text: str
):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO invoices (filename, amount_due, issue_date, status, raw_text)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (filename, amount, issue_date, status, raw_text)
    )

    conn.commit()
    cur.close()
    conn.close()
