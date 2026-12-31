
import random
import time
import json
from datetime import datetime

containers = {
    "Container_A": {
    "product": "Tomatoes",
    "min_temp": 10,
    "max_temp": 15,
    "min_humidity": 85,
    "max_humidity": 95,
    "min_vibration": 0.1,
    "max_vibration": 1.0

    },
    "Container_B": {
        "product": "Mangoes",
        "min_temp": 10,
        "max_temp": 13,
        "min_humidity": 85,
        "max_humidity": 95,
        "min_vibration": 0.1,
        "max_vibration": 1.2
    },
    "Container_C": {
        "product": "Bananas",
        "min_temp": 13,
        "max_temp": 15,
        "min_humidity": 85,
        "max_humidity": 95,
        "min_vibration":0.1,
        "max_vibration":1.5
    }
}



def generate_sensor_data():
    for container, details in containers.items():
        product = details["product"]

        sensor_data = {
            "container_id": container,
            "product": product,
            "timestamp": datetime.now().isoformat(),
            "temperature": round(
    random.uniform(details["min_temp"], details["max_temp"]), 2
  ),
            "humidity": round(
    random.uniform(details["min_humidity"], details["max_humidity"]), 2
),
            "vibration": round(
    random.uniform(details["min_vibration"], details["max_vibration"]), 2
)
        }        # Simulate occasional sensor anomalies
        if random.random() < 0.10:
            sensor_data["temperature"] += round(random.uniform(3, 6), 2)

        if random.random() < 0.10:
            sensor_data["humidity"] -= round(random.uniform(5, 10), 2)

        if random.random() < 0.10:
            sensor_data["vibration"] += round(random.uniform(1, 3), 2)

        temperature = sensor_data["temperature"]
        humidity = sensor_data["humidity"]
        vibration = sensor_data["vibration"]

        if (
            temperature > details["max_temp"]
            or humidity > details["max_humidity"]
            or vibration > details["max_vibration"]
        ):
            risk_status = "High"

        elif (
            temperature >= details["max_temp"] - 1
            or humidity >= details["max_humidity"] - 2
            or vibration >= details["max_vibration"] - 0.2
        ):
            risk_status = "Medium"

        else:
            risk_status = "Low"

        sensor_data["risk_status"] = risk_status

        print(sensor_data)

        with open("data/raw/sensor_data.json", "a") as file:
            file.write(json.dumps(sensor_data) + "\n")


try:
    while True:
        generate_sensor_data()
        time.sleep(5)

except KeyboardInterrupt:
    print("\nSensor simulation stopped successfully.")
