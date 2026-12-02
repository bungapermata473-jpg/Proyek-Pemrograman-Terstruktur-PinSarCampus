import unittest
import service
import storage

class TestPinSarCampus(unittest.TestCase):
    
    def setUp(self):
        """Persiapan data sampel sebelum pengujian."""
        storage.simpan_data([
            {"ID": "INV001", "Nama Barang": "Proyektor Epson", "Jenis": "Elektronik", "Status": "Tersedia", "Tanggal Pinjam": "2026-06-01", "Tanggal Kembali": "2026-06-03"},
            {"ID": "INV002", "Nama Barang": "Meja Rapat", "Jenis": "Furniture", "Status": "Tersedia", "Tanggal Pinjam": "-", "Tanggal Kembali": "-"}
        ])

    def test_muat_data(self):
        data = storage.muat_data()
        self.assertGreaterEqual(len(data), 2)
        self.assertEqual(data[0]["Nama Barang"], "Proyektor Epson")

    def test_tambah_inventaris_dengan_tanggal(self):
        item_baru = service.tambah_inventaris("Aula Utama", "Ruangan", "Tersedia", "2026-07-10", "2026-07-12")
        self.assertEqual(item_baru["Nama Barang"], "Aula Utama")
        self.assertEqual(item_baru["Tanggal Pinjam"], "2026-07-10")

    def test_update_inventaris(self):
        service.update_inventaris("INV002", "Meja Kayu Besar", "Furniture", "Dipinjam", "2026-12-05", "2026-12-07")
        data = storage.muat_data()
        updated_item = next(item for item in data if item["ID"] == "INV002")
        self.assertEqual(updated_item["Nama Barang"], "Meja Kayu Besar")
        self.assertEqual(updated_item["Tanggal Kembali"], "2026-12-07")

    def test_cari_inventaris(self):
        hasil = service.cari_inventaris("Proyektor")
        self.assertEqual(len(hasil), 1)
        self.assertEqual(hasil[0]["ID"], "INV001")

    def test_hapus_inventaris(self):
        service.hapus_inventaris("INV001")
        data = storage.muat_data()
        ids = [item["ID"] for item in data]
        self.assertNotIn("INV001", ids)

if __name__ == '__main__':
    unittest.main()