"""The catalog has no live database connections; only the Vault API is real."""
import unittest
import app


class CatalogTests(unittest.TestCase):
    def test_inventory(self):
        inventory = app.inventory()
        self.assertEqual(len(inventory), 12)
        self.assertEqual(len(set(inventory.values())), 12)
        for name, value in inventory.items():
            self.assertTrue(name.isidentifier())
            self.assertGreaterEqual(len(value), 20)


if __name__ == '__main__':
    unittest.main()
