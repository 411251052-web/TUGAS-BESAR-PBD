

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from decimal import Decimal
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

from db import get_connection

from repository import (
    get_all_barang,
    cari_barang,
    reset_password_pengguna,
    tambah_barang,
    update_barang,
    get_barang_by_id,
    hapus_barang,
    tambah_barang_banyak,

    get_all_kategori,
    tambah_kategori,
    update_kategori,
    hapus_kategori,

    get_all_supplier,
    tambah_supplier,
    update_supplier,
    hapus_supplier,

    get_all_pelanggan,
    tambah_pelanggan,
    update_pelanggan,
    hapus_pelanggan,

    get_all_pengguna,
    get_pengguna_by_id,
    tambah_pengguna,
    update_pengguna,
    hapus_pengguna,

    simpan_transaksi,

    get_all_riwayat_penjualan,
    get_detail_riwayat_penjualan,
    get_laporan_penjualan,

    login_pengguna,
    reset_password_pengguna
     
)

# Membuat jendela utama aplikasi
root = tk.Tk()

root.title("Sistem Pengelolaan Penjualan Toko Alat Tulis")
root.geometry("1100x650")
root.minsize(900, 550)
root.configure(bg="#f4f6f9")
# Menyembunyikan aplikasi utama sebelum login
root.withdraw()
# ==============================
# HEADER APLIKASI
# ==============================

header = tk.Frame(root, bg="#1e3a5f", height=90)
header.pack(fill="x")
header.pack_propagate(False)

judul = tk.Label(
    header,
    text="SISTEM PENGELOLAAN PENJUALAN TOKO ALAT TULIS",
    font=("Arial", 18, "bold"),
    bg="#1e3a5f",
    fg="white"
)
judul.pack(pady=(18, 5))

subjudul = tk.Label(
    header,
    text="Aplikasi Pengelolaan Data dan Transaksi Penjualan",
    font=("Arial", 10),
    bg="#1e3a5f",
    fg="#dce6f1"
)
subjudul.pack()

# ==============================
# SIDEBAR MENU
# ==============================

sidebar = tk.Frame(root, bg="#263b55", width=220)
sidebar.pack(side="left", fill="y")

sidebar.pack_propagate(False)

label_menu = tk.Label(
    sidebar,
    text="MENU UTAMA",
    font=("Arial", 12, "bold"),
    bg="#263b55",
    fg="white"
)
label_menu.pack(pady=20)
# ==============================
# FUNGSI LOGOUT
# ==============================

def logout():

    global pengguna_login

    # Konfirmasi logout
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Logout",
        "Apakah Anda yakin ingin keluar dari akun?"
    )

    if not konfirmasi:
        return

    # Mengosongkan data pengguna
    pengguna_login = None

    # Menyembunyikan halaman utama
    root.withdraw()

    # Menampilkan halaman login kembali
    tampilkan_halaman_login()


# Daftar menu aplikasi
daftar_menu = [
    "Dashboard",
    "Data Barang",
    "Kategori",
    "Supplier",
    "Pelanggan",
    "Pengguna",
    "Transaksi Penjualan",
    "Riwayat Penjualan",
    "Laporan Penjualan"
]

# Menyimpan tombol sidebar
tombol_menu = {}

for menu in daftar_menu:

    tombol = tk.Button(
        sidebar,
        text=menu,
        font=("Arial", 10),
        bg="#344e6e",
        fg="white",
        activebackground="#49698f",
        activeforeground="white",
        relief="flat",
        anchor="w",
        padx=20,
        pady=10,
        command=lambda m=menu: (
            tampilkan_dashboard() if m == "Dashboard"
            else tampilkan_data_barang() if m == "Data Barang"
            else tampilkan_data_kategori() if m == "Kategori"
            else tampilkan_data_supplier() if m == "Supplier"
            else tampilkan_data_pelanggan() if m == "Pelanggan"
            else tampilkan_data_pengguna() if m == "Pengguna"
            else tampilkan_transaksi() if m == "Transaksi Penjualan"
            else tampilkan_riwayat_penjualan() if m == "Riwayat Penjualan"
            else tampilkan_laporan_penjualan() if m == "Laporan Penjualan"
            else None
        )
    )

    # Menyimpan setiap tombol ke dictionary
    tombol_menu[menu] = tombol

    # Menampilkan tombol
    tombol.pack(
        fill="x",
        padx=10,
        pady=3
    )
# ==============================
# TOMBOL LOGOUT
# ==============================

tombol_logout = tk.Button(
    sidebar,
    text="Logout",
    font=("Arial", 10, "bold"),
    bg="#dc3545",
    fg="white",
    activebackground="#bb2d3b",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    anchor="w",
    padx=20,
    pady=10,
    command=logout
)

tombol_logout.pack(
    side="bottom",
    fill="x",
    padx=10,
    pady=10
)

# ==========================================
# PENGATURAN HAK AKSES PENGGUNA
# ==========================================
def atur_hak_akses(role):

    # Menu yang boleh diakses Admin
    menu_admin = [
        "Dashboard",
        "Data Barang",
        "Kategori",
        "Supplier",
        "Pelanggan",
        "Pengguna",
        "Transaksi Penjualan",
        "Riwayat Penjualan",
        "Laporan Penjualan"
    ]

    # Menu yang boleh diakses Kasir
    menu_kasir = [
        "Transaksi Penjualan",
        "Riwayat Penjualan"
    ]

    if role == "admin":
        menu_diizinkan = menu_admin

    elif role == "kasir":
        menu_diizinkan = menu_kasir

    else:
        menu_diizinkan = []

    # Menampilkan dan menyembunyikan tombol
    for nama_menu, tombol in tombol_menu.items():

        if nama_menu in menu_diizinkan:
            tombol.pack(
                fill="x",
                padx=10,
                pady=3
            )

        else:
            tombol.pack_forget()
# ==============================
# AREA KONTEN DASHBOARD
# ==============================

content = tk.Frame(root, bg="#f4f6f9")
content.pack(side="left", fill="both", expand=True)


# ==============================
# FUNGSI MENAMPILKAN DASHBOARD
# ==============================

