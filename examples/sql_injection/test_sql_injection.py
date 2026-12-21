
import unittest

from vulnerable import create_database as create_vulnerable_database
from vulnerable import login as vulnerable_login

from fixed import create_database as create_fixed_database
from fixed import login as fixed_login


class SQLInjectionTests(unittest.TestCase):

    def test_vulnerable_login_accepts_valid_credentials(self):
        connection = create_vulnerable_database()
        self.assertTrue(
            vulnerable_login(connection, "admin", "admin123")
        )
        connection.close()

    def test_fixed_login_accepts_valid_credentials(self):
        connection = create_fixed_database()
        self.assertTrue(
            fixed_login(connection, "admin", "admin123")
        )
        connection.close()

    def test_fixed_login_rejects_invalid_password(self):
        connection = create_fixed_database()
        self.assertFalse(
            fixed_login(connection, "admin", "wrong-password")
        )
        connection.close()

    def test_fixed_login_rejects_sql_injection(self):
        connection = create_fixed_database()

        malicious_username = "' OR '1'='1' --"

        self.assertFalse(
            fixed_login(connection, malicious_username, "wrong-password")
        )

        connection.close()


if __name__ == "__main__":
    unittest.main()
