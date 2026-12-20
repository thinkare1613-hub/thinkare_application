
import os
import psycopg

database_url = os.getenv("DATABASE_URL")

if not database_url:
    print("ERROR: DATABASE_URL is missing")
    exit()

with psycopg.connect(database_url) as conn:
    with conn.cursor() as cur:

        cur.execute("""
            SELECT current_database(),
                   current_user,
                   current_schema()
        """)
        print("Database details:", cur.fetchone())

        cur.execute("""
            SELECT to_regclass('public.users'),
                   to_regclass('public.roles')
        """)
        print("Required tables:", cur.fetchone())

        cur.execute("""
            SELECT table_schema, table_name
            FROM information_schema.tables
            WHERE table_name IN ('users', 'roles')
            ORDER BY table_schema, table_name
        """)
        print("Tables found:")
        for row in cur.fetchall():
            print(row)
