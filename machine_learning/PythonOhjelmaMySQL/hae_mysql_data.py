import mysql.connector
import csv
from dotenv import load_dotenv
import os

# Ladataan ympäristömuuttujat .env-tiedostosta
load_dotenv()

# Luetaan tietokantayhteyden tiedot
db_host = os.getenv("DB_HOST")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_name = os.getenv("DB_NAME")
db_port = int(os.getenv("DB_PORT", 3306))

# Muodostetaan yhteys MySQL-tietokantaan
connection = mysql.connector.connect(
    host=db_host,
    user=db_user,
    password=db_password,
    database=db_name,
    port=db_port
)

# Luodaan kursori SQL-kyselyitä varten
cursor = connection.cursor()

# Suoritetaan SQL-kysely
cursor.execute("""
    SELECT timestamp, sensorvalue_s, sensorvalue_x,
           sensorvalue_y, sensorvalue_z
    FROM rawdata
""")

# Haetaan kaikki kyselyn palauttamat rivit
data = cursor.fetchall()

# Tallennetaan data CSV-tiedostoon
filename = "mittausdata_mysql.csv"

with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # CSV-tiedoston otsikot
    writer.writerow([
        "timestamp",
        "sensorvalue_s",
        "sensorvalue_x",
        "sensorvalue_y",
        "sensorvalue_z"
    ])

    # Kirjoitetaan mittaukset CSV-tiedostoon
    writer.writerows(data)

# Suljetaan tietokantayhteys
cursor.close()
connection.close()

# Tulostetaan yhteenveto
print("MySQL-haku onnistui!")
print("Haettuja mittauksia:", len(data))
print("Tallennettu:", filename)
