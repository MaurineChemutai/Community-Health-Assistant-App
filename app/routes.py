from flask import Blueprint, request, render_template, redirect, url_for, session, jsonify, current_app
from .auth import register_user, authenticate
from .ai_utils import ask_openai_for_diagnosis
from .payments import create_payment_request, verify_payment

bp = Blueprint('routes', __name__)

@bp.route('/')
def index():
    if session.get('user'):
        return redirect(url_for('routes.dashboard'))
    return render_template('index.html')


@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        user_id = register_user(name, email, password)
        return redirect(url_for('routes.login'))
    return render_template('register.html')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = authenticate(email, password)
        if user:
            session['user'] = user
            return redirect(url_for('routes.dashboard'))
        return render_template('login.html', error='Invalid credentials')
    return render_template('login.html')

@bp.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('routes.login'))

@bp.route('/dashboard')
def dashboard():
    if not session.get('user'):
        return redirect(url_for('routes.login'))
    return render_template('dashboard.html', user=session.get('user'))

@bp.route('/symptom', methods=['GET', 'POST'])
def symptom():
    if not session.get('user'):
        return redirect(url_for('routes.login'))

    user = session.get('user')

    # ✅ use app’s shared db connection
    conn = current_app.get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT uses_count FROM users WHERE id=%s', (user['id'],))
    row = cur.fetchone()
    cur.close()
    conn.close()

    # Example logic: check if user has uses left
    if row and row['uses_count'] > 0:
        if request.method == 'POST':
            symptoms = request.form.get('symptoms')
            if not symptoms:
                return render_template('symptom.html', error='Please enter your symptoms.')
            diagnosis = ask_openai_for_diagnosis(symptoms)
            # Optionally, decrement uses_count here in the database
            return render_template('diagnosis.html', diagnosis=diagnosis)
        return render_template('symptom.html')
    else:
        return render_template('payment.html', error='No uses left. Please purchase more.'), 402
