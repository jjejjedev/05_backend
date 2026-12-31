from db.database import get_connection

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM public.items ORDER BY id")
        items = cur.fetchall()
        print(items)

