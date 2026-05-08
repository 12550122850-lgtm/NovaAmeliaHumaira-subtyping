from md5_hash import MD5hash
from sha1_hash import SHA1Hash
from sha256_hash import SHA256Hash
from sha512_hash import SHA512Hash
from hash_manager import HashManager

print("=== PROGRAM HASH STRING ===")

text = input("Masukan text : ")

print("\nPilih Algoritma Hash")
print("1. MD5")
print("2. SHA1")
print("3. SHA256")
print("4. SHA512")

pilihan = input("Masukkan pilihan : ")

if pilihan == "1":
    algorithm = MD5hash()

elif pilihan == "2":
    algorithm = SHA1Hash()

elif pilihan == "3":
    algorithm = SHA256Hash()

elif pilihan == "4":
    algorithm = SHA512Hash()

else:
    print("Pilihan tidak valid")
    exit()

manager = HashManager(algorithm)

hasil = manager.generate_hash(text)

print("\nText Asli :", text)
print("Hash Text :", hasil)