def tampilkan_dashboard():

    # Menghapus tampilan halaman sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul dashboard
    judul_dashboard = tk.Label(
        content,
        text="Dashboard",
        font=("Arial", 22, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    )
    judul_dashboard.pack(
        anchor="w",
        padx=30,
        pady=(30, 5)
    )

    # Deskripsi dashboard
    deskripsi_dashboard = tk.Label(
        content,
        text="Selamat Datang di Sistem Pengelolaan Penjualan Toko Alat Tulis",
        font=("Arial", 11),
        bg="#f4f6f9",
        fg="#555555"
    )
    deskripsi_dashboard.pack(
        anchor="w",
        padx=30
    )

    # Mengambil jumlah barang terbaru
    data_barang = get_all_barang()
    jumlah_barang = len(data_barang)

    # Kartu informasi jumlah barang
    kartu = tk.Frame(
        content,
        bg="white",
        width=250,
        height=120,
        highlightbackground="#dddddd",
        highlightthickness=1
    )
    kartu.pack(
        anchor="w",
        padx=30,
        pady=30
    )

    kartu.pack_propagate(False)

    label_total = tk.Label(
        kartu,
        text="TOTAL DATA BARANG",
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#555555"
    )
    label_total.pack(pady=(20, 5))

    angka_total = tk.Label(
        kartu,
        text=str(jumlah_barang),
        font=("Arial", 28, "bold"),
        bg="white",
        fg="#1e3a5f"
    )
    angka_total.pack()

# ==============================
# KARTU INFORMASI JUMLAH BARANG
# ==============================

data_barang = get_all_barang()
jumlah_barang = len(data_barang)

kartu = tk.Frame(
    content,
    bg="white",
    width=250,
    height=120,
    highlightbackground="#dddddd",
    highlightthickness=1
)
kartu.pack(anchor="w", padx=30, pady=30)

kartu.pack_propagate(False)

label_total = tk.Label(
    kartu,
    text="TOTAL DATA BARANG",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#555555"
)
label_total.pack(pady=(20, 5))

angka_total = tk.Label(
    kartu,
    text=str(jumlah_barang),
    font=("Arial", 28, "bold"),
    bg="white",
    fg="#1e3a5f"
)
angka_total.pack()

# ==============================
# HALAMAN DATA BARANG
# ==============================

def tampilkan_data_barang(kata_kunci="", id_kategori=None):

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    global tabel

    # Menghapus tampilan sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    judul_halaman = tk.Label(
        content,
        text="Data Barang",
        font=("Arial", 22, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    )
    judul_halaman.pack(anchor="w", padx=30, pady=25)

   
    # Area pencarian barang
    frame_cari = tk.Frame(content, bg="#f4f6f9")
    frame_cari.pack(fill="x", padx=30, pady=10)

    # Input pencarian
    input_cari = tk.Entry(
        frame_cari,
        font=("Arial", 11),
        width=25
    )
    input_cari.pack(side="left", padx=(0, 10), ipady=6)
    input_cari.insert(0, kata_kunci)

    # Mengambil data kategori
    data_kategori = get_all_kategori()

    map_kategori = {
        "Semua Kategori": None
    }

    for kategori in data_kategori:
        map_kategori[kategori["nama_kategori"]] = (
            kategori["id_kategori"]
        )

    # Dropdown kategori
    pilihan_kategori = ttk.Combobox(
        frame_cari,
        values=list(map_kategori.keys()),
        state="readonly",
        width=20,
        font=("Arial", 10)
    )
    pilihan_kategori.pack(side="left", padx=5)

    # Mempertahankan pilihan kategori setelah pencarian
    kategori_terpilih = "Semua Kategori"

    for nama, id_kat in map_kategori.items():
        if id_kat == id_kategori and id_kat is not None:
            kategori_terpilih = nama
            break

    pilihan_kategori.set(kategori_terpilih)

    # Fungsi menjalankan pencarian
    def jalankan_pencarian():

        keyword = input_cari.get().strip()
        kategori_id = map_kategori.get(
            pilihan_kategori.get()
        )

        tampilkan_data_barang(
            keyword,
            kategori_id
        )

    # Tombol cari
    tombol_cari = tk.Button(
        frame_cari,
        text="Cari Barang",
        font=("Arial", 10, "bold"),
        bg="#1e3a5f",
        fg="white",
        command=lambda: tampilkan_data_barang(
            input_cari.get().strip()
        )
    )
    tombol_cari.pack(side="left", padx=5)

    # Tombol tambah barang
    tombol_tambah = tk.Button(
        frame_cari,
        text="+ Tambah Barang",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#146c43",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=form_tambah_barang
    )
    tombol_tambah.pack(side="left", padx=10)

    # Tombol edit barang
    tombol_edit = tk.Button(
        frame_cari,
        text="Edit Barang",
        font=("Arial", 10, "bold"),
        bg="#0d6efd",
        fg="white",
        activebackground="#0b5ed7",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=edit_barang
    )
    tombol_edit.pack(side="left", padx=5)

    tombol_hapus = tk.Button(
        frame_cari,
        text="Hapus Barang",
        font=("Arial", 10, "bold"),
        bg="#dc3545",
        fg="white",
        activebackground="#bb2d3b",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=hapus_data_barang
    )
    tombol_hapus.pack(side="left", padx=5)

    # Mengambil data barang dari database
    if kata_kunci or id_kategori is not None:
        data_barang = cari_barang(
        kata_kunci,
        id_kategori
    )
    else:
        data_barang = get_all_barang()

    
    # Menghitung jumlah barang yang stoknya menipis
    jumlah_stok_menipis = sum(
        1 for barang in data_barang
        if barang["stok"] <= barang["stok_minimum"]
    )

    # Menampilkan informasi stok menipis
    label_stok = tk.Label(
        content,
        text=f"Barang dengan stok menipis: {jumlah_stok_menipis}",
        font=("Arial", 11, "bold"),
        bg="#f4f6f9",
        fg="#dc3545" if jumlah_stok_menipis > 0 else "#198754"
    )

    label_stok.pack(anchor="w", padx=30, pady=5)

    # Membuat tabel
    kolom = (
        "kode", "nama", "kategori", "supplier",
        "harga_beli", "harga_jual", "stok", "satuan"
    )

    tabel = ttk.Treeview(
        content,
        columns=kolom,
        show="headings"
    )
    # Mengatur warna untuk barang dengan stok menipis
    tabel.tag_configure(
    "stok_menipis",
    background="#ffe0e0",
    foreground="#b02a37"
    )

    tabel.pack(fill="both", expand=True, padx=30, pady=10)

    # Mengatur judul kolom
    tabel.heading("kode", text="Kode Barang")
    tabel.heading("nama", text="Nama Barang")
    tabel.heading("kategori", text="Kategori")
    tabel.heading("supplier", text="Supplier")
    tabel.heading("harga_beli", text="Harga Beli")
    tabel.heading("harga_jual", text="Harga Jual")
    tabel.heading("stok", text="Stok")
    tabel.heading("satuan", text="Satuan")

    # Mengatur lebar kolom
    tabel.column("kode", width=100)
    tabel.column("nama", width=170)
    tabel.column("kategori", width=110)
    tabel.column("supplier", width=140)
    tabel.column("harga_beli", width=100)
    tabel.column("harga_jual", width=100)
    tabel.column("stok", width=70)
    tabel.column("satuan", width=70)

    # Memasukkan data ke tabel
   
    # Memasukkan data ke tabel
    for barang in data_barang:

        # Menentukan warna berdasarkan kondisi stok
        if barang["stok"] <= barang["stok_minimum"]:
            tags_barang = (
                str(barang["id_barang"]),
                "stok_menipis"
            )
        else:
            tags_barang = (
                str(barang["id_barang"]),
            )

        tabel.insert(
            "",
            "end",
            values=(
                barang["kode_barang"],
                barang["nama_barang"],
                barang["nama_kategori"],
                barang["nama_supplier"] or "-",
                barang["harga_beli"],
                barang["harga_jual"],
                barang["stok"],
                barang["satuan"]
            ),
            tags=tags_barang
        )


# ==============================
# FORM TAMBAH BARANG
# ==============================


def form_tambah_barang():

    if not pastikan_role(["admin"]):
        return

    # Mengambil data kategori dan supplier
    data_kategori = get_all_kategori()
    data_supplier = get_all_supplier()

    if not data_kategori:
        messagebox.showwarning(
            "Peringatan",
            "Data kategori belum tersedia. Tambahkan kategori terlebih dahulu."
        )
        return

    form = tk.Toplevel(root)
    form.title("Tambah Banyak Barang")
    form.geometry("1150x650")
    form.configure(bg="#f4f6f9")
    form.minsize(900, 500)

    tk.Label(
        form,
        text="FORM TAMBAH BANYAK BARANG",
        font=("Arial", 17, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(pady=12)

    tk.Label(
        form,
        text="Tambahkan beberapa barang sekaligus melalui tabel berikut.",
        font=("Arial", 10),
        bg="#f4f6f9",
        fg="#555555"
    ).pack(pady=(0, 12))

    # Mengubah data kategori menjadi pilihan dropdown
    map_kategori = {}

    for kategori in data_kategori:
        label = kategori["nama_kategori"]
        map_kategori[label] = kategori["id_kategori"]

    # Mengubah data supplier menjadi pilihan dropdown
    map_supplier = {
        "-- Tanpa Supplier --": None
    }

    for supplier in data_supplier:
        label = supplier["nama_supplier"]
        map_supplier[label] = supplier["id_supplier"]

    # Frame utama tabel
    frame_tabel = tk.Frame(form, bg="white")
    frame_tabel.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=5
    )

    # Canvas agar tabel bisa digulir
    canvas = tk.Canvas(
        frame_tabel,
        bg="white",
        highlightthickness=0
    )

    scrollbar = ttk.Scrollbar(
        frame_tabel,
        orient="vertical",
        command=canvas.yview
    )

    frame_baris = tk.Frame(canvas, bg="white")

    window_id = canvas.create_window(
        (0, 0),
        window=frame_baris,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    def atur_scroll(event=None):
        canvas.configure(
            scrollregion=canvas.bbox("all")
        )

    def atur_lebar(event):
        canvas.itemconfigure(
            window_id,
            width=event.width
        )

    frame_baris.bind(
        "<Configure>",
        atur_scroll
    )

    canvas.bind(
        "<Configure>",
        atur_lebar
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    # Judul kolom
    daftar_judul = [
        "Kode Barang",
        "Nama Barang",
        "Kategori",
        "Supplier",
        "Harga Beli",
        "Harga Jual",
        "Stok",
        "Stok Min.",
        "Satuan",
        "Aksi"
    ]

    lebar_kolom = [15, 20, 17, 17, 12, 12, 8, 9, 10, 8]

    for kolom, judul in enumerate(daftar_judul):
        tk.Label(
            frame_baris,
            text=judul,
            bg="#1e3a5f",
            fg="white",
            font=("Arial", 9, "bold"),
            padx=3,
            pady=10
        ).grid(
            row=0,
            column=kolom,
            sticky="nsew"
        )

        frame_baris.grid_columnconfigure(
            kolom,
            weight=1
        )

    daftar_input = []

    def tambah_baris():

        baris = len(daftar_input) + 1

        frame = tk.Frame(
            frame_baris,
            bg="#f4f6f9"
        )

        frame.grid(
            row=baris,
            column=0,
            columnspan=10,
            sticky="ew",
            pady=2
        )

        input_baris = {}

        # Kode barang
        entry_kode = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_kode.grid(
            row=0, column=0,
            sticky="ew", padx=2, pady=4
        )
        input_baris["kode"] = entry_kode

        # Nama barang
        entry_nama = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_nama.grid(
            row=0, column=1,
            sticky="ew", padx=2, pady=4
        )
        input_baris["nama"] = entry_nama

        # Kategori
        pilihan_kategori = ttk.Combobox(
            frame,
            values=list(map_kategori.keys()),
            state="readonly",
            font=("Arial", 9)
        )
        pilihan_kategori.grid(
            row=0, column=2,
            sticky="ew", padx=2, pady=4
        )
        input_baris["kategori"] = pilihan_kategori

        # Supplier
        pilihan_supplier = ttk.Combobox(
            frame,
            values=list(map_supplier.keys()),
            state="readonly",
            font=("Arial", 9)
        )
        pilihan_supplier.grid(
            row=0, column=3,
            sticky="ew", padx=2, pady=4
        )
        pilihan_supplier.set("-- Tanpa Supplier --")
        input_baris["supplier"] = pilihan_supplier

        # Harga beli
        entry_beli = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_beli.grid(
            row=0, column=4,
            sticky="ew", padx=2, pady=4
        )
        input_baris["harga_beli"] = entry_beli

        # Harga jual
        entry_jual = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_jual.grid(
            row=0, column=5,
            sticky="ew", padx=2, pady=4
        )
        input_baris["harga_jual"] = entry_jual

        # Stok
        entry_stok = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_stok.grid(
            row=0, column=6,
            sticky="ew", padx=2, pady=4
        )
        input_baris["stok"] = entry_stok

        # Stok minimum
        entry_minimum = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_minimum.grid(
            row=0, column=7,
            sticky="ew", padx=2, pady=4
        )
        input_baris["stok_minimum"] = entry_minimum

        # Satuan
        entry_satuan = tk.Entry(
            frame,
            font=("Arial", 9)
        )
        entry_satuan.grid(
            row=0, column=8,
            sticky="ew", padx=2, pady=4
        )
        input_baris["satuan"] = entry_satuan

        # Tombol hapus baris
        tombol_hapus = tk.Button(
            frame,
            text="Hapus",
            bg="#dc3545",
            fg="white",
            font=("Arial", 8, "bold"),
            command=lambda f=input_baris: hapus_baris(f)
        )
        tombol_hapus.grid(
            row=0, column=9,
            padx=2, pady=4
        )

        for kolom in range(10):
            frame.grid_columnconfigure(
                kolom,
                weight=1
            )

        input_baris["frame"] = frame
        daftar_input.append(input_baris)

        canvas.update_idletasks()
        canvas.configure(
            scrollregion=canvas.bbox("all")
        )

    def hapus_baris(input_baris):

        input_baris["frame"].destroy()
        daftar_input.remove(input_baris)

    # Bagian tombol bawah
    frame_tombol = tk.Frame(
        form,
        bg="#f4f6f9"
    )
    frame_tombol.pack(
        fill="x",
        padx=15,
        pady=12
    )

    tk.Button(
        frame_tombol,
        text="+ Tambah Baris",
        bg="#0d6efd",
        fg="white",
        font=("Arial", 10, "bold"),
        command=tambah_baris
    ).pack(side="left", padx=5)

    def simpan_semua():

        daftar_barang = []

        if not daftar_input:
            messagebox.showwarning(
                "Peringatan",
                "Tambahkan minimal satu barang!"
            )
            return

        try:
            for nomor, input_baris in enumerate(
                daftar_input, start=1
            ):

                kode = input_baris["kode"].get().strip()
                nama = input_baris["nama"].get().strip()

                kategori_label = input_baris["kategori"].get()
                supplier_label = input_baris["supplier"].get()

                harga_beli = float(
                    input_baris["harga_beli"].get()
                )

                harga_jual = float(
                    input_baris["harga_jual"].get()
                )

                stok = int(
                    input_baris["stok"].get()
                )

                stok_minimum = int(
                    input_baris["stok_minimum"].get()
                )

                satuan = input_baris["satuan"].get().strip()

                if not kode or not nama or not satuan:
                    raise ValueError(
                        f"Kode, nama, dan satuan pada baris {nomor} wajib diisi."
                    )

                if kategori_label not in map_kategori:
                    raise ValueError(
                        f"Pilih kategori pada baris {nomor}."
                    )

                if harga_beli < 0 or harga_jual < 0:
                    raise ValueError(
                        f"Harga tidak boleh negatif pada baris {nomor}."
                    )

                if stok < 0 or stok_minimum < 0:
                    raise ValueError(
                        f"Stok tidak boleh negatif pada baris {nomor}."
                    )

                if harga_jual < harga_beli:
                    raise ValueError(
                        f"Harga jual lebih kecil dari harga beli pada baris {nomor}."
                    )

                daftar_barang.append({
                    "kode": kode,
                    "nama": nama,
                    "kategori": map_kategori[kategori_label],
                    "supplier": map_supplier[supplier_label],
                    "harga_beli": harga_beli,
                    "harga_jual": harga_jual,
                    "stok": stok,
                    "stok_minimum": stok_minimum,
                    "satuan": satuan
                })

            # Memastikan tidak ada kode barang yang sama
            daftar_kode = [
                barang["kode"].lower()
                for barang in daftar_barang
            ]

            if len(daftar_kode) != len(set(daftar_kode)):
                messagebox.showwarning(
                    "Kode Duplikat",
                    "Ada kode barang yang sama dalam formulir."
                )
                return

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                f"Apakah kamu yakin ingin menyimpan "
                f"{len(daftar_barang)} barang sekaligus?"
            )

            if not konfirmasi:
                return

            berhasil, pesan = tambah_barang_banyak(
                daftar_barang
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    pesan
                )

                form.destroy()
                tampilkan_data_barang()

            else:
                messagebox.showerror(
                    "Gagal",
                    pesan
                )

        except ValueError as e:
            messagebox.showwarning(
                "Periksa Data",
                str(e)
            )

    tk.Button(
        frame_tombol,
        text="SIMPAN SEMUA BARANG",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_semua
    ).pack(side="right", padx=5)

    # Membuat tiga baris awal
    for _ in range(3):
        tambah_baris()

def edit_barang():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    # Mengambil baris barang yang dipilih
    pilihan = tabel.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih barang yang ingin diedit terlebih dahulu!"
        )
        return

    # Mengambil data dari baris yang dipilih
    data = tabel.item(pilihan[0])

    # Mengambil ID barang dari tags
    if not data["tags"]:
        messagebox.showerror(
            "Kesalahan",
            "ID barang tidak ditemukan!"
        )
        return

    id_barang = int(data["tags"][0])

    # Mengambil data lengkap barang dari database
    barang = get_barang_by_id(id_barang)

    if barang is None:
        messagebox.showerror(
            "Kesalahan",
            "Data barang tidak ditemukan!"
        )
        return

    # Membuka form edit barang
    form_edit_barang(id_barang, barang)


def form_edit_barang(id_barang, barang):

    form = tk.Toplevel(root)
    form.title("Edit Barang")
    form.geometry("420x750")
    form.configure(bg="#f4f6f9")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM EDIT BARANG",
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(pady=15)

    frame_form = tk.Frame(form, bg="#f4f6f9")
    frame_form.pack(padx=25, fill="both")

    daftar_field = [
        ("Nama Barang", "nama_barang"),
        ("ID Kategori", "id_kategori"),
        ("ID Supplier", "id_supplier"),
        ("Harga Beli", "harga_beli"),
        ("Harga Jual", "harga_jual"),
        ("Stok", "stok"),
        ("Stok Minimum", "stok_minimum"),
        ("Satuan", "satuan")
    ]

    input_form = {}

    for label, key in daftar_field:

        tk.Label(
            frame_form,
            text=label,
            bg="#f4f6f9",
            font=("Arial", 10)
        ).pack(anchor="w")

        entry = tk.Entry(frame_form, font=("Arial", 10))
        entry.pack(fill="x", pady=(2, 5))

        nilai_awal = barang[key]

        if nilai_awal is not None:
            entry.insert(0, str(nilai_awal))

        input_form[key] = entry

    def simpan_perubahan():

        try:
            nama = input_form["nama_barang"].get().strip()
            kategori = int(input_form["id_kategori"].get())
            supplier_text = input_form["id_supplier"].get().strip()

            supplier = int(supplier_text) if supplier_text else None

            harga_beli = float(input_form["harga_beli"].get())
            harga_jual = float(input_form["harga_jual"].get())
            stok = int(input_form["stok"].get())
            stok_minimum = int(input_form["stok_minimum"].get())
            satuan = input_form["satuan"].get().strip()

            if not nama or not satuan:
                messagebox.showwarning(
                    "Peringatan",
                    "Nama barang dan satuan wajib diisi!"
                )
                return

            berhasil = update_barang(
                id_barang,
                nama,
                kategori,
                supplier,
                harga_beli,
                harga_jual,
                stok,
                stok_minimum,
                satuan
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data barang berhasil diperbarui!"
                )
                form.destroy()
                tampilkan_data_barang()

            else:
                messagebox.showerror(
                    "Gagal",
                    "Data barang gagal diperbarui!"
                )

        except ValueError:
            messagebox.showerror(
                "Kesalahan",
                "Pastikan kolom angka diisi dengan benar!"
            )

    tk.Button(
        form,
        text="Simpan Perubahan",
        bg="#0d6efd",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_perubahan
    ).pack(pady=10)

def hapus_data_barang():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    # Mengambil baris barang yang dipilih
    pilihan = tabel.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih barang yang ingin dihapus terlebih dahulu!"
        )
        return

    # Mengambil data barang yang dipilih
    data = tabel.item(pilihan[0])

    # Mengambil ID barang dari tags
    if not data["tags"]:
        messagebox.showerror(
            "Kesalahan",
            "ID barang tidak ditemukan!"
        )
        return

    id_barang = int(data["tags"][0])

    # Meminta konfirmasi sebelum menghapus
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Hapus",
        "Apakah kamu yakin ingin menghapus barang ini?"
    )

    if not konfirmasi:
        return

    # Menghapus data dari database
    berhasil, pesan = hapus_barang(id_barang)

    if berhasil:
        messagebox.showinfo(
            "Berhasil",
            pesan
        )

        tampilkan_data_barang()

    else:
        messagebox.showwarning(
            "Tidak Dapat Dihapus",
            pesan
        )

