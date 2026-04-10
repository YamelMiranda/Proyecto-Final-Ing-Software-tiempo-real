from sensor import Sensor
from monitor import TrafficMonitor
from database import DatabaseManager
from events import EventManager


def main():
    monitor = TrafficMonitor()
    db = DatabaseManager()
    events = EventManager()

    sensores = [
        Sensor(f"Sensor-{i}", monitor, db, events)
        for i in range(1, 6)
    ]

    for sensor in sensores:
        sensor.start()

    for sensor in sensores:
        sensor.join()

    print("\nSimulación completada correctamente")


if __name__ == "__main__":
    main()