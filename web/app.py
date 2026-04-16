from flask import Flask
import psycopg2
import os
import time
import sys

app = Flask(__name__)

def get_db_connection():
    max_retries = 5
    for attempt in range(max_retries):
        try:
            conn = psycopg2.connect(
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER', 'postgres'),
                password=os.environ.get('DB_PASSWORD', 'secret'),
                dbname=os.environ.get('DB_NAME', 'demo'),
                connect_timeout=3
            )
            print(f"Connected to database on attempt {attempt + 1}")
            return conn
        except psycopg2.OperationalError as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(2)
            else:
                print("Could not connect to database")
                sys.exit(1)

@app.route('/')
def home():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, message TEXT, time TIMESTAMP DEFAULT CURRENT_TIMESTAMP)')
    cur.execute("INSERT INTO visits (message) VALUES ('Docker Compose demo visit')")
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM visits")
    count = cur.fetchone()[0]
    cur.close()
    conn.close()
    return f'<html><body><h1>✅ Docker Compose is Working!</h1><p>Total visits: {count}</p><hr><small>YZV 322E - Applied Data Engineering</small></body></html>'

if __name__ == '__main__':
    print("Starting Flask app on port 5000...")
    app.run(host='0.0.0.0', port=5000)
