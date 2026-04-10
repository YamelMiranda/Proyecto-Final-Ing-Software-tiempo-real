class EventManager:
    def trigger_event(self, sensor_id, vehiculos, velocidad):
        if velocidad > 100:
            return "Exceso de velocidad"
        elif vehiculos > 50:
            return "Congestión"
        return "Normal"