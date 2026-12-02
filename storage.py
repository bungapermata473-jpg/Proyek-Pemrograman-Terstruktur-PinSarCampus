import csv
import os

FILE_NAME = "Inventaris_pinarsampus.csv"

def inisialisasi_file():
    """Membuat file CSV dengan header lengkap jika belum ada."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Nama Barang", "Jenis", "Status", "Tanggal Pinjam", "Tanggal Kembali"])

def muat_data():
    """Membaca data inventaris dari file csv."""
    inisialisasi_file()
    daftar_inventaris = []
    try:
        with open(FILE_NAME, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if "Tanggal Pinjam" not in row:
                    row["Tanggal Pinjam"] = "-"
                if "Tanggal Kembali" not in row:
                    row["Tanggal Kembali"] = "-"
                daftar_inventaris.append(row)
    except Exception as e:
        print(f"Terjadi kesalahan saat memuat data: {e}")
    return daftar_inventaris

def simpan_data(daftar_inventaris):
    """Menyimpan seluruh data inventaris ke file csv."""
    try:
        with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
            fieldnames = ["ID", "Nama Barang", "Jenis", "Status", "Tanggal Pinjam", "Tanggal Kembali"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for item in daftar_inventaris:
                writer.writerow(item)
    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data: {e}")