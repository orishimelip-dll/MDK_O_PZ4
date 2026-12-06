import unittest
from servers.singleton import AuditLogger


class AuditLoggerTest(unittest.TestCase):

    def setUp(self):
        AuditLogger().clear()

    def test_one_instance(self):
        logger1 = AuditLogger()
        logger2 = AuditLogger()

        self.assertIs(logger1, logger2)
        self.assertEqual(id(logger1), id(logger2))

    def test_logs_shared_between_links(self):
        logger1 = AuditLogger()
        logger2 = AuditLogger()

        logger1.log("SELECT", "пользователь читал users")

        self.assertEqual(len(logger2.get_logs()), 1)
        self.assertEqual(logger2.get_logs()[0]["event_type"], "SELECT")


if __name__ == "__main__":
    unittest.main()