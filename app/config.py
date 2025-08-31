import os


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev')
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_USER = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '')
    MYSQL_DB = os.getenv('MYSQL_DB', 'community_health')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    INTASEND_API_KEY = os.getenv('INTASEND_API_KEY', '')