def tampilkan_data_kategori():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    

    # Menghapus tampilan sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Data Kategori",
        font=("Arial", 20, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(anchor="w", pady=(0, 15))

    # Tombol tambah kategori
    tombol_tambah = tk.Button(
        content,
        text="+ Tambah Kategori",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#157347",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=form_tambah_kategori
    )

    tombol_tambah.pack(anchor="w", pady=(0, 15))

    # Mengambil data kategori dari database
    daftar_kategori = get_all_kategori()

    # Membuat tabel kategori
    kolom = ("id_kategori", "nama_kategori", "deskripsi")

    tabel_kategori = ttk.Treeview(
        content,
        columns=kolom,
        show="headings",
        height=15
    )

    tabel_kategori.heading("id_kategori", text="ID Kategori")
    tabel_kategori.heading("nama_kategori", text="Nama Kategori")
    tabel_kategori.heading("deskripsi", text="Deskripsi")

    tabel_kategori.column("id_kategori", width=100, anchor="center")
    tabel_kategori.column("nama_kategori", width=200)
    tabel_kategori.column("deskripsi", width=350)

    tabel_kategori.pack(fill="both", expand=True)

    # Memasukkan data ke tabel
    for kategori in daftar_kategori:
        tabel_kategori.insert(
            "",
            "end",
            values=(
                kategori["id_kategori"],
                kategori["nama_kategori"],
                kategori["deskripsi"]
            )
        )

def form_tambah_kategori():

    form = tk.Toplevel(root)
    form.title("Tambah Kategori")
    form.geometry("400x350")
    form.configure(bg="#f4f6f9")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM TAMBAH KATEGORI",
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(pady=20)

    frame_form = tk.Frame(form, bg="#f4f6f9")
    frame_form.pack(padx=25, fill="x")

    # Input nama kategori
    tk.Label(
        frame_form,
        text="Nama Kategori",
        font=("Arial", 10),
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_nama = tk.Entry(frame_form, font=("Arial", 10))
    input_nama.pack(fill="x", pady=(5, 15))

    # Input deskripsi kategori
    tk.Label(
        frame_form,
        text="Deskripsi",
        font=("Arial", 10),
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_deskripsi = tk.Entry(frame_form, font=("Arial", 10))
    input_deskripsi.pack(fill="x", pady=(5, 15))

    def simpan_kategori():

        nama = input_nama.get().strip()
        deskripsi = input_deskripsi.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama kategori wajib diisi!"
            )
            return

        berhasil = tambah_kategori(nama, deskripsi)

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Kategori berhasil ditambahkan!"
            )

            form.destroy()
            tampilkan_data_kategori()

        else:
            messagebox.showerror(
                "Gagal",
                "Kategori gagal ditambahkan!"
            )

    tk.Button(
        form,
        text="Simpan Kategori",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_kategori
    ).pack(pady=15)


def tampilkan_data_kategori():

    global tabel_kategori

    # Menghapus tampilan sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Data Kategori",
        font=("Arial", 20, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(anchor="w", pady=(0, 15))

    # Tombol tambah kategori
    tombol_tambah = tk.Button(
        content,
        text="+ Tambah Kategori",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#157347",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=form_tambah_kategori
    )
    tombol_tambah.pack(anchor="w", pady=(0, 8))

    # Tombol edit kategori
    tombol_edit = tk.Button(
        content,
        text="Edit Kategori",
        font=("Arial", 10, "bold"),
        bg="#0d6efd",
        fg="white",
        activebackground="#0b5ed7",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=edit_data_kategori
    )
    tombol_edit.pack(anchor="w", pady=(0, 15))

       # Tombol hapus kategori
    tombol_hapus = tk.Button(
        content,
        text="Hapus Kategori",
        font=("Arial", 10, "bold"),
        bg="#dc3545",
        fg="white",
        activebackground="#bb2d3b",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=hapus_data_kategori
    )
    tombol_hapus.pack(anchor="w", pady=(0, 15))
    # Mengambil data kategori dari database
    daftar_kategori = get_all_kategori()

    # Membuat tabel kategori
    kolom = ("id_kategori", "nama_kategori", "deskripsi")

    tabel_kategori = ttk.Treeview(
        content,
        columns=kolom,
        show="headings",
        height=15
    )

    tabel_kategori.heading("id_kategori", text="ID Kategori")
    tabel_kategori.heading("nama_kategori", text="Nama Kategori")
    tabel_kategori.heading("deskripsi", text="Deskripsi")

    tabel_kategori.column("id_kategori", width=100, anchor="center")
    tabel_kategori.column("nama_kategori", width=200)
    tabel_kategori.column("deskripsi", width=350)

    tabel_kategori.pack(fill="both", expand=True)

    # Memasukkan data ke tabel
    for kategori in daftar_kategori:
        tabel_kategori.insert(
            "",
            "end",
            values=(
                kategori["id_kategori"],
                kategori["nama_kategori"],
                kategori["deskripsi"]
            )
        )

def tampilkan_data_supplier():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    global tabel_supplier

    # Menghapus tampilan sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Data Supplier",
        font=("Arial", 20, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(anchor="w", pady=(0, 15))

    # Mengambil data supplier dari database
    daftar_supplier = get_all_supplier()

    # Membuat tabel supplier
    kolom = (
        "id_supplier",
        "nama_supplier",
        "alamat",
        "no_telepon",
        "email"
    )

    tabel_supplier = ttk.Treeview(
        content,
        columns=kolom,
        show="headings",
        height=15
    )

    tabel_supplier.heading("id_supplier", text="ID Supplier")
    tabel_supplier.heading("nama_supplier", text="Nama Supplier")
    tabel_supplier.heading("alamat", text="Alamat")
    tabel_supplier.heading("no_telepon", text="No. Telepon")
    tabel_supplier.heading("email", text="Email")

    tabel_supplier.column("id_supplier", width=80, anchor="center")
    tabel_supplier.column("nama_supplier", width=180)
    tabel_supplier.column("alamat", width=250)
    tabel_supplier.column("no_telepon", width=130)
    tabel_supplier.column("email", width=180)

    tabel_supplier.pack(fill="both", expand=True)

    # Memasukkan data ke tabel
    for supplier in daftar_supplier:
        tabel_supplier.insert(
            "",
            "end",
            values=(
                supplier["id_supplier"],
                supplier["nama_supplier"],
                supplier["alamat"],
                supplier["no_telepon"],
                supplier["email"]
            )
        )

def edit_data_kategori():

    # Mengambil kategori yang dipilih
    pilihan = tabel_kategori.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih kategori yang ingin diedit terlebih dahulu!"
        )
        return

    # Mengambil data dari tabel
    data = tabel_kategori.item(pilihan[0])
    nilai = data["values"]

    id_kategori = int(nilai[0])

    kategori = {
        "nama_kategori": nilai[1],
        "deskripsi": nilai[2]
    }

    # Membuka form edit kategori
    form_edit_kategori(id_kategori, kategori)


def form_edit_kategori(id_kategori, kategori):

    form = tk.Toplevel(root)
    form.title("Edit Kategori")
    form.geometry("400x350")
    form.configure(bg="#f4f6f9")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM EDIT KATEGORI",
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(pady=20)

    frame_form = tk.Frame(form, bg="#f4f6f9")
    frame_form.pack(padx=25, fill="x")

    # Input nama kategori
    tk.Label(
        frame_form,
        text="Nama Kategori",
        font=("Arial", 10),
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_nama = tk.Entry(frame_form, font=("Arial", 10))
    input_nama.pack(fill="x", pady=(5, 15))
    input_nama.insert(0, kategori["nama_kategori"])

    # Input deskripsi kategori
    tk.Label(
        frame_form,
        text="Deskripsi",
        font=("Arial", 10),
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_deskripsi = tk.Entry(frame_form, font=("Arial", 10))
    input_deskripsi.pack(fill="x", pady=(5, 15))

    if kategori["deskripsi"] is not None:
        input_deskripsi.insert(0, kategori["deskripsi"])

    def simpan_perubahan():

        nama = input_nama.get().strip()
        deskripsi = input_deskripsi.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama kategori wajib diisi!"
            )
            return

        berhasil = update_kategori(
            id_kategori,
            nama,
            deskripsi
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Kategori berhasil diperbarui!"
            )

            form.destroy()
            tampilkan_data_kategori()

        else:
            messagebox.showerror(
                "Gagal",
                "Kategori gagal diperbarui!"
            )

    tk.Button(
        form,
        text="Simpan Perubahan",
        bg="#0d6efd",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_perubahan
    ).pack(pady=15)

def hapus_data_kategori():

    print("Fungsi hapus kategori berhasil dipanggil!")

    # Mengambil kategori yang dipilih
    pilihan = tabel_kategori.selection()

    print("Pilihan kategori:", pilihan)

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih kategori yang ingin dihapus terlebih dahulu!"
        )
        return

    # Mengambil data kategori yang dipilih
    data = tabel_kategori.item(pilihan[0])
    nilai = data["values"]

    id_kategori = int(nilai[0])
    nama_kategori = nilai[1]

    # Meminta konfirmasi sebelum menghapus
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Hapus",
        f"Apakah kamu yakin ingin menghapus kategori '{nama_kategori}'?"
    )

    if not konfirmasi:
        return

    # Menghapus kategori dari database
    berhasil = hapus_kategori(id_kategori)

    if berhasil:
        messagebox.showinfo(
            "Berhasil",
            "Kategori berhasil dihapus!"
        )

        tampilkan_data_kategori()

    else:
        messagebox.showerror(
            "Gagal",
            "Kategori gagal dihapus!\n"
            "Pastikan kategori tersebut tidak sedang digunakan oleh barang."
        )

def tampilkan_data_supplier():

    global tabel_supplier

    # Menghapus tampilan sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Data Supplier",
        font=("Arial", 20, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(anchor="w", pady=(0, 15))

    # Tombol tambah supplier
    tombol_tambah = tk.Button(
        content,
        text="+ Tambah Supplier",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#157347",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=form_tambah_supplier
    )
    tombol_tambah.pack(anchor="w", pady=(0, 15))
        # Tombol edit supplier
    tombol_edit = tk.Button(
        content,
        text="Edit Supplier",
        font=("Arial", 10, "bold"),
        bg="#ffc107",
        fg="black",
        activebackground="#e0a800",
        relief="flat",
        padx=15,
        pady=7,
        command=edit_data_supplier
    )
    tombol_edit.pack(anchor="w", pady=(0, 15))

    # Tombol hapus supplier
    tombol_hapus = tk.Button(
        content,
        text="Hapus Supplier",
        font=("Arial", 10, "bold"),
        bg="#dc3545",
        fg="white",
        activebackground="#bb2d3b",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=hapus_data_supplier
    )
    tombol_hapus.pack(anchor="w", pady=(0, 15))


    # Mengambil data supplier
    daftar_supplier = get_all_supplier()

    # Membuat tabel supplier
    kolom = (
        "id_supplier",
        "nama_supplier",
        "alamat",
        "no_telepon",
        "email"
    )

    tabel_supplier = ttk.Treeview(
        content,
        columns=kolom,
        show="headings",
        height=15
    )

    tabel_supplier.heading("id_supplier", text="ID Supplier")
    tabel_supplier.heading("nama_supplier", text="Nama Supplier")
    tabel_supplier.heading("alamat", text="Alamat")
    tabel_supplier.heading("no_telepon", text="No. Telepon")
    tabel_supplier.heading("email", text="Email")

    tabel_supplier.column("id_supplier", width=80, anchor="center")
    tabel_supplier.column("nama_supplier", width=180)
    tabel_supplier.column("alamat", width=250)
    tabel_supplier.column("no_telepon", width=130)
    tabel_supplier.column("email", width=180)

    tabel_supplier.pack(fill="both", expand=True)

    # Memasukkan data ke tabel
    for supplier in daftar_supplier:
        tabel_supplier.insert(
            "",
            "end",
            values=(
                supplier["id_supplier"],
                supplier["nama_supplier"],
                supplier["alamat"],
                supplier["no_telepon"],
                supplier["email"]
            )
        )

def tampilkan_data_pelanggan():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    
    global tabel_pelanggan

    # Menghapus tampilan sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Data Pelanggan",
        font=("Arial", 20, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(anchor="w", pady=(0, 15))


    # Tombol tambah pelanggan
    tombol_tambah = tk.Button(
        content,
        text="+ Tambah Pelanggan",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#157347",
        activeforeground="white",
        relief="flat",
        padx=15,
        pady=7,
        command=form_tambah_pelanggan
    )
    tombol_tambah.pack(anchor="w", pady=(0, 15))


    # Tombol edit pelanggan
    tombol_edit = tk.Button(
    content,
    text="Edit Pelanggan",
    font=("Arial", 10, "bold"),
    bg="#ffc107",
    fg="black",
    activebackground="#e0a800",
    relief="flat",
    padx=15,
    pady=7,
    command=edit_data_pelanggan
)
    tombol_edit.pack(anchor="w", padx=10, pady=5)


    # Tombol hapus pelanggan
    tombol_hapus = tk.Button(
    content,
    text="Hapus Pelanggan",
    font=("Arial", 10, "bold"),
    bg="#dc3545",
    fg="white",
    activebackground="#bb2d3b",
    activeforeground="white",
    relief="flat",
    padx=15,
    pady=7,
    command=hapus_data_pelanggan
)

    tombol_hapus.pack(anchor="w", padx=10, pady=5)




    # Mengambil data pelanggan
    daftar_pelanggan = get_all_pelanggan()

    # Membuat tabel pelanggan
    kolom = (
        "id_pelanggan",
        "nama_pelanggan",
        "alamat",
        "no_telepon",
        "email"
    )

    tabel_pelanggan = ttk.Treeview(
        content,
        columns=kolom,
        show="headings",
        height=15
    )

    # Mengatur judul kolom
    tabel_pelanggan.heading("id_pelanggan", text="ID Pelanggan")
    tabel_pelanggan.heading("nama_pelanggan", text="Nama Pelanggan")
    tabel_pelanggan.heading("alamat", text="Alamat")
    tabel_pelanggan.heading("no_telepon", text="No. Telepon")
    tabel_pelanggan.heading("email", text="Email")

    # Mengatur lebar kolom
    tabel_pelanggan.column("id_pelanggan", width=100, anchor="center")
    tabel_pelanggan.column("nama_pelanggan", width=180)
    tabel_pelanggan.column("alamat", width=250)
    tabel_pelanggan.column("no_telepon", width=130)
    tabel_pelanggan.column("email", width=180)

    tabel_pelanggan.pack(fill="both", expand=True)

    # Memasukkan data ke tabel
    for pelanggan in daftar_pelanggan:
        tabel_pelanggan.insert(
            "",
            "end",
            values=(
                pelanggan["id_pelanggan"],
                pelanggan["nama_pelanggan"],
                pelanggan["alamat"],
                pelanggan["no_telepon"],
                pelanggan["email"]
            )
        )


# ==========================================
# HALAMAN DATA PENGGUNA
# ==========================================

def tampilkan_data_pengguna():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    global tabel_pengguna

    # Membersihkan halaman sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Data Pengguna",
        font=("Arial", 20, "bold"),
        bg="white"
    ).pack(anchor="w", padx=10, pady=15)

    # Tombol tambah pengguna
    tombol_tambah = tk.Button(
        content,
        text="+ Tambah Pengguna",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        command=form_tambah_pengguna
    )
    tombol_tambah.pack(anchor="w", padx=10, pady=5)

    # Tombol edit pengguna
    tombol_edit = tk.Button(
        content,
        text="Edit Pengguna",
        font=("Arial", 10, "bold"),
        bg="#ffc107",
        fg="black",
        relief="flat",
        padx=15,
        pady=7,
        command=edit_data_pengguna
    )
    tombol_edit.pack(anchor="w", padx=10, pady=5)

    # Tombol hapus pengguna
    tombol_hapus = tk.Button(
        content,
        text="Hapus Pengguna",
        font=("Arial", 10, "bold"),
        bg="#dc3545",
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        command=hapus_data_pengguna
    )
    tombol_hapus.pack(anchor="w", padx=10, pady=5)

    # Membuat tabel pengguna
    frame_tabel = tk.Frame(content, bg="white")
    frame_tabel.pack(fill="both", expand=True, padx=10, pady=10)

    kolom = (
        "id_pengguna",
        "nama_pengguna",
        "username",
        "role"
    )

    tabel_pengguna = ttk.Treeview(
        frame_tabel,
        columns=kolom,
        show="headings",
        height=15
    )

    tabel_pengguna.heading(
        "id_pengguna",
        text="ID"
    )

    tabel_pengguna.heading(
        "nama_pengguna",
        text="Nama Pengguna"
    )

    tabel_pengguna.heading(
        "username",
        text="Username"
    )

    tabel_pengguna.heading(
        "role",
        text="Role"
    )

    tabel_pengguna.column("id_pengguna", width=60, anchor="center")
    tabel_pengguna.column("nama_pengguna", width=200)
    tabel_pengguna.column("username", width=150)
    tabel_pengguna.column("role", width=100, anchor="center")

    tabel_pengguna.pack(fill="both", expand=True)

    # Mengambil data dari database
    data_pengguna = get_all_pengguna()

    for pengguna in data_pengguna:

        tabel_pengguna.insert(
            "",
            "end",
            values=(
                pengguna["id_pengguna"],
                pengguna["nama_pengguna"],
                pengguna["username"],
                pengguna["role"]
            )
        )

# ==========================================
# FORM TAMBAH PENGGUNA
# ==========================================

def form_tambah_pengguna():

    form = tk.Toplevel(root)
    form.title("Tambah Pengguna")
    form.geometry("450x450")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM TAMBAH PENGGUNA",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    # Nama pengguna
    tk.Label(form, text="Nama Pengguna").pack(anchor="w", padx=30)

    input_nama = tk.Entry(form, width=45)
    input_nama.pack(padx=30, pady=5)

    # Username
    tk.Label(form, text="Username").pack(anchor="w", padx=30)

    input_username = tk.Entry(form, width=45)
    input_username.pack(padx=30, pady=5)

    # Password
    tk.Label(form, text="Password").pack(anchor="w", padx=30)

    input_password = tk.Entry(
        form,
        width=45,
        show="*"
    )
    input_password.pack(padx=30, pady=5)

    # Role
    tk.Label(form, text="Role Pengguna").pack(anchor="w", padx=30)

    input_role = ttk.Combobox(
        form,
        values=["admin", "kasir"],
        state="readonly",
        width=42
    )
    input_role.pack(padx=30, pady=5)
    input_role.set("kasir")

    # Fungsi simpan
    def simpan_pengguna():

        nama = input_nama.get().strip()
        username = input_username.get().strip()
        password = input_password.get()
        role = input_role.get()

        if not nama or not username or not password or not role:
            messagebox.showwarning(
                "Peringatan",
                "Semua kolom wajib diisi!"
            )
            return

        if len(password) < 8:
            messagebox.showwarning(
                "Peringatan",
                "Password minimal 8 karakter!"
            )
            return

        berhasil = tambah_pengguna(
            nama,
            username,
            password,
            role
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Pengguna berhasil ditambahkan!"
            )

            form.destroy()
            tampilkan_data_pengguna()

        else:
            messagebox.showerror(
                "Gagal",
                "Pengguna gagal ditambahkan. Periksa apakah username sudah digunakan."
            )

    # Tombol simpan
    tk.Button(
        form,
        text="Simpan Pengguna",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_pengguna
    ).pack(pady=20)

# ==========================================
# MEMILIH PENGGUNA UNTUK DIEDIT
# ==========================================

def edit_data_pengguna():

    pilihan = tabel_pengguna.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih pengguna yang ingin diedit terlebih dahulu!"
        )
        return

    data = tabel_pengguna.item(pilihan[0])
    nilai = data["values"]

    id_pengguna = int(nilai[0])

    form_edit_pengguna(id_pengguna)


# ==========================================
# FORM EDIT PENGGUNA
# ==========================================

def form_edit_pengguna(id_pengguna):

    pengguna = get_pengguna_by_id(id_pengguna)

    if pengguna is None:
        messagebox.showerror(
            "Error",
            "Data pengguna tidak ditemukan!"
        )
        return

    form = tk.Toplevel(root)
    form.title("Edit Pengguna")
    form.geometry("450x480")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM EDIT PENGGUNA",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    # Nama pengguna
    tk.Label(form, text="Nama Pengguna").pack(anchor="w", padx=30)

    input_nama = tk.Entry(form, width=45)
    input_nama.pack(padx=30, pady=5)
    input_nama.insert(0, pengguna["nama_pengguna"])

    # Username
    tk.Label(form, text="Username").pack(anchor="w", padx=30)

    input_username = tk.Entry(form, width=45)
    input_username.pack(padx=30, pady=5)
    input_username.insert(0, pengguna["username"])

    # Password baru
    tk.Label(
        form,
        text="Password Baru (kosongkan jika tidak diubah)"
    ).pack(anchor="w", padx=30)

    input_password = tk.Entry(
        form,
        width=45,
        show="*"
    )
    input_password.pack(padx=30, pady=5)

    # Role
    tk.Label(form, text="Role Pengguna").pack(anchor="w", padx=30)

    input_role = ttk.Combobox(
        form,
        values=["admin", "kasir"],
        state="readonly",
        width=42
    )
    input_role.pack(padx=30, pady=5)
    input_role.set(pengguna["role"])

    # Fungsi simpan perubahan
    def simpan_perubahan():

        nama = input_nama.get().strip()
        username = input_username.get().strip()
        password = input_password.get()
        role = input_role.get()

        if not nama or not username or not role:
            messagebox.showwarning(
                "Peringatan",
                "Nama, username, dan role wajib diisi!"
            )
            return

        if password and len(password) < 8:
            messagebox.showwarning(
                "Peringatan",
                "Password baru minimal 8 karakter!"
            )
            return

        berhasil = update_pengguna(
            id_pengguna,
            nama,
            username,
            password,
            role
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Data pengguna berhasil diperbarui!"
            )

            form.destroy()
            tampilkan_data_pengguna()

        else:
            messagebox.showerror(
                "Gagal",
                "Data pengguna gagal diperbarui. Periksa apakah username sudah digunakan."
            )

    tk.Button(
        form,
        text="Simpan Perubahan",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_perubahan
    ).pack(pady=20)

# ==========================================
# HAPUS PENGGUNA
# ==========================================

def hapus_data_pengguna():

    pilihan = tabel_pengguna.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih pengguna yang ingin dihapus terlebih dahulu!"
        )
        return

    data = tabel_pengguna.item(pilihan[0])
    nilai = data["values"]

    id_pengguna = int(nilai[0])
    nama_pengguna = nilai[1]

    # Mencegah penghapusan pengguna yang sedang dipakai
    # untuk menjalankan aplikasi saat ini tidak otomatis,
    # tetapi setidaknya pengguna perlu konfirmasi.
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Hapus",
        f"Apakah kamu yakin ingin menghapus pengguna {nama_pengguna}?"
    )

    if not konfirmasi:
        return

    berhasil = hapus_pengguna(id_pengguna)

    if berhasil:
        messagebox.showinfo(
            "Berhasil",
            "Data pengguna berhasil dihapus!"
        )

        tampilkan_data_pengguna()

    else:
        messagebox.showerror(
            "Gagal",
            "Pengguna gagal dihapus. Akun mungkin masih digunakan dalam riwayat transaksi."
        )


