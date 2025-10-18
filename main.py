import mysql.connector

def connect_rds(endpoint, port, username, password, dbname):
    conn = mysql.connector.connect(
        host=endpoint,
        port=port,
        user=username,
        password=password,
        database=dbname,
    )
    print("Connection successful!")
    conn.close()

# Example usage
connect_rds(
    "database-1.cleewukww25n.eu-north-1.rds.amazonaws.com",
    3306,
    "admin",
    "helloworld123",
    "test_db"
)

def create_database(endpoint, port, username, password):
    conn = mysql.connector.connect(
        host=endpoint,
        port=port,
        user=username,
        password=password
	)
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS test_db")
    print("Database created")
    cursor.close()
    conn.close()
    
# create_database(
#     "database-1.cleewukww25n.eu-north-1.rds.amazonaws.com",
#     3306,
#     "admin",
#     "helloworld123"
# )