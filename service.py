from storage import muat_data, simpan_data

def get_semua_inventaris():
    """Mengambil seluruh data inventaris."""
    return muat_data()

def tambah_inventaris(nama, jenis, status="Tersedia", tanggal_pinjam="-", tanggal_kembali="-"):
    """Menambahkan inventaris baru dengan dukungan tanggal peminjaman."""
    if not nama.strip():
        raise ValueError("Nama barang tidak boleh kosong!")
    
    daftar = muat_data()
    new_id = f"INV{len(daftar) + 1:03d}"
    
    item_baru = {
        "ID": new_id,
        "Nama Barang": nama,
        "Jenis": jenis,
        "Status": status,
        "Tanggal Pinjam": tanggal_pinjam if tanggal_pinjam.strip() else "-",
        "Tanggal Kembali": tanggal_kembali if tanggal_kembali.strip() else "-"
    }
    
    daftar.append(item_baru)
    simpan_data(daftar)
    return item_baru

def update_inventaris(id_barang, nama, jenis, status, tanggal_pinjam, tanggal_kembali):
    """Memperbarui data inventaris yang sudah ada berdasarkan ID."""
    if not nama.strip():
        raise ValueError("Nama barang tidak boleh kosong!")
        
    daftar = muat_data()
    ditemukan = False
    
    for item in daftar:
        if item["ID"] == id_barang:
            item["Nama Barang"] = nama
            item["Jenis"] = jenis
            item["Status"] = status
            item["Tanggal Pinjam"] = tanggal_pinjam if tanggal_pinjam.strip() else "-"
            item["Tanggal Kembali"] = tanggal_kembali if tanggal_kembali.strip() else "-"
            ditemukan = True
            break
            
    if not ditemukan:
        raise ValueError("ID barang tidak ditemukan untuk di-update!")
        
    simpan_data(daftar)
    return True

def hapus_inventaris(id_barang):
    """Menghapus inventaris berdasarkan ID."""
    daftar = muat_data()
    daftar_baru = [item for item in daftar if item["ID"] != id_barang]
    
    if len(daftar_baru) == len(daftar):
        raise ValueError("ID barang tidak ditemukan!")
        
    simpan_data(daftar_baru)
    return True

def cari_inventaris(keyword):
    """Mencari barang berdasarkan nama, jenis, atau ID."""
    daftar = muat_data()
    keyword = keyword.lower()
    hasil = [
        item for item in daftar 
        if keyword in item["Nama Barang"].lower() or keyword in item["Jenis"].lower() or keyword in item["ID"].lower()
    ]
    return hasil