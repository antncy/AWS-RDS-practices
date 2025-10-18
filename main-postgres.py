import psycopg2

conn = psycopg2.connect(
    host="database-2.cleewukww25n.eu-north-1.rds.amazonaws.com",
    port=5432,
    user='admin',
    password="helloworld123",
    dbname="database-2",
    sslmode='require'  # Use SSL for RDS
)

print("Connection successful!")
conn.close()