import threading
import random
import time
from exceptions import SensorError


class Sensor(threading.Thread):
    def __init__(self, sensor_id, monitor, db, events):
        super().__init__()
        self.sensor_id = sensor_id
        self.monitor = monitor
        self.db = db
        self.events = events

    def run(self):
        for _ in range(5):
            try:
                vehiculos = random.randint(1, 100)
                velocidad = random.uniform(20, 140)

                if random.random() < 0.05:
                    raise SensorError("Fallo del sensor")

                evento = self.events.trigger_event(
                    self.sensor_id,
                    vehiculos,
                    velocidad
                )

                data = (self.sensor_id, vehiculos, velocidad, evento)

                self.monitor.add_data(data)
                self.db.save_reading(*data)

                print(
                    f"[{self.sensor_id}] "
                    f"{vehiculos} vehículos | "
                    f"{velocidad:.2f} km/h | "
                    f"{evento}"
                )

                time.sleep(1)

            except SensorError as e:
                print(f"Error en {self.sensor_id}: {e}")