import re
from datetime import datetime

class UserChecker:
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Check if email format is valid"""
        if not email:
            return False
        email = email.strip()
        pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        return re.match(pattern, email) is not None

    @staticmethod
    def is_valid_username(name: str) -> bool:
        """Check username (3–20 chars, only letters/numbers/underscore)"""
        if not name:
            return False
        name = name.strip()
        pattern = r'^[A-Za-z0-9_]{3,20}$'
        return re.match(pattern, name) is not None

    @staticmethod
    def is_valid_phone(telephone: str) -> bool:
        """Check Egyptian phone number validity"""
        if not telephone or not telephone.isdigit():
            return False
        telephone = telephone.strip()
        pattern = r'^(?:20)?(10|11|12|15)\d{8}$'
        return re.match(pattern, telephone) is not None

    @staticmethod
    def is_valid_nid(nid: str) -> bool:
        """Check Egyptian national ID validity"""
        if not nid or not nid.isdigit() or len(nid) != 14:
            return False

       
        if nid[0] not in ['2', '3']:
            return False

       
        yy = int(nid[1:3])
        mm = int(nid[3:5])
        dd = int(nid[5:7])
        try:
            datetime.strptime(f"{yy:02d}-{mm:02d}-{dd:02d}", "%y-%m-%d")
        except ValueError:
            return False

        
        gov = int(nid[7:9])
        if not (1 <= gov <= 88):
            return False

        return True
