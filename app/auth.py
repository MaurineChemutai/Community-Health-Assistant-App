from werkzeug.security import generate_password_hash, check_password_hash
import pymysql


def get_db_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        db='community_health',
        cursorclass=pymysql.cursors.DictCursor
    )


def register_user(name, email, password):
    conn = get_db_connection()
    cur = conn.cursor()
    pw_hash = generate_password_hash(password)
    cur.execute(
        'INSERT INTO users (name, email, password_hash) VALUES (%s,%s,%s)',
        (name, email, pw_hash)
    )
    conn.commit()
    user_id = cur.lastrowid  # Use lastrowid for pymysql
    conn.close()
    return user_id


def authenticate(email, password):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM users WHERE email=%s', (email,))
    user = cur.fetchone()
    conn.close()
    if user and check_password_hash(user['password_hash'], password):
        return user
    return None
