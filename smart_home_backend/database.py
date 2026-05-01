import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="smart_home",
        user="postgres",
        password="123456",  # đổi đúng mật khẩu của bạn
        port="5432"
    )