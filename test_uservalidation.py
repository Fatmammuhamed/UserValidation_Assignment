import unittest
from user_checker import UserChecker

class TestUserChecker(unittest.TestCase):

    def test_email_standard_format(self):
        self.assertTrue(UserChecker.is_valid_email("user@example.com"))

    def test_email_missing_at(self):
        self.assertFalse(UserChecker.is_valid_email("userexample.com"))

    def test_email_invalid_tld(self):
        self.assertFalse(UserChecker.is_valid_email("user@mail.c"))

    def test_email_with_space(self):
        self.assertFalse(UserChecker.is_valid_email("user name@mail.com"))

    def test_email_empty(self):
        self.assertFalse(UserChecker.is_valid_email(""))

    
    def test_username_valid_pattern(self):
        self.assertTrue(UserChecker.is_valid_username("ramy_gomaa"))

    def test_username_too_short(self):
        self.assertFalse(UserChecker.is_valid_username("ab"))

    def test_username_with_symbol(self):
        self.assertFalse(UserChecker.is_valid_username("ramy@123"))

   
    def test_phone_valid_vodafone(self):
        self.assertTrue(UserChecker.is_valid_phone("01012345678"))

    def test_phone_invalid_prefix(self):
        self.assertFalse(UserChecker.is_valid_phone("01812345678"))

    def test_phone_with_letters(self):
        self.assertFalse(UserChecker.is_valid_phone("01012abc678"))

   
    def test_nid_valid_number(self):
        self.assertTrue(UserChecker.is_valid_nid("29812251234567"))

    def test_nid_invalid_century(self):
        self.assertFalse(UserChecker.is_valid_nid("19812251234567"))

    def test_nid_invalid_month(self):
        self.assertFalse(UserChecker.is_valid_nid("29813251234567"))

if __name__ == "__main__":
    unittest.main()
