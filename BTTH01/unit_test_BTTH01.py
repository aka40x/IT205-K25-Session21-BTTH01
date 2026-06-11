import unittest
import BTTH01

class TestMomoWallet(unittest.TestCase):
    def setUp(self):
        BTTH01.balance = 0

    def test_deposit_logic(self):
        BTTH01.deposit_logic(500000)
        self.assertEqual(BTTH01.balance, 500000)

    def test_transfer_insufficient(self):
        BTTH01.balance = 100000
        with self.assertRaises(RuntimeError):
            BTTH01.transfer_logic(200000, "0912345678")

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            BTTH01.deposit_logic(-1000)

if __name__ == "__main__":
    unittest.main()