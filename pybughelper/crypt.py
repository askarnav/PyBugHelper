import hashlib
import secrets

class PyBug(Exception):
    pass


class CryptoTool:
    @staticmethod
    def hash_password(password):
        if not type(password) is str:
            raise PyBug('Value of Password needs to be an integer')
        salt = secrets.token_hex(16)
        combined = password + salt
        hashed = hashlib.sha256(combined.encode()).hexdigest()
        return f"{salt}:{hashed}"


    @staticmethod
    def verify_password(password, stored_hash):
        if not type(password) is str and type(stored_hash) is str:
            raise PyBug('Hash and Password should be of str Type')
        salt, hashed = stored_hash.split(":")
        combined = password + salt
        check_hash = hashlib.sha256(combined.encode()).hexdigest()
        return secrets.compare_digest(hashed, check_hash)

    @staticmethod
    def generate_token(length=32):
        if not type(length) is int:
            raise PyBug(f'Expected Type Integer Got {type(length).__name__} instead')
        return secrets.token_urlsafe(length)
