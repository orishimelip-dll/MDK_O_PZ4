from django.db import models

class AuditEvent:

    def __init__(self, user: str, table: str, query: str = ""):
        self.user = user
        self.table = table
        self.query = query

    def get_info(self) -> str:
        raise NotImplementedError("Метод get_info() должен быть переопределён")

    def __str__(self):
        return self.get_info()


class SelectEvent(AuditEvent):

    def get_info(self) -> str:
        return f"SELECT: пользователь '{self.user}' читал таблицу '{self.table}'"


class InsertEvent(AuditEvent):

    def get_info(self) -> str:
        return f"INSERT: пользователь '{self.user}' добавил запись в '{self.table}'"


class UpdateEvent(AuditEvent):

    def get_info(self) -> str:
        return f"UPDATE: пользователь '{self.user}' изменил запись в '{self.table}'"


class DeleteEvent(AuditEvent):

    def get_info(self) -> str:
        return f"DELETE: пользователь '{self.user}' удалил запись из '{self.table}'"


class AuditEventFactory:

    _registry = {
        "select": SelectEvent,
        "insert": InsertEvent,
        "update": UpdateEvent,
        "delete": DeleteEvent,
    }

    @classmethod
    def create(cls, event_type: str, user: str, table: str, query: str = "") -> AuditEvent:
        key = event_type.lower().strip()
        if key not in cls._registry:
            raise ValueError(f"Неизвестный тип события: {event_type}")
        return cls._registry[key](user, table, query)

    @classmethod
    def get_available_types(cls) -> list:
        return list(cls._registry.keys())