def edit_data_pelanggan():

    # Mengambil pelanggan yang dipilih
    pilihan = tabel_pelanggan.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih pelanggan yang ingin diedit terlebih dahulu!"
        )
        return

    # Mengambil data pelanggan dari tabel
    data = tabel_pelanggan.item(pilihan[0])
    nilai = data["values"]

    id_pelanggan = int(nilai[0])

    # Membuka form edit pelanggan
    form_edit_pelanggan(id_pelanggan)

def form_edit_pelanggan(id_pelanggan):

    # Mengambil data pelanggan dari database
    connection = get_connection()

    if connection is None:
        messagebox.showerror(
            "Error",
            "Tidak dapat terhubung ke database!"
        )
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM pelanggan WHERE id_pelanggan = %s",
            (id_pelanggan,)
        )

        pelanggan = cursor.fetchone()

    except Exception as e:
        messagebox.showerror("Error", str(e))
        return

    finally:
        if cursor:
            cursor.close()
        connection.close()

    if pelanggan is None:
        messagebox.showerror(
            "Error",
            "Data pelanggan tidak ditemukan!"
        )
        return

    # Membuat jendela form edit
    form = tk.Toplevel(root)
    form.title("Edit Pelanggan")
    form.geometry("450x500")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM EDIT PELANGGAN",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    # Input nama pelanggan
    tk.Label(form, text="Nama Pelanggan").pack(anchor="w", padx=30)
    input_nama = tk.Entry(form, width=45)
    input_nama.pack(padx=30, pady=5)
    input_nama.insert(0, pelanggan["nama_pelanggan"])

    # Input alamat
    tk.Label(form, text="Alamat").pack(anchor="w", padx=30)
    input_alamat = tk.Entry(form, width=45)
    input_alamat.pack(padx=30, pady=5)
    input_alamat.insert(0, pelanggan["alamat"] or "")

    # Input nomor telepon
    tk.Label(form, text="Nomor Telepon").pack(anchor="w", padx=30)

    validasi_angka = form.register(
        lambda teks: teks.isdecimal() or teks == ""
    )

    input_telepon = tk.Entry(
        form,
        width=45,
        validate="key",
        validatecommand=(validasi_angka, "%P")
    )
    input_telepon.pack(padx=30, pady=5)
    input_telepon.insert(0, pelanggan["no_telepon"] or "")

    # Input email
    tk.Label(form, text="Email").pack(anchor="w", padx=30)
    input_email = tk.Entry(form, width=45)
    input_email.pack(padx=30, pady=5)
    input_email.insert(0, pelanggan["email"] or "")

    # Fungsi menyimpan perubahan
    def simpan_perubahan():

        nama = input_nama.get().strip()
        alamat = input_alamat.get().strip()
        telepon = input_telepon.get().strip()
        email = input_email.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama pelanggan harus diisi!"
            )
            return

        berhasil = update_pelanggan(
            id_pelanggan,
            nama,
            alamat,
            telepon,
            email
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Data pelanggan berhasil diperbarui!"
            )
            form.destroy()
            tampilkan_data_pelanggan()
        else:
            messagebox.showerror(
                "Gagal",
                "Data pelanggan gagal diperbarui!"
            )

    # Tombol simpan
    tk.Button(
        form,
        text="Simpan Perubahan",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_perubahan
    ).pack(pady=20)


