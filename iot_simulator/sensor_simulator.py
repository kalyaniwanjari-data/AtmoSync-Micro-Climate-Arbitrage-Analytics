
import random
import time
import json
from datetime import datetime

containers = {
    "Container_A": "Tomatoes",
    "Container_B": "Mangoes",
    "Container_C": "Bananas"
}


def generate_sensor_data():
    for container, product in containers.items():

        sensor_data = {
            "container_id": container,
            "product": product,
            "timestamp": datetime.now().isoformat(),
            "temperature": round(random.uniform(4, 15), 2),
            "humidity": round(random.uniform(60, 95), 2),
            "vibration": round(random.uniform(0.1, 2.0), 2)
        }

        if sensor_data["temperature"] > 12:
            risk_status = "High"
        elif sensor_data["temperature"] > 8:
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
