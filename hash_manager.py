from abc import ABC, abstractmethod
import hashlib


# =========================================
# ABSTRACT CLASS
# =========================================
class HashAlgorithm(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def hash(self, text: str) -> str:
        pass


# =========================================
# SUBCLASS MD5
# =========================================
class MD5Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("MD5")

    def hash(self, text: str) -> str:
        return hashlib.md5(text.encode()).hexdigest()


# =========================================
# SUBCLASS SHA1
# =========================================
class SHA1Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("SHA1")

    def hash(self, text: str) -> str:
        return hashlib.sha1(text.encode()).hexdigest()


# =========================================
# SUBCLASS SHA256
# =========================================
class SHA256Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("SHA256")

    def hash(self, text: str) -> str:
        return hashlib.sha256(text.encode()).hexdigest()


# =========================================
# SUBCLASS SHA512
# =========================================
class SHA512Hash(HashAlgorithm):

    def __init__(self):
        super().__init__("SHA512")

    def hash(self, text: str) -> str:
        return hashlib.sha512(text.encode()).hexdigest()


# =========================================
# HASH MANAGER
# =========================================
class HashManager:

    def __init__(self, algorithm: HashAlgorithm):
        self.algorithm = algorithm

    def set_algorithm(self, algorithm: HashAlgorithm):
        self.algorithm = algorithm

    def generate_hash(self, text: str) -> str:
        return self.algorithm.hash(text)


# =========================================
# PROGRAM UTAMA
# =========================================
def main():

    print("===================================")
    print(" PROGRAM HASHING STRING PYTHON ")
    print("===================================")

    text = input("Masukkan text: ")

    print("\nPilih Algoritma Hash:")
    print("1. MD5")
    print("2. SHA1")
    print("3. SHA256")
    print("4. SHA512")

    pilihan = input("Masukkan pilihan: ")

    # =====================================
    # SUBTYPING / POLYMORPHISM
    # =====================================

    algorithm: HashAlgorithm

    if pilihan == "1":
        algorithm = MD5Hash()

    elif pilihan == "2":
        algorithm = SHA1Hash()

    elif pilihan == "3":
        algorithm = SHA256Hash()

    elif pilihan == "4":
        algorithm = SHA512Hash()

    else:
        print("Pilihan tidak valid!")
        return

    manager = HashManager(algorithm)

    hasil = manager.generate_hash(text)

    print("\n===================================")
    print("Algoritma :", algorithm.name)
    print("Text      :", text)
    print("Hash      :", hasil)
    print("===================================")


# =========================================
# MENJALANKAN PROGRAM
# =========================================
if __name__ == "__main__":
    main()