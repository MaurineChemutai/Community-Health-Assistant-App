import pymysql
from flask import Flask

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        db="community_health",
        cursorclass=pymysql.cursors.DictCursor
    )

def create_app():
    app = Flask(__name__)
    app.secret_key = "your-secret-key"  # change this to something secure

    # register blueprints
    from .routes import bp as routes_bp
    app.register_blueprint(routes_bp)

    # attach db function so routes can call current_app.get_db_connection()
    app.get_db_connection = get_db_connection

    return app