def hapus_data_pelanggan():

    # Mengambil pelanggan yang dipilih
    pilihan = tabel_pelanggan.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih pelanggan yang ingin dihapus terlebih dahulu!"
        )
        return

    # Mengambil data pelanggan dari tabel
    data = tabel_pelanggan.item(pilihan[0])
    nilai = data["values"]

    id_pelanggan = int(nilai[0])
    nama_pelanggan = nilai[1]

    # Konfirmasi penghapusan
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Hapus",
        f"Apakah kamu yakin ingin menghapus pelanggan {nama_pelanggan}?"
    )

    if not konfirmasi:
        return

    # Menghapus pelanggan dari database
    berhasil = hapus_pelanggan(id_pelanggan)

    if berhasil:
        messagebox.showinfo(
            "Berhasil",
            "Data pelanggan berhasil dihapus!"
        )

        tampilkan_data_pelanggan()

    else:
        messagebox.showerror(
            "Gagal",
            "Data pelanggan gagal dihapus!"
        )


def form_tambah_pelanggan():

    # Membuat jendela form
    form = tk.Toplevel(root)
    form.title("Tambah Pelanggan")
    form.geometry("450x500")
    form.configure(bg="white")
    form.resizable(False, False)

    tk.Label(
        form,
        text="Tambah Data Pelanggan",
        font=("Arial", 16, "bold"),
        bg="white"
    ).pack(pady=15)

    # Input nama pelanggan
    tk.Label(
        form,
        text="Nama Pelanggan",
        bg="white"
    ).pack(anchor="w", padx=30)

    input_nama = tk.Entry(form, width=45)
    input_nama.pack(padx=30, pady=5)

    # Input alamat
    tk.Label(
        form,
        text="Alamat",
        bg="white"
    ).pack(anchor="w", padx=30)

    input_alamat = tk.Entry(form, width=45)
    input_alamat.pack(padx=30, pady=5)

    # Input nomor telepon (hanya angka)
    tk.Label(
        form,
        text="Nomor Telepon",
        bg="white"
    ).pack(anchor="w", padx=30)

    validasi_angka = form.register(
        lambda teks: teks.isdecimal() or teks == ""
    )

    input_telepon = tk.Entry(
        form,
        width=45,
        validate="key",
        validatecommand=(validasi_angka, "%P")
    )
    input_telepon.pack(padx=30, pady=5)

    # Input email
    tk.Label(
        form,
        text="Email",
        bg="white"
    ).pack(anchor="w", padx=30)

    input_email = tk.Entry(form, width=45)
    input_email.pack(padx=30, pady=5)

    # Fungsi menyimpan pelanggan
    def simpan_pelanggan():

        nama = input_nama.get().strip()
        alamat = input_alamat.get().strip()
        telepon = input_telepon.get().strip()
        email = input_email.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama pelanggan tidak boleh kosong!"
            )
            return

        berhasil = tambah_pelanggan(
            nama,
            alamat,
            telepon,
            email
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Data pelanggan berhasil ditambahkan!"
            )

            form.destroy()
            tampilkan_data_pelanggan()

        else:
            messagebox.showerror(
                "Gagal",
                "Data pelanggan gagal ditambahkan!"
            )

    # Tombol simpan
    tk.Button(
        form,
        text="Simpan Pelanggan",
        command=simpan_pelanggan,
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=15,
        pady=7
    ).pack(pady=20)


def edit_data_supplier():

    # Mengambil supplier yang dipilih
    pilihan = tabel_supplier.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih supplier yang ingin diedit terlebih dahulu!"
        )
        return

    # Mengambil data supplier dari tabel
    data = tabel_supplier.item(pilihan[0])
    nilai = data["values"]

    id_supplier = int(nilai[0])

    # Membuka form edit supplier
    form_edit_supplier(id_supplier)

def form_edit_supplier(id_supplier):

    # Mengambil data supplier berdasarkan ID
    connection = get_connection()

    if connection is None:
        messagebox.showerror(
            "Error",
            "Koneksi database gagal!"
        )
        return

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM supplier WHERE id_supplier = %s",
            (id_supplier,)
        )

        supplier = cursor.fetchone()

    except Exception as e:
        messagebox.showerror("Error", str(e))
        return

    finally:
        cursor.close()
        connection.close()

    if supplier is None:
        messagebox.showerror(
            "Error",
            "Data supplier tidak ditemukan!"
        )
        return

    # Membuat jendela form edit
    form = tk.Toplevel(root)
    form.title("Edit Supplier")
    form.geometry("450x500")
    form.configure(bg="white")
    form.resizable(False, False)

    tk.Label(
        form,
        text="Edit Data Supplier",
        font=("Arial", 16, "bold"),
        bg="white"
    ).pack(pady=15)

    # Input nama supplier
    tk.Label(form, text="Nama Supplier", bg="white").pack(anchor="w", padx=30)
    input_nama = tk.Entry(form, width=45)
    input_nama.pack(padx=30, pady=5)
    input_nama.insert(0, supplier["nama_supplier"])

    # Input alamat
    tk.Label(form, text="Alamat", bg="white").pack(anchor="w", padx=30)
    input_alamat = tk.Entry(form, width=45)
    input_alamat.pack(padx=30, pady=5)
    input_alamat.insert(0, supplier["alamat"] or "")

    
    # Input nomor telepon (hanya menerima angka)
    tk.Label(
        form,
        text="Nomor Telepon",
        bg="white"
    ).pack(anchor="w", padx=30)

    validasi_angka = form.register(
        lambda teks: teks.isdecimal() or teks == ""
    )

    input_telepon = tk.Entry(
        form,
        width=45,
        validate="key",
        validatecommand=(validasi_angka, "%P")
    )

    input_telepon.pack(padx=30, pady=5)
    input_telepon.insert(0, supplier["no_telepon"] or "")


    # Input email
    tk.Label(form, text="Email", bg="white").pack(anchor="w", padx=30)
    input_email = tk.Entry(form, width=45)
    input_email.pack(padx=30, pady=5)
    input_email.insert(0, supplier["email"] or "")

    def simpan_perubahan():

        nama = input_nama.get().strip()
        alamat = input_alamat.get().strip()
        telepon = input_telepon.get().strip()
        email = input_email.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama supplier tidak boleh kosong!"
            )
            return

        berhasil = update_supplier(
            id_supplier,
            nama,
            alamat,
            telepon,
            email
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Data supplier berhasil diperbarui!"
            )
            form.destroy()
            tampilkan_data_supplier()
        else:
            messagebox.showerror(
                "Gagal",
                "Data supplier gagal diperbarui!"
            )

    tk.Button(
        form,
        text="Simpan Perubahan",
        command=simpan_perubahan,
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=15,
        pady=7
    ).pack(pady=20)


def hapus_data_supplier():

    # Mengambil supplier yang dipilih
    pilihan = tabel_supplier.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih supplier yang ingin dihapus terlebih dahulu!"
        )
        return

    # Mengambil ID supplier dari tabel
    data = tabel_supplier.item(pilihan[0])
    nilai = data["values"]

    id_supplier = int(nilai[0])
    nama_supplier = nilai[1]

    # Meminta konfirmasi sebelum menghapus
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Hapus",
        f"Apakah kamu yakin ingin menghapus supplier '{nama_supplier}'?"
    )

    if not konfirmasi:
        return

    # Menghapus supplier dari database
    berhasil = hapus_supplier(id_supplier)

    if berhasil:
        messagebox.showinfo(
            "Berhasil",
            "Data supplier berhasil dihapus!"
        )

        tampilkan_data_supplier()

    else:
        messagebox.showerror(
            "Gagal",
            "Data supplier gagal dihapus!"
        )


