# main.py
from matematika import *

NAMA_PEMBUAT = "GHIFAR"

if __name__ == "__main__":
    hasil1 = tambah(10, 5)
    hasil2 = kali(7, 3)

    print(f"Hasl dari 10 + 5 = {hasil1}")
    print(f"Hasl dari 7 * 3 = {hasil2}")

    print(f"Hasil PI: {PI}")
    print(f"Pembuat: {NAMA_PEMBUAT}")