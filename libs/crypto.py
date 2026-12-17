from hashlib import sha256
from bcrypt import gensalt, hashpw, checkpw

from .abstraction import ICryptography

class PasslibCrypto(ICryptography):
    def __int__(self):
        pass


    def _sha256_hexdigest_bytes(self, password: str) -> bytes:
        return (
            sha256(password.encode())
            .hexdigest()
            .encode()
        )

    def encrypt(self, message: str) -> str:
        salt = gensalt(rounds=5)
        prehashed = self._sha256_hexdigest_bytes(message)
        hashed = hashpw(password=prehashed, salt=salt)

        return hashed.decode()

    def is_matching(self, source: str, target: str) -> bool:
        encoded = target.encode()
        prehashed = self._sha256_hexdigest_bytes(source)
        return checkpw(password=prehashed, hashed_password=encoded)