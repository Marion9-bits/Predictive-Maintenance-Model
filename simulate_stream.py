import time
import random


def generate_sensor_event():
    return {
        "temperature": random.uniform(60, 100),
        "ambient_temp": random.uniform(20, 30),
        "pressure": random.uniform(20, 50),
        "load": random.uniform(0, 100),
        "vibration": random.uniform(1, 10),
        "rpm": random.randint(1000, 5000)
    }


def stream_data(interval=2):
    while True:
        yield generate_sensor_event()
        time.sleep(interval)