
import requests
import csv
import re

# HTTP-palvelimen osoite
url = "http://172.20.241.153/mittausdata.php"

# 1. HTTP-haku
response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.text

# 2. Datan käsittely
pattern = (
    r"Time:\s*(.*?)\s*-\s*Suunta:\s*(\d+)"
    r"\s*-\s*Sensor X:\s*(\d+)"
    r"\s*-\s*Sensor Y:\s*(\d+)"
    r"\s*-\s*Sensor Z\s*(\d+)"
)

measurements = re.findall(pattern, data)

# 3. CSV-tallennus
filename = "mittausdata.csv"

with open(filename, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Otsikot vastaavat tietokantasi sarakkeita
    writer.writerow([
        "timestamp",
        "sensorvalue_s",
        "sensorvalue_x",
        "sensorvalue_y",
        "sensorvalue_z"
    ])

    for measurement in measurements:
        writer.writerow(measurement)

print("HTTP-haku onnistui!")
print("Mittauksia:", len(measurements))
print("Tallennettu:", filename)
