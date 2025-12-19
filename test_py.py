import unittest

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

class TestIsEven(unittest.TestCase):
    def test_even(self):
        self.assertTrue(is_even(2))  # Покрытие ветви True
        self.assertTrue(is_even(0))  # Покрытие граничного случая

    def test_odd(self):
        self.assertFalse(is_even(3))  # Покрытие ветви False
        self.assertFalse(is_even(-1)) # Покрытие отрицательного числа

if __name__ == '__main__':
    unittest.main()
