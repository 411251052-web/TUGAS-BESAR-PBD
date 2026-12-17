
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from decimal import Decimal, InvalidOperation

import repository as repo


class AplikasiTokoATK:

    def __init__(self, root):

        self.root = root
        self.root.title("Aplikasi CRUD Data Barang - Toko ATK")
        self.root.geometry("1200x700")
        self.root.minsize(1000, 600)

        self.id_terpilih = None

        # Variabel input
        self.nama = tk.StringVar()
        self.kategori = tk.StringVar()
        self.merek = tk.StringVar()
        self.harga_beli = tk.StringVar()
        self.harga_jual = tk.StringVar()
        self.stok = tk.StringVar()
        self.satuan = tk.StringVar()
        self.lokasi_rak = tk.StringVar()
        self.tanggal_masuk = tk.StringVar()
        self.pencarian = tk.StringVar()

        self.buat_tampilan()
        self.muat_data()

    def buat_tampilan(self):

        # Judul aplikasi
        judul = tk.Label(
            self.root,
            text="APLIKASI PENGELOLAAN DATA BARANG TOKO ATK",
            font=("Arial", 17, "bold"),
            bg="#1F4E78",
            fg="white",
            pady=15
        )

        judul.pack(fill="x")

        # Frame utama
        utama = tk.Frame(self.root, padx=15, pady=10)
        utama.pack(fill="both", expand=True)

        # =========================
        # FORM INPUT
        # =========================

        frame_form = ttk.LabelFrame(
            utama,
            text="Form Data Barang",
            padding=10
        )

        frame_form.pack(fill="x", pady=5)

        # Baris pertama
        ttk.Label(frame_form, text="Nama Barang").grid(
            row=0, column=0, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.nama,
            width=30
        ).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Kategori").grid(
            row=0, column=2, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.kategori,
            width=25
        ).grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Merek").grid(
            row=0, column=4, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.merek,
            width=25
        ).grid(row=0, column=5, padx=5, pady=5)

        # Baris kedua
        ttk.Label(frame_form, text="Harga Beli").grid(
            row=1, column=0, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.harga_beli,
            width=30
        ).grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Harga Jual").grid(
            row=1, column=2, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.harga_jual,
            width=25
        ).grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Stok").grid(
            row=1, column=4, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.stok,
            width=25
        ).grid(row=1, column=5, padx=5, pady=5)

        # Baris ketiga
        ttk.Label(frame_form, text="Satuan").grid(
            row=2, column=0, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.satuan,
            width=30
        ).grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(frame_form, text="Lokasi Rak").grid(
            row=2, column=2, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.lokasi_rak,
            width=25
        ).grid(row=2, column=3, padx=5, pady=5)

        ttk.Label(frame_form, text="Tanggal Masuk").grid(
            row=2, column=4, sticky="w", padx=5, pady=5
        )

        ttk.Entry(
            frame_form,
            textvariable=self.tanggal_masuk,
            width=25
        ).grid(row=2, column=5, padx=5, pady=5)

        ttk.Label(
            frame_form,
            text="Format tanggal: YYYY-MM-DD"
        ).grid(row=3, column=4, columnspan=2, sticky="w")

        # =========================
        # TOMBOL CRUD
        # =========================

        frame_tombol = tk.Frame(utama)
        frame_tombol.pack(fill="x", pady=10)

        ttk.Button(
            frame_tombol,
            text="Tambah",
            command=self.tambah_data
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Ubah",
            command=self.ubah_data
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Hapus",
            command=self.hapus_data
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Bersihkan",
            command=self.bersihkan_form
        ).pack(side="left", padx=5)

        # =========================
        # PENCARIAN
        # =========================

        frame_cari = ttk.LabelFrame(
            utama,
            text="Pencarian Barang",
            padding=10
        )

        frame_cari.pack(fill="x", pady=5)

        ttk.Label(
            frame_cari,
            text="Nama / Kategori / Merek:"
        ).pack(side="left", padx=5)

        ttk.Entry(
            frame_cari,
            textvariable=self.pencarian,
            width=35
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_cari,
            text="Cari",
            command=self.cari_data
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_cari,
            text="Tampilkan Semua",
            command=self.muat_data
        ).pack(side="left", padx=5)

        # =========================
        # TABEL DATA
        # =========================

        frame_tabel = ttk.LabelFrame(
            utama,
            text="Daftar Data Barang",
            padding=10
        )

        frame_tabel.pack(fill="both", expand=True, pady=5)

        kolom = (
            "id",
            "nama",
            "kategori",
            "merek",
            "harga_beli",
            "harga_jual",
            "stok",
            "satuan",
            "lokasi",
            "tanggal"
        )

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )

        judul_kolom = {
            "id": "ID",
            "nama": "Nama Barang",
            "kategori": "Kategori",
            "merek": "Merek",
            "harga_beli": "Harga Beli",
            "harga_jual": "Harga Jual",
            "stok": "Stok",
            "satuan": "Satuan",
            "lokasi": "Lokasi Rak",
            "tanggal": "Tanggal Masuk"
        }

        lebar = {
            "id": 45,
            "nama": 130,
            "kategori": 120,
            "merek": 100,
            "harga_beli": 95,
            "harga_jual": 95,
            "stok": 55,
            "satuan": 65,
            "lokasi": 75,
            "tanggal": 100
        }

        for kolom_id in kolom:

            self.tabel.heading(
                kolom_id,
                text=judul_kolom[kolom_id]
            )

            self.tabel.column(
                kolom_id,
                width=lebar[kolom_id],
                anchor="center"
            )

        # Scrollbar horizontal
        scroll_x = ttk.Scrollbar(
            frame_tabel,
            orient="horizontal",
            command=self.tabel.xview
        )

        self.tabel.configure(xscrollcommand=scroll_x.set)

        self.tabel.pack(fill="both", expand=True)
        scroll_x.pack(fill="x")

        # Klik data pada tabel
        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_data
        )

        # Status aplikasi
        self.status = tk.Label(
            utama,
            text="Siap.",
            anchor="w",
            fg="green"
        )

        self.status.pack(fill="x", pady=5)

    # =========================
    # VALIDASI INPUT
    # =========================

    def ambil_input(self):

        nama = self.nama.get().strip()
        kategori = self.kategori.get().strip()
        merek = self.merek.get().strip()
        satuan = self.satuan.get().strip()
        lokasi = self.lokasi_rak.get().strip()
        tanggal = self.tanggal_masuk.get().strip()

        if not nama or not kategori or not satuan:
            raise ValueError(
                "Nama barang, kategori, dan satuan wajib diisi."
            )

        try:
            harga_beli = Decimal(self.harga_beli.get())
            harga_jual = Decimal(self.harga_jual.get())

            if not harga_beli.is_finite() or not harga_jual.is_finite():
                raise ValueError()

            if harga_beli < 0 or harga_jual < 0:
                raise ValueError()

        except (InvalidOperation, ValueError):
            raise ValueError(
                "Harga beli dan harga jual harus berupa angka "
                "yang valid dan tidak boleh negatif."
            )

        try:
            stok = int(self.stok.get())

            if stok < 0:
                raise ValueError()

        except ValueError:
            raise ValueError(
                "Stok harus berupa bilangan bulat dan tidak boleh negatif."
            )

        if tanggal:
            try:
                datetime.strptime(tanggal, "%Y-%m-%d")
            except ValueError:
                raise ValueError(
                    "Format tanggal harus YYYY-MM-DD."
                )

        data = {
            "nama_barang": nama,
            "kategori": kategori,
            "merek": merek if merek else None,
            "harga_beli": harga_beli,
            "harga_jual": harga_jual,
            "stok": stok,
            "satuan": satuan,
            "lokasi_rak": lokasi if lokasi else None,
            "tanggal_masuk": tanggal if tanggal else None
        }

        return data

    # =========================
    # MENAMPILKAN DATA
    # =========================

    def muat_data(self):

        try:
            hasil = repo.ambil_semua()

            self.tabel.delete(
                *self.tabel.get_children()
            )

            for barang in hasil:

                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        barang["id_barang"],
                        barang["nama_barang"],
                        barang["kategori"],
                        barang["merek"] or "",
                        barang["harga_beli"],
                        barang["harga_jual"],
                        barang["stok"],
                        barang["satuan"],
                        barang["lokasi_rak"] or "",
                        barang["tanggal_masuk"] or ""
                    )
                )

            self.status.config(
                text=f"Jumlah data barang: {len(hasil)}"
            )

        except repo.DataError as error:
            messagebox.showerror("Kesalahan", str(error))

    # =========================
    # MENAMBAHKAN DATA
    # =========================

    def tambah_data(self):

        try:
            data = self.ambil_input()

            repo.tambah(data)

            messagebox.showinfo(
                "Berhasil",
                "Data barang berhasil ditambahkan."
            )

            self.bersihkan_form()
            self.muat_data()

        except ValueError as error:
            messagebox.showwarning("Validasi", str(error))

        except repo.DataError as error:
            messagebox.showerror("Database Error", str(error))

    # =========================
    # MEMILIH DATA
    # =========================

    def pilih_data(self, event):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        nilai = self.tabel.item(
            pilihan[0],
            "values"
        )

        self.id_terpilih = int(nilai[0])

        self.nama.set(nilai[1])
        self.kategori.set(nilai[2])
        self.merek.set(nilai[3])
        self.harga_beli.set(nilai[4])
        self.harga_jual.set(nilai[5])
        self.stok.set(nilai[6])
        self.satuan.set(nilai[7])
        self.lokasi_rak.set(nilai[8])
        self.tanggal_masuk.set(nilai[9])

        self.status.config(
            text=f"Data ID {self.id_terpilih} dipilih."
        )

    # =========================
    # MEMPERBARUI DATA
    # =========================

    def ubah_data(self):

        if self.id_terpilih is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data barang yang ingin diubah."
            )
            return

        try:
            data = self.ambil_input()

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Apakah Anda yakin ingin mengubah data ini?"
            )

            if not konfirmasi:
                return

            repo.ubah(
                self.id_terpilih,
                data
            )

            messagebox.showinfo(
                "Berhasil",
                "Data barang berhasil diperbarui."
            )

            self.bersihkan_form()
            self.muat_data()

        except ValueError as error:
            messagebox.showwarning("Validasi", str(error))

        except repo.DataError as error:
            messagebox.showerror("Database Error", str(error))

    # =========================
    # MENGHAPUS DATA
    # =========================

    def hapus_data(self):

        if self.id_terpilih is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data barang yang ingin dihapus."
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus",
            "Apakah Anda yakin ingin menghapus data ini?"
        )

        if not konfirmasi:
            return

        try:
            repo.hapus(self.id_terpilih)

            messagebox.showinfo(
                "Berhasil",
                "Data barang berhasil dihapus."
            )

            self.bersihkan_form()
            self.muat_data()

        except repo.DataError as error:
            messagebox.showerror("Database Error", str(error))

    # =========================
    # PENCARIAN DATA
    # =========================

    def cari_data(self):

        kata_kunci = self.pencarian.get().strip()

        try:
            hasil = repo.ambil_semua(kata_kunci)

            self.tabel.delete(
                *self.tabel.get_children()
            )

            for barang in hasil:

                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        barang["id_barang"],
                        barang["nama_barang"],
                        barang["kategori"],
                        barang["merek"] or "",
                        barang["harga_beli"],
                        barang["harga_jual"],
                        barang["stok"],
                        barang["satuan"],
                        barang["lokasi_rak"] or "",
                        barang["tanggal_masuk"] or ""
                    )
                )

            self.status.config(
                text=f"Hasil pencarian: {len(hasil)} barang."
            )

        except repo.DataError as error:
            messagebox.showerror("Kesalahan", str(error))

    # =========================
    # MEMBERSIHKAN FORM
    # =========================

    def bersihkan_form(self):

        self.id_terpilih = None

        self.nama.set("")
        self.kategori.set("")
        self.merek.set("")
        self.harga_beli.set("")
        self.harga_jual.set("")
        self.stok.set("")
        self.satuan.set("")
        self.lokasi_rak.set("")
        self.tanggal_masuk.set("")

        pilihan = self.tabel.selection()

        if pilihan:
            self.tabel.selection_remove(*pilihan)

        self.status.config(text="Form telah dibersihkan.")


# =========================
# MENJALANKAN APLIKASI
# =========================

if __name__ == "__main__":

    root = tk.Tk()

    aplikasi = AplikasiTokoATK(root)

    root.mainloop()