def form_tambah_supplier():

    form = tk.Toplevel(root)
    form.title("Tambah Supplier")
    form.geometry("450x500")
    form.configure(bg="#f4f6f9")
    form.resizable(False, False)

    tk.Label(
        form,
        text="FORM TAMBAH SUPPLIER",
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#1e3a5f"
    ).pack(pady=20)

    frame_form = tk.Frame(form, bg="#f4f6f9")
    frame_form.pack(padx=25, fill="x")

    # Input nama supplier
    tk.Label(
        frame_form,
        text="Nama Supplier",
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_nama = tk.Entry(frame_form, font=("Arial", 10))
    input_nama.pack(fill="x", pady=(5, 15))

    # Input alamat
    tk.Label(
        frame_form,
        text="Alamat",
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_alamat = tk.Entry(frame_form, font=("Arial", 10))
    input_alamat.pack(fill="x", pady=(5, 15))

    
    # Input nomor telepon (hanya menerima angka)
    tk.Label(
        form,
        text="Nomor Telepon",
        bg="white"
    ).pack(anchor="w", padx=30)

    validasi_angka = form.register(
        lambda teks: teks.isdecimal() or teks == ""
    )

    input_telepon = tk.Entry(
        form,
        width=45,
        validate="key",
        validatecommand=(validasi_angka, "%P")
    )

    input_telepon.pack(padx=30, pady=5)


    input_telepon = tk.Entry(frame_form, font=("Arial", 10))
    input_telepon.pack(fill="x", pady=(5, 15))

    # Input email
    tk.Label(
        frame_form,
        text="Email",
        bg="#f4f6f9"
    ).pack(anchor="w")

    input_email = tk.Entry(frame_form, font=("Arial", 10))
    input_email.pack(fill="x", pady=(5, 15))

    def simpan_supplier():

        nama = input_nama.get().strip()
        alamat = input_alamat.get().strip()
        telepon = input_telepon.get().strip()
        email = input_email.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama supplier wajib diisi!"
            )
            return

        berhasil = tambah_supplier(
            nama,
            alamat,
            telepon,
            email
        )

        if berhasil:
            messagebox.showinfo(
                "Berhasil",
                "Supplier berhasil ditambahkan!"
            )

            form.destroy()
            tampilkan_data_supplier()

        else:
            messagebox.showerror(
                "Gagal",
                "Supplier gagal ditambahkan!"
            )

    tk.Button(
        form,
        text="Simpan Supplier",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=simpan_supplier
    ).pack(pady=15)

def tampilkan_transaksi():

    if not pastikan_role(["admin", "kasir"]):
        return

    # Membersihkan halaman sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Mengambil data dari database
    data_barang = get_all_barang()
    data_pelanggan = get_all_pelanggan()
    data_pengguna = get_all_pengguna()

    keranjang = []

    # Frame pilihan pelanggan dan pengguna
    frame_atas = tk.Frame(
        content,
        bg="#f4f6f9"
    )
    frame_atas.pack(fill="x", padx=15, pady=10)

    # Label pelanggan
    tk.Label(
        frame_atas,
        text="Pelanggan:",
        font=("Arial", 10, "bold"),
        bg="#f4f6f9"
    ).grid(row=0, column=0, padx=5, pady=5, sticky="w")

    # Combobox pelanggan
    pilihan_pelanggan = ttk.Combobox(
        frame_atas,
        width=30,
        state="readonly"
    )
    pilihan_pelanggan.grid(
        row=0, column=1, padx=5, pady=5
    )

    # Label pengguna
    tk.Label(
        frame_atas,
        text="Pengguna:",
        font=("Arial", 10, "bold"),
        bg="#f4f6f9"
    ).grid(row=0, column=2, padx=5, pady=5, sticky="w")

    # Combobox pengguna
    pilihan_pengguna = ttk.Combobox(
        frame_atas,
        width=30,
        state="readonly"
    )
    pilihan_pengguna.grid(
        row=0, column=3, padx=5, pady=5
    )


    # Menyiapkan pilihan pelanggan
    map_pelanggan = {}

    for pelanggan in data_pelanggan:
        label = (
            f'{pelanggan["id_pelanggan"]} - '
            f'{pelanggan["nama_pelanggan"]}'
        )
        map_pelanggan[label] = pelanggan["id_pelanggan"]

    pilihan_pelanggan["values"] = list(map_pelanggan.keys())

    # Menyiapkan pilihan pengguna
    map_pengguna = {}

    if pengguna_login["role"] == "kasir":

        pengguna = pengguna_login

        label = (
            f'{pengguna["id_pengguna"]} - '
            f'{pengguna["nama_pengguna"]} '
            f'({pengguna["role"]})'
        )

        map_pengguna[label] = pengguna["id_pengguna"]

        pilihan_pengguna["values"] = [label]
        pilihan_pengguna.set(label)
        pilihan_pengguna.config(state="disabled")

    else:

        for pengguna in data_pengguna:
            label = (
                f'{pengguna["id_pengguna"]} - '
                f'{pengguna["nama_pengguna"]} '
                f'({pengguna["role"]})'
            )

            map_pengguna[label] = pengguna["id_pengguna"]

        pilihan_pengguna["values"] = list(map_pengguna.keys())
        pilihan_pengguna.config(state="readonly")

   
    # Frame pemilihan barang
    frame_barang = tk.LabelFrame(
        content,
        text="Pilih Barang",
        font=("Arial", 11, "bold"),
        bg="#f4f6f9",
        padx=10,
        pady=10
    )
    frame_barang.pack(fill="x", padx=15, pady=10)

    # Label barang
    tk.Label(
        frame_barang,
        text="Nama Barang:",
        bg="#f4f6f9"
    ).grid(row=0, column=0, padx=5, pady=5)

    # Combobox barang
    pilihan_barang = ttk.Combobox(
        frame_barang,
        width=40,
        state="readonly"
    )
    pilihan_barang.grid(
        row=0, column=1, padx=5, pady=5
    )

    # Menyiapkan pilihan barang
    map_barang = {}

    for barang in data_barang:
        label = (
            f'{barang["kode_barang"]} - '
            f'{barang["nama_barang"]} '
            f'(Stok: {barang["stok"]})'
        )
        map_barang[label] = barang

    pilihan_barang["values"] = list(map_barang.keys())

    # Label jumlah
    tk.Label(
        frame_barang,
        text="Jumlah:",
        bg="#f4f6f9"
    ).grid(row=0, column=2, padx=5, pady=5)

    # Input jumlah
    input_jumlah = tk.Entry(
        frame_barang,
        width=10
    )
    input_jumlah.grid(
        row=0, column=3, padx=5, pady=5
    )

    # Frame keranjang
    frame_keranjang = tk.LabelFrame(
        content,
        text="Daftar Barang yang Dibeli",
        font=("Arial", 11, "bold"),
        bg="#f4f6f9",
        padx=10,
        pady=10
    )
    frame_keranjang.pack(fill="both", expand=True, padx=15, pady=5)

    kolom = (
        "kode",
        "nama",
        "harga",
        "jumlah",
        "subtotal"
    )

    tabel_keranjang = ttk.Treeview(
        frame_keranjang,
        columns=kolom,
        show="headings",
        height=8
    )

    tabel_keranjang.heading("kode", text="Kode Barang")
    tabel_keranjang.heading("nama", text="Nama Barang")
    tabel_keranjang.heading("harga", text="Harga")
    tabel_keranjang.heading("jumlah", text="Jumlah")
    tabel_keranjang.heading("subtotal", text="Subtotal")

    tabel_keranjang.column("kode", width=110)
    tabel_keranjang.column("nama", width=200)
    tabel_keranjang.column("harga", width=130)
    tabel_keranjang.column("jumlah", width=80)
    tabel_keranjang.column("subtotal", width=140)

    tabel_keranjang.pack(fill="both", expand=True)

    # Label total
    label_total = tk.Label(
        content,
        text="Total: Rp 0",
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#1d3557"
    )
    label_total.pack(anchor="e", padx=25, pady=5)

    # Frame pembayaran
    frame_bayar = tk.Frame(content, bg="#f4f6f9")
    frame_bayar.pack(fill="x", padx=15, pady=10)

    tk.Label(
        frame_bayar,
        text="Uang Bayar:",
        bg="#f4f6f9"
    ).grid(row=0, column=0, padx=5)

    input_bayar = tk.Entry(frame_bayar, width=20)
    input_bayar.grid(row=0, column=1, padx=5)

    label_kembalian = tk.Label(
        frame_bayar,
        text="Kembalian: Rp 0",
        font=("Arial", 12, "bold"),
        bg="#f4f6f9",
        fg="#198754"
    )
    label_kembalian.grid(row=0, column=2, padx=15)

    # Memperbarui total belanja
    def perbarui_total():

        total = sum(
            item["subtotal"] for item in keranjang
        )

        label_total.config(
            text=f"Total: Rp {total:,.0f}"
        )

        return total

    # Menambahkan barang ke keranjang
    def tambah_ke_keranjang():

        pilihan = pilihan_barang.get()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih barang terlebih dahulu!"
            )
            return

        try:
            jumlah = int(input_jumlah.get())

            if jumlah <= 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Jumlah harus berupa angka lebih dari 0!"
            )
            return

        barang = map_barang[pilihan]

        id_barang = barang["id_barang"]
        stok = int(barang["stok"])

        jumlah_lama = sum(
            item["jumlah"]
            for item in keranjang
            if item["id_barang"] == id_barang
        )

        if jumlah_lama + jumlah > stok:
            messagebox.showwarning(
                "Stok Tidak Cukup",
                f"Stok tersedia hanya {stok}."
            )
            return

        harga = Decimal(str(barang["harga_jual"]))

        item_lama = next(
            (
                item for item in keranjang
                if item["id_barang"] == id_barang
            ),
            None
        )

        if item_lama:
            item_lama["jumlah"] += jumlah
            item_lama["subtotal"] = (
                item_lama["harga_jual"] *
                item_lama["jumlah"]
            )

        else:
            keranjang.append({
                "id_barang": id_barang,
                "kode_barang": barang["kode_barang"],
                "nama_barang": barang["nama_barang"],
                "harga_jual": harga,
                "jumlah": jumlah,
                "subtotal": harga * jumlah
            })

        perbarui_tabel()
        perbarui_total()

        input_jumlah.delete(0, tk.END)

    # Menampilkan isi keranjang
    def perbarui_tabel():

        for baris in tabel_keranjang.get_children():
            tabel_keranjang.delete(baris)

        for item in keranjang:
            tabel_keranjang.insert(
                "",
                "end",
                iid=str(item["id_barang"]),
                values=(
                    item["kode_barang"],
                    item["nama_barang"],
                    f'Rp {item["harga_jual"]:,.0f}',
                    item["jumlah"],
                    f'Rp {item["subtotal"]:,.0f}'
                )
            )

    # Menghapus barang dari keranjang
    def hapus_dari_keranjang():

        pilihan = tabel_keranjang.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih barang yang ingin dihapus!"
            )
            return

        id_barang = int(pilihan[0])

        keranjang[:] = [
            item for item in keranjang
            if item["id_barang"] != id_barang
        ]

        perbarui_tabel()
        perbarui_total()

    # Menghitung kembalian
    def hitung_kembalian():

        try:
            uang = Decimal(input_bayar.get().strip())
            total = Decimal(str(perbarui_total()))

            if uang < 0:
                raise ValueError

            kembalian = uang - total

            label_kembalian.config(
                text=f"Kembalian: Rp {max(kembalian, Decimal('0')):,.0f}"
            )

            if uang < total:
                messagebox.showwarning(
                    "Pembayaran Kurang",
                    "Uang pembayaran belum mencukupi."
                )

        except Exception:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan nominal pembayaran yang benar!"
            )

    # Menyimpan transaksi
    def proses_transaksi():

        if not keranjang:
            messagebox.showwarning(
                "Peringatan",
                "Keranjang masih kosong!"
            )
            return

        pelanggan = pilihan_pelanggan.get()
        pengguna = pilihan_pengguna.get()

        if not pelanggan or not pengguna:
            messagebox.showwarning(
                "Peringatan",
                "Pilih pelanggan dan pengguna terlebih dahulu!"
            )
            return

        try:
            uang = Decimal(input_bayar.get().strip())

            if uang < 0:
                raise ValueError

        except Exception:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan uang pembayaran yang benar!"
            )
            return

        total = Decimal(str(perbarui_total()))

        if uang < total:
            messagebox.showwarning(
                "Pembayaran Kurang",
                "Uang pembayaran belum mencukupi!"
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Transaksi",
            f"Total belanja: Rp {total:,.0f}\n"
            f"Uang bayar: Rp {uang:,.0f}\n"
            f"Kembalian: Rp {uang - total:,.0f}\n\n"
            "Simpan transaksi ini?"
        )

        if not konfirmasi:
            return

        berhasil, pesan = simpan_transaksi(
            map_pelanggan[pelanggan],
            map_pengguna[pengguna],
            keranjang,
            uang
        )

        if berhasil:
            messagebox.showinfo(
                "Transaksi Berhasil",
                f"Transaksi berhasil disimpan!\n"
                f"Kode Transaksi: {pesan}"
            )

            tampilkan_transaksi()

        else:
            messagebox.showerror(
                "Transaksi Gagal",
                pesan
            )

    # Tombol tambah barang
    tk.Button(
        frame_barang,
        text="+ Tambah ke Keranjang",
        bg="#198754",
        fg="white",
        command=tambah_ke_keranjang
    ).grid(row=0, column=4, padx=10)

    # Tombol hapus barang
    tk.Button(
        frame_keranjang,
        text="Hapus Barang dari Keranjang",
        bg="#dc3545",
        fg="white",
        command=hapus_dari_keranjang
    ).pack(anchor="e", pady=5)

    # Tombol pembayaran
    tk.Button(
        frame_bayar,
        text="Hitung Kembalian",
        bg="#0d6efd",
        fg="white",
        command=hitung_kembalian
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        frame_bayar,
        text="Simpan Transaksi",
        bg="#198754",
        fg="white",
        font=("Arial", 10, "bold"),
        command=proses_transaksi
    ).grid(row=0, column=4, padx=10)

