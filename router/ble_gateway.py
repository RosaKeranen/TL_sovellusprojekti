#!/usr/bin/env python3

import asyncio
import struct
import mysql.connector
from bleak import BleakClient, BleakScanner

# --------------------------------------------------
# BLE Configuration
# --------------------------------------------------

DEVICE_NAME = "OLLIN_LBS2_ADC"

# Vaihda tähän oman Nordic-servicen Characteristic UUID
MEASUREMENT_CHAR_UUID = "00001526-1212-efde-1523-785feabcd123"

# --------------------------------------------------
# MySQL Configuration
# --------------------------------------------------

MYSQL_HOST = "172.20.241.153"
MYSQL_DATABASE = "measurements"
MYSQL_USER = "rosolli"

# Suositeltavaa lukea salasana ympäristömuuttujasta
MYSQL_PASSWORD = "Tylypahka26"

# --------------------------------------------------
# Database
# --------------------------------------------------

def save_to_database(sensor_s, sensor_x, sensor_y, sensor_z):

    conn = mysql.connector.connect(
        host=MYSQL_HOST,
        database=MYSQL_DATABASE,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD
    )

    cursor = conn.cursor()


    cursor.execute(
    	"""
    	INSERT INTO rawdata
    	(
        	sensorvalue_s,
        	sensorvalue_x,
        	sensorvalue_y,
        	sensorvalue_z
    	)
    	VALUES (%s,%s,%s,%s)
    	""",
    	(
        	float(sensor_s),
        	float(sensor_x),
        	float(sensor_y),
        	float(sensor_z)
    	)
    )

    conn.commit()

    cursor.close()
    conn.close()

# --------------------------------------------------
# BLE Callback
# --------------------------------------------------

def notification_handler(sender, data):

    if len(data) != 8:
        print(f"Virheellinen paketin koko: {len(data)}")
        return

    s, x, y, z = struct.unpack("<HHHH", data)

    print(f"s={s}, x={x}, y={y}, z={z}")

    save_to_database(s, x, y, z)

# --------------------------------------------------
# Find device
# --------------------------------------------------

async def find_device():

    print("Scanning BLE devices...")

    devices = await BleakScanner.discover(timeout=10)

    for device in devices:

        if device.name == DEVICE_NAME:

            print(
                f"Found {device.name} "
                f"({device.address})"
            )

            return device

    return None

# ---------------------------------
# Connect and listen
# ---------------------------------

async def connect_and_listen():

    device = await find_device()

    if device is None:
        raise Exception("nRF5340 not found")

    async with BleakClient(device.address) as client:

        print("Connected")

        await client.start_notify(
            MEASUREMENT_CHAR_UUID,
            notification_handler
        )

        print("Waiting for notifications...")

        while client.is_connected:
            await asyncio.sleep(1)

# --------------------------------------------------
# Main
# --------------------------------------------------

async def main():

    while True:

        try:

            await connect_and_listen()

        except Exception as e:

            print(f"Connection error: {e}")

        print("Retrying in 5 seconds...")

        await asyncio.sleep(5)

# --------------------------------------------------

if __name__ == "__main__":
    asyncio.run(main())