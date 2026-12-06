from datetime import datetime


class AuditLogger:

    _instance = None

    def __new__(cls):
        # Экземпляр создаётся только один раз за всё время работы приложения
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.logs = []      # список записей журнала
            cls._instance._counter = 0   # счётчик записей (для id)
        return cls._instance

    def log(self, event_type: str, message: str) -> dict:
        self._counter += 1
        record = {
            "id": self._counter,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "event_type": event_type.upper(),
            "message": message,
        }
        self.logs.append(record)
        return record

    def get_logs(self) -> list:
        return self.logs

    def get_stats(self) -> dict:
        stats = {}
        for record in self.logs:
            key = record["event_type"]
            stats[key] = stats.get(key, 0) + 1
        return stats

    def clear(self) -> None:
        self.logs.clear()
        self._counter = 0