def tampilkan_riwayat_penjualan():

    # Memeriksa hak akses Admin dan Kasir
    if not pastikan_role(["admin", "kasir"]):
        return

    global tabel_riwayat

    # Membersihkan halaman sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Riwayat Penjualan",
        font=("Arial", 22, "bold"),
        bg="#f4f6f9",
        fg="#203f63"
    ).pack(anchor="w", padx=10, pady=10)

    # Tombol refresh
    tombol_refresh = tk.Button(
        content,
        text="Refresh Riwayat",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        command=tampilkan_riwayat_penjualan
    )
    tombol_refresh.pack(anchor="w", padx=10, pady=5)

    # Tombol detail transaksi
    tombol_detail = tk.Button(
        content,
        text="Lihat Detail Transaksi",
        font=("Arial", 10, "bold"),
        bg="#ffc107",
        fg="black",
        relief="flat",
        padx=15,
        pady=7,
        command=lihat_detail_riwayat
    )
    tombol_detail.pack(anchor="w", padx=10, pady=5)

    # Membuat frame tabel
    frame_tabel = tk.Frame(content, bg="white")
    frame_tabel.pack(fill="both", expand=True, padx=10, pady=10)

    # Kolom tabel
    kolom = (
        "id_penjualan",
        "kode_transaksi",
        "tanggal",
        "pelanggan",
        "pengguna",
        "total",
        "uang_bayar",
        "kembalian"
    )

    tabel_riwayat = ttk.Treeview(
        frame_tabel,
        columns=kolom,
        show="headings",
         height=12
    )

    # Judul kolom
    tabel_riwayat.heading("id_penjualan", text="ID")
    tabel_riwayat.heading("kode_transaksi", text="Kode Transaksi")
    tabel_riwayat.heading("tanggal", text="Tanggal & Waktu")
    tabel_riwayat.heading("pelanggan", text="Pelanggan")
    tabel_riwayat.heading("pengguna", text="Kasir")
    tabel_riwayat.heading("total", text="Total Harga")
    tabel_riwayat.heading("uang_bayar", text="Uang Bayar")
    tabel_riwayat.heading("kembalian", text="Kembalian")

    # Lebar kolom
    tabel_riwayat.column("id_penjualan", width=50, anchor="center")
    tabel_riwayat.column("kode_transaksi", width=140, anchor="center")
    tabel_riwayat.column("tanggal", width=150, anchor="center")
    tabel_riwayat.column("pelanggan", width=150)
    tabel_riwayat.column("pengguna", width=130)
    tabel_riwayat.column("total", width=120, anchor="e")
    tabel_riwayat.column("uang_bayar", width=120, anchor="e")
    tabel_riwayat.column("kembalian", width=120, anchor="e")

    # Scrollbar horizontal
    scrollbar_x = ttk.Scrollbar(
        frame_tabel,
        orient="horizontal",
        command=tabel_riwayat.xview
    )

    tabel_riwayat.configure(
        xscrollcommand=scrollbar_x.set
    )

    tabel_riwayat.pack(fill="both", expand=True)
    scrollbar_x.pack(fill="x")

    # Mengambil data riwayat dari database
    data_riwayat = get_all_riwayat_penjualan()

    # Memasukkan data ke tabel
    for transaksi in data_riwayat:

        tabel_riwayat.insert(
            "",
            "end",
            values=(
            transaksi["id_penjualan"],
            transaksi["kode_transaksi"],
            transaksi["tanggal_penjualan"],
            transaksi["nama_pelanggan"],
            transaksi["nama_pengguna"],
            transaksi["total_harga"],
            transaksi["uang_bayar"],
            transaksi["kembalian"]
            )
        )

    if not data_riwayat:
        messagebox.showinfo(
            "Informasi",
            "Belum ada riwayat transaksi penjualan."
        )


def lihat_detail_riwayat():

    # Memeriksa transaksi yang dipilih
    pilihan = tabel_riwayat.selection()

    if not pilihan:
        messagebox.showwarning(
            "Peringatan",
            "Pilih transaksi yang ingin dilihat detailnya!"
        )
        return

    # Mengambil ID transaksi
    data = tabel_riwayat.item(pilihan[0])
    nilai = data["values"]

    id_penjualan = int(nilai[0])

    # Mengambil detail transaksi
    detail = get_detail_riwayat_penjualan(id_penjualan)

    if not detail:
        messagebox.showinfo(
            "Informasi",
            "Detail barang untuk transaksi ini tidak ditemukan."
        )
        return

    # Membuat jendela detail
    form = tk.Toplevel(root)
    form.title("Detail Transaksi")
    form.geometry("850x450")
    form.configure(bg="#f4f6f9")

    tk.Label(
        form,
        text=f"Detail Transaksi: {nilai[1]}",
        font=("Arial", 16, "bold"),
        bg="#f4f6f9",
        fg="#203f63"
    ).pack(pady=15)

    # Frame tabel detail
    frame_detail = tk.Frame(form)
    frame_detail.pack(fill="both", expand=True, padx=15, pady=10)

    kolom_detail = (
        "kode_barang",
        "nama_barang",
        "jumlah",
        "harga_jual",
        "subtotal"
    )

    tabel_detail = ttk.Treeview(
        frame_detail,
        columns=kolom_detail,
        show="headings"
    )

    tabel_detail.heading("kode_barang", text="Kode Barang")
    tabel_detail.heading("nama_barang", text="Nama Barang")
    tabel_detail.heading("jumlah", text="Jumlah")
    tabel_detail.heading("harga_jual", text="Harga Jual")
    tabel_detail.heading("subtotal", text="Subtotal")

    tabel_detail.column("kode_barang", width=120, anchor="center")
    tabel_detail.column("nama_barang", width=250)
    tabel_detail.column("jumlah", width=80, anchor="center")
    tabel_detail.column("harga_jual", width=150, anchor="e")
    tabel_detail.column("subtotal", width=150, anchor="e")

    tabel_detail.pack(fill="both", expand=True)

    # Memasukkan detail barang ke tabel
    for barang in detail:

        tabel_detail.insert(
            "",
            "end",
            values=(
                barang["kode_barang"],
                barang["nama_barang"],
                barang["jumlah"],
                f"Rp {barang['harga_jual']:,.0f}",
                f"Rp {barang['subtotal']:,.0f}"
            )
        )

    # Tombol tutup
    tk.Button(
        form,
        text="Tutup",
        font=("Arial", 10, "bold"),
        bg="#dc3545",
        fg="white",
        relief="flat",
        padx=20,
        pady=7,
        command=form.destroy
    ).pack(pady=10)

def tampilkan_laporan_penjualan():

    # Memeriksa hak akses Admin
    if not pastikan_role(["admin"]):
        return

    global tabel_laporan, label_jumlah_transaksi, label_total_pendapatan

    # Membersihkan halaman sebelumnya
    for widget in content.winfo_children():
        widget.destroy()

    # Judul halaman
    tk.Label(
        content,
        text="Laporan Penjualan",
        font=("Arial", 22, "bold"),
        bg="#f4f6f9",
        fg="#203f63"
    ).pack(anchor="w", padx=15, pady=10)

    # Frame filter tanggal
    frame_filter = tk.LabelFrame(
        content,
        text="Filter Periode Penjualan",
        font=("Arial", 11, "bold"),
        bg="#f4f6f9",
        padx=10,
        pady=10
    )
    frame_filter.pack(fill="x", padx=15, pady=10)

    tk.Label(
        frame_filter,
        text="Tanggal Awal (YYYY-MM-DD):",
        bg="#f4f6f9"
    ).grid(row=0, column=0, padx=5, pady=5)

    input_tanggal_awal = tk.Entry(
        frame_filter,
        width=18
    )
    input_tanggal_awal.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(
        frame_filter,
        text="Tanggal Akhir (YYYY-MM-DD):",
        bg="#f4f6f9"
    ).grid(row=0, column=2, padx=5, pady=5)

    input_tanggal_akhir = tk.Entry(
        frame_filter,
        width=18
    )
    input_tanggal_akhir.grid(row=0, column=3, padx=5, pady=5)

    # Mengisi tanggal hari ini sebagai nilai awal
    tanggal_hari_ini = datetime.now().strftime("%Y-%m-%d")

    input_tanggal_awal.insert(0, tanggal_hari_ini)
    input_tanggal_akhir.insert(0, tanggal_hari_ini)

    # Frame ringkasan
    frame_ringkasan = tk.Frame(
        content,
        bg="#f4f6f9"
    )
    frame_ringkasan.pack(fill="x", padx=15, pady=10)

    # Kartu jumlah transaksi
    kartu_transaksi = tk.LabelFrame(
        frame_ringkasan,
        text="Jumlah Transaksi",
        bg="white",
        padx=20,
        pady=10
    )
    kartu_transaksi.pack(side="left", fill="both", expand=True, padx=5)

    label_jumlah_transaksi = tk.Label(
        kartu_transaksi,
        text="0",
        font=("Arial", 20, "bold"),
        fg="#0d6efd",
        bg="white"
    )
    label_jumlah_transaksi.pack()

    # Kartu total pendapatan
    kartu_pendapatan = tk.LabelFrame(
        frame_ringkasan,
        text="Total Pendapatan",
        bg="white",
        padx=20,
        pady=10
    )
    kartu_pendapatan.pack(side="left", fill="both", expand=True, padx=5)

    label_total_pendapatan = tk.Label(
        kartu_pendapatan,
        text="Rp 0",
        font=("Arial", 20, "bold"),
        fg="#198754",
        bg="white"
    )
    label_total_pendapatan.pack()

    # Frame tabel
    frame_tabel = tk.LabelFrame(
        content,
        text="Data Laporan Penjualan",
        font=("Arial", 11, "bold"),
        bg="#f4f6f9",
        padx=10,
        pady=10
    )
    frame_tabel.pack(fill="both", expand=True, padx=15, pady=10)

    kolom = (
        "kode",
        "tanggal",
        "pelanggan",
        "kasir",
        "total",
        "bayar",
        "kembalian"
    )

    tabel_laporan = ttk.Treeview(
        frame_tabel,
        columns=kolom,
        show="headings",
        height=12
    )

    tabel_laporan.heading("kode", text="Kode Transaksi")
    tabel_laporan.heading("tanggal", text="Tanggal")
    tabel_laporan.heading("pelanggan", text="Pelanggan")
    tabel_laporan.heading("kasir", text="Kasir")
    tabel_laporan.heading("total", text="Total Harga")
    tabel_laporan.heading("bayar", text="Uang Bayar")
    tabel_laporan.heading("kembalian", text="Kembalian")

    tabel_laporan.column("kode", width=150, anchor="center")
    tabel_laporan.column("tanggal", width=150, anchor="center")
    tabel_laporan.column("pelanggan", width=150)
    tabel_laporan.column("kasir", width=120)
    tabel_laporan.column("total", width=130, anchor="e")
    tabel_laporan.column("bayar", width=130, anchor="e")
    tabel_laporan.column("kembalian", width=130, anchor="e")

    scrollbar = ttk.Scrollbar(
        frame_tabel,
        orient="vertical",
        command=tabel_laporan.yview
    )

    tabel_laporan.configure(
        yscrollcommand=scrollbar.set
    )

    tabel_laporan.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Fungsi untuk mencari laporan
    def cari_laporan():

        tanggal_awal = input_tanggal_awal.get().strip()
        tanggal_akhir = input_tanggal_akhir.get().strip()

        # Validasi format tanggal
        try:
            awal = datetime.strptime(
                tanggal_awal, "%Y-%m-%d"
            ).date()

            akhir = datetime.strptime(
                tanggal_akhir, "%Y-%m-%d"
            ).date()

        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Format tanggal harus YYYY-MM-DD.\n"
                "Contoh: 2026-12-14"
            )
            return

        if awal > akhir:
            messagebox.showwarning(
                "Peringatan",
                "Tanggal awal tidak boleh melebihi tanggal akhir!"
            )
            return

        # Menghapus data tabel sebelumnya
        for baris in tabel_laporan.get_children():
            tabel_laporan.delete(baris)

        # Mengambil data dari repository
        data_laporan = get_laporan_penjualan(
            tanggal_awal,
            tanggal_akhir
        )

        # Menghitung ringkasan
        jumlah_transaksi = len(data_laporan)

        total_pendapatan = sum(
            (Decimal(str(item["total_harga"]))
             for item in data_laporan),
            Decimal("0.00")
        )

        label_jumlah_transaksi.config(
            text=str(jumlah_transaksi)
        )

        label_total_pendapatan.config(
            text=f"Rp {total_pendapatan:,.0f}"
        )

        # Memasukkan data ke tabel
        for transaksi in data_laporan:

            tabel_laporan.insert(
                "",
                "end",
                values=(
                    transaksi["kode_transaksi"],
                    transaksi["tanggal_penjualan"],
                    transaksi["nama_pelanggan"],
                    transaksi["nama_pengguna"],
                    f"Rp {Decimal(str(transaksi['total_harga'])):,.0f}",
                    f"Rp {Decimal(str(transaksi['uang_bayar'])):,.0f}",
                    f"Rp {Decimal(str(transaksi['kembalian'])):,.0f}"
                )
            )

        if not data_laporan:
            messagebox.showinfo(
                "Informasi",
                "Tidak ada transaksi pada periode tersebut."
            )
    
    # Fungsi ekspor laporan ke Excel
    def ekspor_laporan_excel():

        data = tabel_laporan.get_children()

        if not data:
            messagebox.showwarning(
                "Peringatan",
                "Tidak ada data laporan yang dapat diekspor!"
            )
            return

        lokasi_file = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Workbook", "*.xlsx")],
            title="Simpan Laporan Penjualan"
        )

        if not lokasi_file:
            return

        try:
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Laporan Penjualan"

            sheet.merge_cells("A1:G1")
            sheet["A1"] = "LAPORAN PENJUALAN TOKO ALAT TULIS"
            sheet["A1"].font = Font(
                bold=True,
                size=14,
                color="FFFFFF"
            )
            sheet["A1"].fill = PatternFill(
                start_color="203F63",
                end_color="203F63",
                fill_type="solid"
            )
            sheet["A1"].alignment = Alignment(
                horizontal="center"
            )

            sheet.merge_cells("A2:G2")
            sheet["A2"] = (
                f"Periode: {input_tanggal_awal.get()} "
                f"sampai {input_tanggal_akhir.get()}"
            )
            sheet["A2"].alignment = Alignment(
                horizontal="center"
            )

            headers = [
                "Kode Transaksi",
                "Tanggal & Waktu",
                "Pelanggan",
                "Kasir",
                "Total Harga",
                "Uang Bayar",
                "Kembalian"
            ]

            for kolom_index, judul in enumerate(headers, start=1):
                cell = sheet.cell(
                    row=4,
                    column=kolom_index,
                    value=judul
                )
                cell.font = Font(bold=True, color="FFFFFF")
                cell.fill = PatternFill(
                    start_color="198754",
                    end_color="198754",
                    fill_type="solid"
                )
                cell.alignment = Alignment(horizontal="center")

            for nomor_baris, item in enumerate(data, start=5):
                nilai = tabel_laporan.item(item)["values"]

                for nomor_kolom, isi in enumerate(nilai, start=1):
                    sheet.cell(
                        row=nomor_baris,
                        column=nomor_kolom,
                        value=str(isi)
                    )

            lebar_kolom = {
                "A": 22,
                "B": 22,
                "C": 25,
                "D": 20,
                "E": 20,
                "F": 20,
                "G": 20
            }

            for kolom, lebar in lebar_kolom.items():
                sheet.column_dimensions[kolom].width = lebar

            workbook.save(lokasi_file)

            messagebox.showinfo(
                "Berhasil",
                f"Laporan berhasil diekspor ke Excel!\n\n{lokasi_file}"
            )

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Gagal mengekspor laporan Excel:\n{e}"
            )
    
    # Fungsi ekspor laporan ke PDF
    def ekspor_laporan_pdf():

        data = tabel_laporan.get_children()

        if not data:
            messagebox.showwarning(
                "Peringatan",
                "Tidak ada data laporan yang dapat diekspor!"
            )
            return

        lokasi_file = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")],
            title="Simpan Laporan Penjualan"
        )

        if not lokasi_file:
            return

        try:
            dokumen = SimpleDocTemplate(
                lokasi_file,
                pagesize=landscape(A4)
            )

            elemen = []
            styles = getSampleStyleSheet()

            elemen.append(
                Paragraph(
                    "LAPORAN PENJUALAN TOKO ALAT TULIS",
                    styles["Title"]
                )
            )

            elemen.append(Spacer(1, 12))

            periode = (
                f"Periode: {input_tanggal_awal.get()} "
                f"sampai {input_tanggal_akhir.get()}"
            )

            elemen.append(
                Paragraph(periode, styles["Normal"])
            )

            elemen.append(Spacer(1, 15))

            tabel_data = [[
                "Kode Transaksi",
                "Tanggal & Waktu",
                "Pelanggan",
                "Kasir",
                "Total Harga",
                "Uang Bayar",
                "Kembalian"
            ]]

            for item in data:
                nilai = tabel_laporan.item(item)["values"]
                tabel_data.append([str(isi) for isi in nilai])

            tabel_pdf = Table(
                tabel_data,
                repeatRows=1
            )

            tabel_pdf.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#203F63")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BACKGROUND", (0, 1), (-1, -1), colors.whitesmoke)
            ]))

            elemen.append(tabel_pdf)

            dokumen.build(elemen)

            messagebox.showinfo(
                "Berhasil",
                f"Laporan berhasil diekspor ke PDF!\n\n{lokasi_file}"
            )

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Gagal mengekspor laporan PDF:\n{e}"
            )

    

    
    # Tombol ekspor PDF
    tk.Button(
        frame_filter,
        text="Ekspor PDF",
        font=("Arial", 10, "bold"),
        bg="#dc3545",
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        command=ekspor_laporan_pdf
    ).grid(row=0, column=6, padx=5, pady=5)


    # Tombol cari laporan
    tk.Button(
        frame_filter,
        text="Tampilkan Laporan",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        command=cari_laporan
    ).grid(row=0, column=4, padx=10, pady=5)

        # Tombol ekspor Excel
    tk.Button(
        frame_filter,
        text="Ekspor Excel",
        font=("Arial", 10, "bold"),
        bg="#198754",
        fg="white",
        relief="flat",
        padx=15,
        pady=7,
        command=ekspor_laporan_excel
    ).grid(row=0, column=5, padx=5, pady=5)


