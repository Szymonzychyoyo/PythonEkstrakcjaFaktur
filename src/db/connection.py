import psycopg2


def get_connection():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="invoices",
        user="invoice_user",
        password="invoice_pass"
    )
