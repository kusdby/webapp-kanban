import json, os, sqlite3
from flask import Flask, request, jsonify, send_file

app = Flask(__name__, static_folder='.')
DB_PATH = os.environ.get('DB_PATH', '/data/kanban.db')

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS state (id INTEGER PRIMARY KEY, data TEXT)')
    conn.commit()
    conn.close()

def load_tasks():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.execute('SELECT data FROM state WHERE id=1')
    row = cur.fetchone()
    conn.close()
    if row and row[0]:
        return json.loads(row[0])
    return []

def save_tasks(data):
    conn = sqlite3.connect(DB_PATH)
    conn.execute('INSERT OR REPLACE INTO state (id, data) VALUES (1, ?)', (json.dumps(data),))
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(load_tasks())

@app.route('/api/tasks', methods=['POST'])
def post_tasks():
    body = request.get_json()
    if not isinstance(body, list):
        return jsonify({"error": "expected array"}), 400
    save_tasks(body)
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=80)
