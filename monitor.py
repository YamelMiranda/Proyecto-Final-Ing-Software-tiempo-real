import threading


class TrafficMonitor:
    def __init__(self):
        self.lock = threading.Lock()
        self.shared_data = []

    def add_data(self, data):
        with self.lock:
            self.shared_data.append(data)