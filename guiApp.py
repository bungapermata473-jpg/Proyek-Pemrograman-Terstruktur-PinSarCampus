import tkinter as tk
from tkinter import ttk, messagebox
import service

class PinSarCampusApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PinSarCampus - Sistem Peminjaman Sarana Kampus")
        self.root.geometry("900x670")
        self.root.minsize(850, 620)

        self.selected_id = None

        # Tema Warna: Pink Salem Estetik
        self.bg_color = "#FCE4EC"       # Pink salem lembut
        self.panel_color = "#FFFFFF"    # Putih bersih
        self.btn_primary = "#D81B60"    # Pink fuchsia gelap
        
        self.root.configure(bg=self.bg_color)

        self.create_widgets()
        self.load_data_to_table()

    def create_widgets(self):
        style = ttk.Style()
        style.theme_use("clam")
        
        # Styling Tabel Treeview
        style.configure("Treeview", 
                        background="#FFF0F5", 
                        foreground="#333333", 
                        rowheight=25, 
                        fieldbackground="#FFF0F5",
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", 
                        background="#F8BBD0", 
                        foreground="#880E4F", 
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[('selected', '#F48FB1')])

        # Judul Utama
        title_label = tk.Label(self.root, text="SISTEM PEMINJAMAN SARANA KAMPUS (PINSARCAMPUS)", 
                               font=("Segoe UI", 14, "bold"), bg=self.bg_color, fg="#880E4F")
        title_label.pack(pady=12)

        # --- Frame Pencarian ---
        frame_cari = tk.LabelFrame(self.root, text=" Pencarian & Filter ", font=("Segoe UI", 10, "bold"), 
                                   bg=self.panel_color, fg="#880E4F", bd=2, relief="groove")
        frame_cari.pack(fill="x", padx=20, pady=5)

        tk.Label(frame_cari, text="Cari Barang:", bg=self.panel_color, font=("Segoe UI", 9)).pack(side="left", padx=10, pady=8)
        self.entry_cari = tk.Entry(frame_cari, width=35, font=("Segoe UI", 10))
        self.entry_cari.pack(side="left", padx=5, pady=8)

        btn_cari = tk.Button(frame_cari, text="Cari", bg=self.btn_primary, fg="white", font=("Segoe UI", 9, "bold"), width=9, command=self.aksi_cari, relief="flat")
        btn_cari.pack(side="left", padx=5)

        btn_reset = tk.Button(frame_cari, text="Reset", bg="#AD1457", fg="white", font=("Segoe UI", 9, "bold"), width=9, command=self.aksi_reset, relief="flat")
        btn_reset.pack(side="left", padx=5)

        # --- Frame Tabel ---
        frame_tabel = tk.Frame(self.root, bg=self.bg_color)
        frame_tabel.pack(fill="both", expand=True, padx=20, pady=8)

        columns = ("ID", "Nama Barang", "Jenis", "Status", "Tgl Pinjam", "Tgl Kembali")
        self.tree = ttk.Treeview(frame_tabel, columns=columns, show="headings", height=8)

        self.tree.heading("ID", text="ID")
        self.tree.heading("Nama Barang", text="Nama Barang")
        self.tree.heading("Jenis", text="Jenis")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Tgl Pinjam", text="Tanggal Pinjam")
        self.tree.heading("Tgl Kembali", text="Tanggal Kembali")

        self.tree.column("ID", width=70, anchor="center")
        self.tree.column("Nama Barang", width=190)
        self.tree.column("Jenis", width=110)
        self.tree.column("Status", width=95, anchor="center")
        self.tree.column("Tgl Pinjam", width=115, anchor="center")
        self.tree.column("Tgl Kembali", width=115, anchor="center")

        scrollbar = ttk.Scrollbar(frame_tabel, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Event klik tabel untuk memuat data ke form (Fitur Edit)
        self.tree.bind("<ButtonRelease-1>", self.pilih_data_tabel)

        # --- Frame Form Input & Edit Inventaris ---
        self.frame_form = tk.LabelFrame(self.root, text=" Form Input Inventaris Baru (Klik baris tabel di atas untuk Edit) ", 
                                        font=("Segoe UI", 10, "bold"), bg=self.panel_color, fg="#880E4F", bd=2, relief="groove")
        self.frame_form.pack(fill="x", padx=20, pady=10)

        # Baris 0: Nama & Jenis (Tanpa Kendaraan)
        tk.Label(self.frame_form, text="Nama Barang:", bg=self.panel_color, font=("Segoe UI", 9)).grid(row=0, column=0, sticky="w", padx=10, pady=6)
        self.entry_nama = tk.Entry(self.frame_form, width=28, font=("Segoe UI", 10))
        self.entry_nama.grid(row=0, column=1, padx=5, pady=6)

        tk.Label(self.frame_form, text="Jenis Sarana:", bg=self.panel_color, font=("Segoe UI", 9)).grid(row=0, column=2, sticky="w", padx=10, pady=6)
        # Opsi kendaraan sudah dihapus dari list
        self.combo_jenis = ttk.Combobox(self.frame_form, values=["Elektronik", "Ruangan", "Furniture"], width=26, state="readonly", font=("Segoe UI", 10))
        self.combo_jenis.grid(row=0, column=3, padx=5, pady=6)
        self.combo_jenis.current(0)

        # Baris 1: Tanggal Pinjam & Kembali (bisa diisi "-" jika belum pasti)
        tk.Label(self.frame_form, text="Tgl Pinjam (YYYY-MM-DD):", bg=self.panel_color, font=("Segoe UI", 9)).grid(row=1, column=0, sticky="w", padx=10, pady=6)
        self.entry_tgl_pinjam = tk.Entry(self.frame_form, width=28, font=("Segoe UI", 10))
        self.entry_tgl_pinjam.grid(row=1, column=1, padx=5, pady=6)
        self.entry_tgl_pinjam.insert(0, "-")

        tk.Label(self.frame_form, text="Tgl Kembali (YYYY-MM-DD):", bg=self.panel_color, font=("Segoe UI", 9)).grid(row=1, column=2, sticky="w", padx=10, pady=6)
        self.entry_tgl_kembali = tk.Entry(self.frame_form, width=28, font=("Segoe UI", 10))
        self.entry_tgl_kembali.grid(row=1, column=3, padx=5, pady=6)
        self.entry_tgl_kembali.insert(0, "-")

        # Baris 2: Status & Tombol Aksi
        tk.Label(self.frame_form, text="Status Peminjaman:", bg=self.panel_color, font=("Segoe UI", 9)).grid(row=2, column=0, sticky="w", padx=10, pady=6)
        self.combo_status = ttk.Combobox(self.frame_form, values=["Tersedia", "Dipelihara", "Dipinjam"], width=26, state="readonly", font=("Segoe UI", 10))
        self.combo_status.grid(row=2, column=1, padx=5, pady=6)
        self.combo_status.current(0)

        frame_btn = tk.Frame(self.frame_form, bg=self.panel_color)
        frame_btn.grid(row=2, column=2, columnspan=2, sticky="e", padx=5, pady=6)

        self.btn_simpan = tk.Button(frame_btn, text="Tambah Data", bg="#C2185B", fg="white", font=("Segoe UI", 9, "bold"), width=12, command=self.aksi_simpan_atau_update, relief="flat")
        self.btn_simpan.pack(side="left", padx=4)

        btn_hapus = tk.Button(frame_btn, text="Hapus", bg="#880E4F", fg="white", font=("Segoe UI", 9, "bold"), width=9, command=self.aksi_hapus, relief="flat")
        btn_hapus.pack(side="left", padx=4)

        self.btn_batal = tk.Button(frame_btn, text="Batal Edit", bg="#757575", fg="white", font=("Segoe UI", 9), width=9, command=self.reset_form, relief="flat")

    def load_data_to_table(self, data=None):
        for row in self.tree.get_children():
            self.tree.delete(row)
        
        if data is None:
            data = service.get_semua_inventaris()

        for item in data:
            self.tree.insert("", "end", values=(
                item["ID"],
                item["Nama Barang"],
                item["Jenis"],
                item["Status"],
                item["Tanggal Pinjam"],
                item["Tanggal Kembali"]
            ))

    def pilih_data_tabel(self, event):
        """Bagian untuk mengaktifkan mode EDIT saat baris tabel diklik."""
        selected_item = self.tree.selection()
        if not selected_item:
            return
        
        item_data = self.tree.item(selected_item)
        values = item_data['values']
        self.selected_id = str(values[0])
        
        # Masukkan data ke form input di bawah
        self.entry_nama.delete(0, tk.END)
        self.entry_nama.insert(0, values[1])
        self.combo_jenis.set(values[2])
        self.combo_status.set(values[3])
        
        self.entry_tgl_pinjam.delete(0, tk.END)
        self.entry_tgl_pinjam.insert(0, values[4])
        
        self.entry_tgl_kembali.delete(0, tk.END)
        self.entry_tgl_kembali.insert(0, values[5])
        
        # Ubah label dan tombol menjadi mode Edit
        self.frame_form.config(text=f" [ MODE EDIT ] - Ubah Data Inventaris ID: {self.selected_id} ")
        self.btn_simpan.config(text="Simpan Perubahan", bg="#AD1457")
        self.btn_batal.pack(side="left", padx=4)

    def aksi_simpan_atau_update(self):
        nama = self.entry_nama.get()
        jenis = self.combo_jenis.get()
        status = self.combo_status.get()
        tgl_pinjam = self.entry_tgl_pinjam.get()
        tgl_kembali = self.entry_tgl_kembali.get()

        try:
            if self.selected_id is None:
                service.tambah_inventaris(nama, jenis, status, tgl_pinjam, tgl_kembali)
                messagebox.showinfo("Sukses", "Data inventaris baru berhasil ditambahkan!")
            else:
                service.update_inventaris(self.selected_id, nama, jenis, status, tgl_pinjam, tgl_kembali)
                messagebox.showinfo("Sukses", f"Data inventaris dengan ID {self.selected_id} berhasil diperbarui!")
                self.reset_form()

            self.load_data_to_table()
            self.entry_nama.delete(0, tk.END)
            self.entry_tgl_pinjam.delete(0, tk.END)
            self.entry_tgl_pinjam.insert(0, "-")
            self.entry_tgl_kembali.delete(0, tk.END)
            self.entry_tgl_kembali.insert(0, "-")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def reset_form(self):
        self.selected_id = None
        self.frame_form.config(text=" Form Input Inventaris Baru (Klik baris tabel di atas untuk Edit) ")
        self.btn_simpan.config(text="Tambah Data", bg="#C2185B")
        self.btn_batal.pack_forget()
        self.entry_nama.delete(0, tk.END)
        self.entry_tgl_pinjam.delete(0, tk.END)
        self.entry_tgl_pinjam.insert(0, "-")
        self.entry_tgl_kembali.delete(0, tk.END)
        self.entry_tgl_kembali.insert(0, "-")
        self.combo_status.current(0)
        self.combo_jenis.current(0)

    def aksi_hapus(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih baris data pada tabel yang ingin dihapus!")
            return

        item_data = self.tree.item(selected_item)
        id_barang = item_data['values'][0]

        if messagebox.askyesno("Konfirmasi", f"Apakah Anda yakin ingin menghapus barang dengan ID {id_barang}?"):
            try:
                service.hapus_inventaris(str(id_barang))
                self.load_data_to_table()
                self.reset_form()
                messagebox.showinfo("Sukses", "Data berhasil dihapus!")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def aksi_cari(self):
        keyword = self.entry_cari.get()
        hasil = service.cari_inventaris(keyword)
        self.load_data_to_table(hasil)

    def aksi_reset(self):
        self.entry_cari.delete(0, tk.END)
        self.load_data_to_table()
        self.reset_form()

if __name__ == "__main__":
    root = tk.Tk()
    app = PinSarCampusApp(root)
    root.mainloop()