# ==========================================
# HALAMAN LOGIN
# ==========================================

pengguna_login = None

# Fungsi pemeriksaan hak akses
def pastikan_role(role_diizinkan):

    # Memeriksa apakah pengguna sudah login
    if pengguna_login is None:
        messagebox.showwarning(
            "Akses Ditolak",
            "Silakan login terlebih dahulu!"
        )
        return False

    # Memeriksa role pengguna
    if pengguna_login.get("role") not in role_diizinkan:
        messagebox.showwarning(
            "Akses Ditolak",
            "Anda tidak memiliki hak akses untuk membuka fitur ini!"
        )
        return False

    return True



def tampilkan_halaman_login():

    login_window = tk.Toplevel(root)

    login_window.title("Login Pengguna")
    login_window.geometry("420x480")
    login_window.resizable(False, False)
    login_window.configure(bg="#f4f6f9")

    login_window.protocol(
        "WM_DELETE_WINDOW",
        root.destroy
    )

    # Memusatkan jendela login
    login_window.update_idletasks()

    posisi_x = (
        login_window.winfo_screenwidth() - 420
    ) // 2

    posisi_y = (
        login_window.winfo_screenheight() - 480
    ) // 2

    login_window.geometry(
        f"420x480+{posisi_x}+{posisi_y}"
    )

    # Header login
    header_login = tk.Frame(
        login_window,
        bg="#1e3a5f",
        height=110
    )
    header_login.pack(fill="x")
    header_login.pack_propagate(False)

    tk.Label(
        header_login,
        text="SELAMAT DATANG",
        font=("Arial", 18, "bold"),
        bg="#1e3a5f",
        fg="white"
    ).pack(pady=(25, 5))

    tk.Label(
        header_login,
        text="Sistem Pengelolaan Penjualan Toko Alat Tulis",
        font=("Arial", 9),
        bg="#1e3a5f",
        fg="#dce6f1"
    ).pack()

    # Form login
    frame_login = tk.Frame(
        login_window,
        bg="white",
        padx=30,
        pady=25
    )
    frame_login.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=25
    )

    # Label username
    tk.Label(
        frame_login,
        text="Username",
        font=("Arial", 10, "bold"),
        bg="white"
    ).pack(anchor="w")

    # Input username
    input_username = tk.Entry(
        frame_login,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    input_username.pack(
        fill="x",
        pady=(7, 15),
        ipady=7
    )

    # Label password
    tk.Label(
        frame_login,
        text="Password",
        font=("Arial", 10, "bold"),
        bg="white"
    ).pack(anchor="w")

    # Input password
    input_password = tk.Entry(
        frame_login,
        font=("Arial", 11),
        show="*",
        relief="solid",
        bd=1
    )
    input_password.pack(
        fill="x",
        pady=(7, 20),
        ipady=7
    )

def tampilkan_halaman_login():

    login_window = tk.Toplevel(root)

    login_window.title("Login Pengguna")
    login_window.geometry("420x480")
    login_window.resizable(False, False)
    login_window.configure(bg="#f4f6f9")

    login_window.protocol(
        "WM_DELETE_WINDOW",
        root.destroy
    )

    # Memusatkan jendela login
    login_window.update_idletasks()

    posisi_x = (
        login_window.winfo_screenwidth() - 420
    ) // 2

    posisi_y = (
        login_window.winfo_screenheight() - 480
    ) // 2

    login_window.geometry(
        f"420x480+{posisi_x}+{posisi_y}"
    )

    # Header login
    header_login = tk.Frame(
        login_window,
        bg="#1e3a5f",
        height=110
    )
    header_login.pack(fill="x")
    header_login.pack_propagate(False)

    tk.Label(
        header_login,
        text="SELAMAT DATANG",
        font=("Arial", 18, "bold"),
        bg="#1e3a5f",
        fg="white"
    ).pack(pady=(25, 5))

    tk.Label(
        header_login,
        text="Sistem Pengelolaan Penjualan Toko Alat Tulis",
        font=("Arial", 9),
        bg="#1e3a5f",
        fg="#dce6f1"
    ).pack()

    # Form login
    frame_login = tk.Frame(
        login_window,
        bg="white",
        padx=30,
        pady=25
    )
    frame_login.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=25
    )

    # Label username
    tk.Label(
        frame_login,
        text="Username",
        font=("Arial", 10, "bold"),
        bg="white"
    ).pack(anchor="w")

    # Input username
    input_username = tk.Entry(
        frame_login,
        font=("Arial", 11),
        relief="solid",
        bd=1
    )
    input_username.pack(
        fill="x",
        pady=(7, 15),
        ipady=7
    )

    # Label password
    tk.Label(
        frame_login,
        text="Password",
        font=("Arial", 10, "bold"),
        bg="white"
    ).pack(anchor="w")

    # Input password
    input_password = tk.Entry(
        frame_login,
        font=("Arial", 11),
        show="*",
        relief="solid",
        bd=1
    )
    input_password.pack(
        fill="x",
        pady=(7, 20),
        ipady=7
    )

    # Fungsi proses login
    def proses_login():

        global pengguna_login

        username = input_username.get().strip()
        password = input_password.get()

        if not username or not password:
            messagebox.showwarning(
                "Peringatan",
                "Username dan password wajib diisi!",
                parent=login_window
            )
            return

        # Memeriksa username dan password
        pengguna = login_pengguna(
            username,
            password
        )

        if pengguna is None:
            messagebox.showerror(
                "Login Gagal",
                "Username atau password salah!",
                parent=login_window
            )
            input_password.delete(0, tk.END)
            input_username.focus()
            return

        # Menyimpan data pengguna
        pengguna_login = pengguna

        print("Nama pengguna:", pengguna["nama_pengguna"])
        print("Role pengguna:", pengguna["role"])

        # Mengatur hak akses
        atur_hak_akses(pengguna["role"])

        messagebox.showinfo(
            "Login Berhasil",
            f"Selamat datang, {pengguna['nama_pengguna']}!",
            parent=login_window
        )

        # Menutup jendela login
        login_window.destroy()

        # Menampilkan jendela utama
        root.deiconify()

        # Menampilkan halaman sesuai role
        if pengguna["role"] == "admin":
            tampilkan_dashboard()

        elif pengguna["role"] == "kasir":
            tampilkan_transaksi()

    # Tombol Login (hanya satu)
    tombol_login = tk.Button(
        frame_login,
        text="LOGIN",
        font=("Arial", 11, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#157347",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=proses_login
    )

    tombol_login.pack(
        fill="x",
        ipady=8
    )

    # Fokus awal ke username
    input_username.focus()

    
    # ==============================
# FUNGSI LOGOUT
# ==============================

def logout():

    global pengguna_login

    # Memastikan pengguna ingin logout
    konfirmasi = messagebox.askyesno(
        "Konfirmasi Logout",
        "Apakah Anda yakin ingin keluar dari akun?"
    )

    if not konfirmasi:
        return

    # Mengosongkan informasi pengguna
    pengguna_login = None

    # Menyembunyikan halaman utama
    root.withdraw()

    # Menampilkan kembali halaman login
    tampilkan_halaman_login()


    # Fungsi proses login
    def proses_login():

        global pengguna_login

        username = input_username.get().strip()
        password = input_password.get()

        if not username or not password:
            messagebox.showwarning(
                "Peringatan",
                "Username dan password wajib diisi!",
                parent=login_window
            )
            return

        # Memeriksa username dan password
        pengguna = login_pengguna(
            username,
            password
        )

        if pengguna is None:
            messagebox.showerror(
                "Login Gagal",
                "Username atau password salah!",
                parent=login_window
            )
            input_password.delete(0, tk.END)
            input_username.focus()
            return

        # Menyimpan data pengguna
        pengguna_login = pengguna

        print("Nama pengguna:", pengguna["nama_pengguna"])
        print("Role pengguna:", pengguna["role"])

        # Mengatur hak akses berdasarkan role
        atur_hak_akses(pengguna["role"])

        messagebox.showinfo(
            "Login Berhasil",
            f"Selamat datang, {pengguna['nama_pengguna']}!",
            parent=login_window
        )

        # Menutup jendela login
        login_window.destroy()

        # Menampilkan jendela utama
        root.deiconify()

        # Menampilkan halaman awal berdasarkan role
        if pengguna["role"] == "admin":
            tampilkan_dashboard()

        elif pengguna["role"] == "kasir":
            tampilkan_transaksi()

    # Tombol Login (hanya satu)
    tombol_login = tk.Button(
        frame_login,
        text="LOGIN",
        font=("Arial", 11, "bold"),
        bg="#198754",
        fg="white",
        activebackground="#157347",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        command=proses_login
    )

    tombol_login.pack(
        fill="x",
        ipady=8
    )

    # Fokus awal ke username
    input_username.focus()


# ==========================================
# MENJALANKAN HALAMAN LOGIN
# ==========================================


# Menampilkan halaman login
tampilkan_halaman_login()

# Menjalankan aplikasi
root.mainloop()
