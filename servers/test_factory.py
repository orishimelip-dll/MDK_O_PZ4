import unittest
from servers.models import (
    AuditEventFactory,
    SelectEvent,
    InsertEvent,
    UpdateEvent,
    DeleteEvent,
)


class AuditEventFactoryTest(unittest.TestCase):

    def test_create_different_types(self):
        select = AuditEventFactory.create("select", "ivanov", "users")
        insert = AuditEventFactory.create("insert", "petrov", "orders")
        update = AuditEventFactory.create("update", "sidorov", "products")
        delete = AuditEventFactory.create("delete", "admin", "logs")

        self.assertIsInstance(select, SelectEvent)
        self.assertIsInstance(insert, InsertEvent)
        self.assertIsInstance(update, UpdateEvent)
        self.assertIsInstance(delete, DeleteEvent)

        self.assertNotEqual(type(select), type(insert))
        self.assertNotEqual(type(update), type(delete))

    def test_get_info(self):
        event = AuditEventFactory.create("delete", "admin", "logs")
        self.assertIn("DELETE", event.get_info())
        self.assertIn("admin", event.get_info())

    def test_unknown_type(self):
        with self.assertRaises(ValueError):
            AuditEventFactory.create("truncate", "hacker", "users")

    def test_available_types(self):
        types = AuditEventFactory.get_available_types()
        self.assertEqual(sorted(types), ["delete", "insert", "select", "update"])


if __name__ == "__main__":
    unittest.main()