
import os
import psycopg

conn = psycopg.connect(os.environ["DATABASE_URL"])

print("\nConnected to Thinkare database")
print("Existing tables:")

rows = conn.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'public'
      AND table_type = 'BASE TABLE'
    ORDER BY table_name
""").fetchall()

if rows:
    for row in rows:
        print("-", row[0])
else:
    print("No tables found")

conn.close()
