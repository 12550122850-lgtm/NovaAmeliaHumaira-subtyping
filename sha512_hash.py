import hashlib
from hash_algorithm import HashAlgorithm

class SHA512Hash(HashAlgorithm):

    def hash(self, text: str) -> str:
        return hashlib.sha512(text.encode()).hexdigest()