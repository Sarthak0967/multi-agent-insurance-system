from utils.db import get_connection

policies = [
    ("LIC Jeevan Anand", "LIC"),
    ("LIC Tech Term", "LIC"),
    ("HDFC Life Click 2 Protect", "HDFC Life"),
    ("ICICI Pru iProtect Smart", "ICICI Prudential"),
    ("SBI Life eShield", "SBI Life")
]

conn = get_connection()
cur = conn.cursor()

for name, provider in policies:
    cur.execute(
        "INSERT INTO policiesdetails (name, provider) "
        "SELECT %s, %s WHERE NOT EXISTS "
        "(SELECT 1 FROM policiesdetails WHERE name = %s)",
        (name, provider, name),
    )

conn.commit()
cur.close()
conn.close()

print("Policies inserted!")
