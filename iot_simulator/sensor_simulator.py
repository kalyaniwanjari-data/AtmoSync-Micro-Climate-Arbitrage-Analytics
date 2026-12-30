
import random
import time
from datetime import datetime

containers = ["Container_A", "Container_B", "Container_C"]

def generate_sensor_data():
    for container in containers:
        sensor_data = {
            "container_id": container,
            "timestamp": datetime.now().isoformat(),
            "temperature": round(random.uniform(4, 15), 2),
            "humidity": round(random.uniform(60, 95), 2),
            "vibration": round(random.uniform(0.1, 2.0), 2)
        }

        print(sensor_data)

while True:
    generate_sensor_data()
    time.sleep(5)
