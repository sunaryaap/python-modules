# main.py
import matematika

if __name__ == "__main__":
    hasil1 = matematika.tambah(10, 5)
    hasil2 = matematika.kali(7, 3)

    print(f"Hasl dari 10 + 5 = {hasil1}")
    print(f"Hasl dari 7 * 3 = {hasil2}")

    print(f"Hasil PI: {matematika.PI}")
    print(f"Pembuat: {matematika.NAMA_PEMBUAT}")