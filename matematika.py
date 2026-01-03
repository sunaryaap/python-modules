#module matematika

def tambah(a, b):
    """Menambahkan dua angka"""
    return a + b

def kurang(a, b):
    """Mengurangkan dua angka"""
    return a - b

def kali(a, b):
    """Mengkalikan dua angka"""
    return a * b

def bagi(a, b):
    """Membagikan dua angka"""
    if b!= 0:
        return a / b
    else:
        return "Error: Bilangan tidak boleh 0"
    
PI = 3.12145
NAMA_PEMBUAT = "Tim Matematika Seru"

if __name__ == "__main__":
    print("Program ini tidak bsa dijalankan sebagai module")
