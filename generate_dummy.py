
import random
from datetime import datetime, timedelta
from decimal import Decimal, ROUND_UP

from db import get_connection


# ==========================================================
# KONFIGURASI
# ==========================================================

random.seed(20261216)

BATCH = "20261216"

JUMLAH_SUPPLIER = 80
JUMLAH_PELANGGAN = 1000
JUMLAH_BARANG = 1500
JUMLAH_PENJUALAN = 800


# ==========================================================
# DATA KATEGORI DAN PRODUK
# 15 kategori x 10 jenis produk x 10 variasi = 1.500 barang
# ==========================================================

KATALOG = [
    {
        "kategori": "Buku dan Kertas",
        "deskripsi": "Buku tulis, buku gambar, dan berbagai jenis kertas.",
        "satuan": "pcs",
        "harga": (2000, 50000),
        "produk": [
            "Buku Tulis Sinar Dunia",
            "Buku Tulis Kiky",
            "Buku Gambar Kiky",
            "Buku Gambar A3",
            "Buku Catatan Campus",
            "Kertas HVS PaperOne",
            "Kertas HVS Sinar Dunia",
            "Buku Agenda",
            "Buku Folio",
            "Buku Ekspedisi"
        ],
        "variasi": [
            "isi 38 lembar", "isi 50 lembar", "isi 58 lembar",
            "isi 100 lembar", "ukuran A4", "ukuran A5",
            "ukuran A3", "ukuran F4", "cover soft cover",
            "cover hard cover"
        ]
    },
    {
        "kategori": "Pulpen dan Spidol",
        "deskripsi": "Pulpen, spidol, dan alat tulis tinta.",
        "satuan": "pcs",
        "harga": (1500, 30000),
        "produk": [
            "Pulpen Standard AE7",
            "Pulpen Pilot BP-1RT",
            "Pulpen Faster C6",
            "Pulpen Joyko GP-265",
            "Pulpen Kenko",
            "Spidol Snowman Permanent",
            "Spidol Snowman Boardmarker",
            "Spidol Artline",
            "Pulpen Gel Joyko",
            "Pulpen Zebra"
        ],
        "variasi": [
            "warna hitam", "warna biru", "warna merah",
            "ujung 0.5 mm", "ujung 0.7 mm",
            "ujung 1.0 mm", "isi 1 pcs", "isi 3 pcs",
            "isi 5 pcs", "paket ekonomis"
        ]
    },
    {
        "kategori": "Pensil dan Krayon",
        "deskripsi": "Pensil tulis, pensil warna, dan alat mewarnai.",
        "satuan": "pcs",
        "harga": (2000, 75000),
        "produk": [
            "Pensil Faber-Castell 2B",
            "Pensil Staedtler Noris",
            "Pensil Joyko",
            "Pensil Mekanik Kenko",
            "Pensil Warna Faber-Castell",
            "Pensil Warna Joyko",
            "Krayon Faber-Castell",
            "Krayon Titi",
            "Pastel Oil Pentel",
            "Pensil Arang"
        ],
        "variasi": [
            "isi 1 pcs", "isi 2 pcs", "isi 6 pcs",
            "isi 12 pcs", "isi 24 pcs", "isi 36 pcs",
            "ukuran kecil", "ukuran sedang",
            "ukuran besar", "paket sekolah"
        ]
    },
    {
        "kategori": "Penghapus dan Correction Tape",
        "deskripsi": "Penghapus, tipe-x, dan perlengkapan koreksi.",
        "satuan": "pcs",
        "harga": (1500, 25000),
        "produk": [
            "Penghapus Joyko",
            "Penghapus Faber-Castell",
            "Penghapus Staedtler",
            "Correction Tape Kenko",
            "Correction Tape Joyko",
            "Correction Pen Kenko",
            "Correction Fluid",
            "Refill Correction Tape",
            "Penghapus Pensil Warna",
            "Penghapus Mekanik"
        ],
        "variasi": [
            "ukuran mini", "ukuran kecil", "ukuran sedang",
            "ukuran besar", "warna putih", "warna biru",
            "isi 1 pcs", "isi 2 pcs", "isi 3 pcs",
            "paket ekonomis"
        ]
    },
    {
        "kategori": "Penggaris dan Geometri",
        "deskripsi": "Penggaris dan alat bantu pengukuran.",
        "satuan": "pcs",
        "harga": (2000, 40000),
        "produk": [
            "Penggaris Joyko",
            "Penggaris Butterfly",
            "Penggaris Besi",
            "Busur Derajat Joyko",
            "Jangka Kenko",
            "Set Geometri",
            "Penggaris Segitiga",
            "Penggaris Flexible",
            "Meteran Gulung",
            "Penggaris Lengkung"
        ],
        "variasi": [
            "panjang 15 cm", "panjang 20 cm",
            "panjang 30 cm", "panjang 50 cm",
            "panjang 60 cm", "bahan plastik",
            "bahan besi", "warna bening",
            "warna biru", "set lengkap"
        ]
    },
    {
        "kategori": "Lem dan Perekat",
        "deskripsi": "Lem kertas, lem stik, dan berbagai perekat.",
        "satuan": "pcs",
        "harga": (2000, 35000),
        "produk": [
            "Lem Kertas Povinal",
            "Lem Stick UHU",
            "Lem Stick Joyko",
            "Lem Fox Putih",
            "Lem Alteco",
            "Double Tape Daimaru",
            "Lakban Bening Daimaru",
            "Lakban Cokelat",
            "Lem Serbaguna",
            "Lem Cair Kenko"
        ],
        "variasi": [
            "ukuran 8 gram", "ukuran 15 gram",
            "ukuran 25 gram", "ukuran 40 gram",
            "ukuran 60 gram", "lebar 1 cm",
            "lebar 2 cm", "lebar 3 cm",
            "panjang 5 meter", "panjang 10 meter"
        ]
    },
    {
        "kategori": "Map dan Arsip",
        "deskripsi": "Map, folder, ordner, dan perlengkapan arsip.",
        "satuan": "pcs",
        "harga": (2000, 60000),
        "produk": [
            "Map Plastik Bening",
            "Map Kancing Bantex",
            "Map Snelhecter",
            "Ordner Bantex",
            "Folder A4",
            "Stopmap Kertas",
            "Map Batik",
            "Box File Joyko",
            "Clear Holder",
            "Expanding File"
        ],
        "variasi": [
            "warna merah", "warna biru", "warna hijau",
            "warna kuning", "warna hitam", "ukuran A4",
            "ukuran F4", "isi 10 lembar",
            "isi 20 lembar", "isi 40 lembar"
        ]
    },
    {
        "kategori": "Peralatan Potong",
        "deskripsi": "Gunting, cutter, dan perlengkapan pemotongan.",
        "satuan": "pcs",
        "harga": (3000, 50000),
        "produk": [
            "Gunting Joyko",
            "Gunting Kenko",
            "Cutter Joyko",
            "Cutter Kenko",
            "Cutter Besar",
            "Cutter Kecil",
            "Isi Pisau Cutter",
            "Gunting Kertas",
            "Gunting Stainless",
            "Paper Trimmer"
        ],
        "variasi": [
            "ukuran kecil", "ukuran sedang", "ukuran besar",
            "panjang 12 cm", "panjang 15 cm",
            "panjang 18 cm", "warna hitam",
            "warna biru", "warna merah", "paket lengkap"
        ]
    },
    {
        "kategori": "Perlengkapan Kantor",
        "deskripsi": "Stapler, klip, dan perlengkapan administrasi.",
        "satuan": "pcs",
        "harga": (2000, 100000),
        "produk": [
            "Stapler Kangaro",
            "Stapler Max",
            "Isi Staples Kangaro",
            "Paper Clip Joyko",
            "Binder Clip Joyko",
            "Pembolong Kertas Kenko",
            "Penjepit Kertas",
            "Dispenser Selotip",
            "Perforator Kenko",
            "Name Tag"
        ],
        "variasi": [
            "ukuran kecil", "ukuran sedang", "ukuran besar",
            "isi 10 pcs", "isi 20 pcs", "isi 50 pcs",
            "isi 100 pcs", "warna hitam",
            "warna silver", "paket kantor"
        ]
    },
    {
        "kategori": "Peralatan Gambar dan Lukis",
        "deskripsi": "Kuas, cat, kanvas, dan alat menggambar.",
        "satuan": "pcs",
        "harga": (3000, 150000),
        "produk": [
            "Kuas Lukis Maries",
            "Cat Air Pentel",
            "Cat Poster Sakura",
            "Cat Akrilik",
            "Palet Lukis",
            "Kanvas Lukis",
            "Pensil Sketsa",
            "Drawing Pen Sakura",
            "Buku Sketsa",
            "Crayon Oil Pastel"
        ],
        "variasi": [
            "ukuran 1", "ukuran 2", "ukuran 4",
            "ukuran 6", "ukuran 8", "ukuran 10",
            "isi 6 warna", "isi 12 warna",
            "isi 24 warna", "paket pemula"
        ]
    },
    {
        "kategori": "Perlengkapan Komputer",
        "deskripsi": "Aksesori komputer dan kebutuhan pencetakan.",
        "satuan": "pcs",
        "harga": (5000, 250000),
        "produk": [
            "Kertas Foto Epson",
            "Tinta Printer Epson",
            "Tinta Printer Canon",
            "Flashdisk Sandisk",
            "Mouse Logitech",
            "Keyboard Logitech",
            "Kabel USB",
            "Mousepad",
            "CD-R Verbatim",
            "Label Sticker"
        ],
        "variasi": [
            "kapasitas 8 GB", "kapasitas 16 GB",
            "kapasitas 32 GB", "warna hitam",
            "warna putih", "ukuran A4",
            "isi 10 lembar", "isi 20 lembar",
            "paket standar", "paket ekonomis"
        ]
    },
    {
        "kategori": "Amplop dan Kemasan",
        "deskripsi": "Amplop surat, amplop cokelat, dan kemasan.",
        "satuan": "pcs",
        "harga": (1000, 40000),
        "produk": [
            "Amplop Putih Jaya",
            "Amplop Cokelat",
            "Amplop Airmail",
            "Amplop Panjang",
            "Amplop Undangan",
            "Bubble Wrap",
            "Kertas Kado",
            "Plastik Dokumen",
            "Kantong Kertas",
            "Label Pengiriman"
        ],
        "variasi": [
            "ukuran kecil", "ukuran sedang", "ukuran besar",
            "ukuran A4", "ukuran F4", "isi 5 pcs",
            "isi 10 pcs", "isi 25 pcs",
            "isi 50 pcs", "isi 100 pcs"
        ]
    },
    {
        "kategori": "Perlengkapan Sekolah",
        "deskripsi": "Perlengkapan belajar untuk siswa dan mahasiswa.",
        "satuan": "pcs",
        "harga": (3000, 100000),
        "produk": [
            "Tempat Pensil Joyko",
            "Tempat Pensil Karakter",
            "Kotak Pensil",
            "Buku PR",
            "Buku Gambar Anak",
            "Label Nama",
            "Sampul Buku",
            "Tas Dokumen",
            "Papan Alas Tulis",
            "Kartu Ujian"
        ],
        "variasi": [
            "warna merah", "warna biru", "warna hijau",
            "warna hitam", "motif karakter",
            "ukuran kecil", "ukuran sedang",
            "ukuran besar", "isi 5 pcs", "isi 10 pcs"
        ]
    },
    {
        "kategori": "Perlengkapan Presentasi",
        "deskripsi": "Perlengkapan presentasi dan papan tulis.",
        "satuan": "pcs",
        "harga": (5000, 200000),
        "produk": [
            "Spidol Whiteboard Snowman",
            "Penghapus Papan Tulis",
            "Papan Tulis Mini",
            "Pointer Presentasi",
            "Kertas Flipchart",
            "Sticky Notes Post-it",
            "Sticky Notes Joyko",
            "Magnet Papan",
            "Refill Spidol Boardmarker",
            "Papan Alas Presentasi"
        ],
        "variasi": [
            "warna hitam", "warna biru", "warna merah",
            "ukuran kecil", "ukuran sedang",
            "ukuran besar", "isi 3 pcs",
            "isi 5 pcs", "isi 10 pcs", "paket presentasi"
        ]
    },
    {
        "kategori": "Perlengkapan Kerajinan",
        "deskripsi": "Bahan kerajinan, dekorasi, dan prakarya.",
        "satuan": "pcs",
        "harga": (2000, 80000),
        "produk": [
            "Kertas Origami",
            "Kertas Karton",
            "Kertas Asturo",
            "Manik-Manik Kerajinan",
            "Stik Es Krim",
            "Benang Wol",
            "Glitter Kerajinan",
            "Foam Sheet",
            "Kain Flanel",
            "Pita Dekorasi"
        ],
        "variasi": [
            "warna merah", "warna biru", "warna kuning",
            "warna hijau", "warna putih", "warna hitam",
            "isi 10 lembar", "isi 20 lembar",
            "isi 50 pcs", "paket kerajinan"
        ]
    }
]


# ==========================================================
# DATA NAMA DAN ALAMAT
# ==========================================================

NAMA_DEPAN = [
    "Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar",
    "Fitri", "Gilang", "Indah", "Joko", "Lestari",
    "Maya", "Nanda", "Putri", "Rina", "Rizky",
    "Siti", "Tono", "Wahyu", "Yusuf", "Agus",
    "Anisa", "Bayu", "Dian", "Hendra", "Linda",
    "Rafi", "Rani", "Salsa", "Taufik", "Vina",
    "Dimas", "Farhan", "Nadia", "Rendra", "Aulia",
    "Bagas", "Intan", "Kevin", "Nisa"
]

NAMA_BELAKANG = [
    "Saputra", "Wijaya", "Pratama", "Permata", "Santoso",
    "Hidayat", "Maulana", "Kusuma", "Nugraha", "Setiawan",
    "Ramadhan", "Putra", "Lestari", "Rahmawati", "Firmansyah"
]

KOTA = [
    "Bekasi", "Jakarta", "Depok", "Bogor", "Tangerang",
    "Bandung", "Semarang", "Surabaya", "Yogyakarta",
    "Cikarang", "Karawang", "Cibitung", "Tambun"
]

JALAN = [
    "Melati", "Mawar", "Anggrek", "Kenanga", "Diponegoro",
    "Sudirman", "Ahmad Yani", "Pahlawan", "Merdeka",
    "Raya Industri", "Pendidikan", "Perdagangan"
]

NAMA_PERUSAHAAN = [
    "Sumber ATK", "Mitra Stationery", "Pustaka Mandiri",
    "Karya Niaga", "Berkah Perlengkapan", "Sentosa Abadi",
    "Cipta Sarana", "Sinar Kertas", "Aneka Stationery",
    "Jaya Perkasa"
]

BENTUK_PERUSAHAAN = ["PT", "CV", "UD", "Toko"]


# ==========================================================
# FUNGSI BANTU
# ==========================================================

def rupiah_rapi(nilai):
    return Decimal(nilai).quantize(
        Decimal("1"),
        rounding=ROUND_UP
    )


def buat_alamat(index):
    jalan = random.choice(JALAN)
    kota = random.choice(KOTA)
    nomor = random.randint(1, 250)

    return f"Jl. {jalan} No. {nomor}, {kota}"


def buat_nomor_telepon():
    awalan = random.choice(["0812", "0813", "0821", "0822", "0852", "0857"])
    nomor = "".join(str(random.randint(0, 9)) for _ in range(8))
    return awalan + nomor


def buat_nama_pelanggan(index):
    depan = NAMA_DEPAN[index % len(NAMA_DEPAN)]
    belakang = NAMA_BELAKANG[
        (index // len(NAMA_DEPAN)) % len(NAMA_BELAKANG)
    ]

    return f"{depan} {belakang}"


def buat_nama_supplier(index):
    bentuk = BENTUK_PERUSAHAAN[index % len(BENTUK_PERUSAHAAN)]
    nama = NAMA_PERUSAHAAN[index % len(NAMA_PERUSAHAAN)]
    nomor = index // len(NAMA_PERUSAHAAN) + 1

    return f"{bentuk} {nama} {nomor:02d}"


# ==========================================================
# PEMBUATAN KATEGORI
# ==========================================================

def tambah_kategori(cursor):
    hasil = {}

    for item in KATALOG:
        cursor.execute("""
            INSERT INTO kategori
                (nama_kategori, deskripsi)
            VALUES (%s, %s)
        """, (
            item["kategori"],
            item["deskripsi"]
        ))

        hasil[item["kategori"]] = cursor.lastrowid

    print("15 kategori berhasil ditambahkan.")
    return hasil


# ==========================================================
# PEMBUATAN SUPPLIER
# ==========================================================

def tambah_supplier(cursor):
    daftar_id = []

    for i in range(1, JUMLAH_SUPPLIER + 1):
        nama = buat_nama_supplier(i)
        email = f"seed{BATCH}vendor{i:03d}@atk.test"
        alamat = buat_alamat(i)
        telepon = buat_nomor_telepon()

        cursor.execute("""
            INSERT INTO supplier
                (nama_supplier, alamat, no_telepon, email)
            VALUES (%s, %s, %s, %s)
        """, (
            nama,
            alamat,
            telepon,
            email
        ))

        daftar_id.append(cursor.lastrowid)

    print("80 supplier berhasil ditambahkan.")
    return daftar_id


# ==========================================================
# PEMBUATAN PELANGGAN
# ==========================================================

def tambah_pelanggan(cursor):
    cursor.execute("SELECT id_pelanggan FROM pelanggan")
    daftar_id = [baris[0] for baris in cursor.fetchall()]

    for i in range(1, JUMLAH_PELANGGAN + 1):
        nama = buat_nama_pelanggan(i)
        email = f"seed{BATCH}customer{i:04d}@atk.test"
        telepon = buat_nomor_telepon()
        alamat = buat_alamat(i)

        cursor.execute("""
            INSERT INTO pelanggan
                (nama_pelanggan, no_telepon, alamat, email)
            VALUES (%s, %s, %s, %s)
        """, (
            nama,
            telepon,
            alamat,
            email
        ))

        daftar_id.append(cursor.lastrowid)

    print("1.000 pelanggan berhasil ditambahkan.")
    return daftar_id


# ==========================================================
# PEMBUATAN BARANG
# ==========================================================

def tambah_barang(cursor, map_kategori, daftar_supplier):
    daftar_barang = []

    nomor = 1

    for item in KATALOG:
        id_kategori = map_kategori[item["kategori"]]

        for produk in item["produk"]:
            for variasi in item["variasi"]:

                harga_beli = Decimal(
                    random.randint(
                        item["harga"][0],
                        item["harga"][1]
                    )
                )

                harga_jual = rupiah_rapi(
                    harga_beli * Decimal(
                        str(random.uniform(1.15, 1.45))
                    )
                )

                stok = random.randint(80, 250)
                stok_minimum = random.randint(5, 20)

                kode = f"GEN-{BATCH}-{nomor:04d}"
                nama = f"{produk} - {variasi}"
                id_supplier = random.choice(daftar_supplier)

                cursor.execute("""
                    INSERT INTO barang (
                        kode_barang,
                        nama_barang,
                        id_kategori,
                        id_supplier,
                        harga_beli,
                        harga_jual,
                        stok,
                        stok_minimum,
                        satuan
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    kode,
                    nama,
                    id_kategori,
                    id_supplier,
                    harga_beli,
                    harga_jual,
                    stok,
                    stok_minimum,
                    item["satuan"]
                ))

                daftar_barang.append({
                    "id_barang": cursor.lastrowid,
                    "harga_jual": harga_jual,
                    "stok": stok
                })

                nomor += 1

    if len(daftar_barang) != JUMLAH_BARANG:
        raise Exception(
            f"Jumlah barang tidak sesuai: {len(daftar_barang)}"
        )

    print("1.500 barang berhasil ditambahkan.")
    return daftar_barang


# ==========================================================
# PEMBUATAN TRANSAKSI
# ==========================================================

def tambah_penjualan(cursor, daftar_pelanggan, daftar_barang):
    cursor.execute("SELECT id_pengguna FROM pengguna")
    daftar_pengguna = [baris[0] for baris in cursor.fetchall()]

    if len(daftar_pengguna) != 2:
        raise Exception("Akun pengguna tidak sesuai.")

    tanggal_sekarang = datetime.now()

    jumlah_detail = 0

    for nomor in range(1, JUMLAH_PENJUALAN + 1):

        id_pelanggan = random.choice(daftar_pelanggan)
        id_pengguna = random.choice(daftar_pengguna)

        tanggal = tanggal_sekarang - timedelta(
            days=random.randint(0, 90),
            hours=random.randint(0, 12),
            minutes=random.randint(0, 59)
        )

        jumlah_barang = random.randint(2, 3)

        pilihan_barang = random.sample(
            daftar_barang,
            jumlah_barang
        )

        detail = []
        total = Decimal("0")

        for barang in pilihan_barang:
            jumlah = random.randint(1, 5)

            # Pastikan stok mencukupi
            if barang["stok"] < jumlah:
                continue

            harga = barang["harga_jual"]
            subtotal = harga * jumlah

            detail.append({
                "id_barang": barang["id_barang"],
                "jumlah": jumlah,
                "harga_jual": harga,
                "subtotal": subtotal
            })

            total += subtotal

        if len(detail) < 2:
            raise Exception("Barang tidak cukup untuk transaksi.")

        # Pembayaran dibulatkan ke atas ke kelipatan Rp10.000
        uang_bayar = (
            (total / Decimal("10000")).to_integral_value(
                rounding=ROUND_UP
            ) * Decimal("10000")
        )

        kembalian = uang_bayar - total

        kode_transaksi = (
            f"GEN-{BATCH}-{nomor:04d}"
        )

        cursor.execute("""
            INSERT INTO penjualan (
                kode_transaksi,
                id_pelanggan,
                id_pengguna,
                tanggal_penjualan,
                total_harga,
                uang_bayar,
                kembalian
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            kode_transaksi,
            id_pelanggan,
            id_pengguna,
            tanggal,
            total,
            uang_bayar,
            kembalian
        ))

        id_penjualan = cursor.lastrowid

        for item in detail:
            cursor.execute("""
                INSERT INTO detail_penjualan (
                    id_penjualan,
                    id_barang,
                    jumlah,
                    harga_jual,
                    subtotal
                )
                VALUES (%s, %s, %s, %s, %s)
            """, (
                id_penjualan,
                item["id_barang"],
                item["jumlah"],
                item["harga_jual"],
                item["subtotal"]
            ))

            # Kurangi stok di memori
            for barang in daftar_barang:
                if barang["id_barang"] == item["id_barang"]:
                    barang["stok"] -= item["jumlah"]
                    break

            jumlah_detail += 1

        if nomor % 100 == 0:
            print(f"{nomor} transaksi berhasil dibuat.")

    # Simpan stok akhir barang setelah transaksi
    for barang in daftar_barang:
        cursor.execute("""
            UPDATE barang
            SET stok = %s
            WHERE id_barang = %s
        """, (
            barang["stok"],
            barang["id_barang"]
        ))

    print(f"800 transaksi berhasil dibuat.")
    print(f"{jumlah_detail} detail transaksi berhasil dibuat.")


# ==========================================================
# FUNGSI UTAMA
# ==========================================================

def main():
    connection = get_connection()

    if connection is None:
        print("Koneksi database gagal!")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        # Cegah data terbuat dua kali jika script dijalankan ulang
        cursor.execute("""
            SELECT COUNT(*)
            FROM barang
            WHERE kode_barang LIKE %s
        """, (f"GEN-{BATCH}-%",))

        barang_lama = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM penjualan
            WHERE kode_transaksi LIKE %s
        """, (f"GEN-{BATCH}-%",))

        penjualan_lama = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM supplier
            WHERE email LIKE %s
        """, (f"seed{BATCH}vendor%@atk.test",))

        supplier_lama = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM pelanggan
            WHERE email LIKE %s
        """, (f"seed{BATCH}customer%@atk.test",))

        pelanggan_lama = cursor.fetchone()[0]

        if any([
            barang_lama,
            penjualan_lama,
            supplier_lama,
            pelanggan_lama
        ]):
            raise Exception(
                "Data generator ini sudah pernah dijalankan. "
                "Proses dibatalkan untuk mencegah duplikasi."
            )

        # Periksa nama kategori agar tidak duplikat
        nama_kategori = [item["kategori"] for item in KATALOG]

        cursor.execute("""
            SELECT nama_kategori
            FROM kategori
            WHERE nama_kategori IN (%s)
        """ % ",".join(["%s"] * len(nama_kategori)),
        tuple(nama_kategori))

        kategori_sudah_ada = cursor.fetchall()

        if kategori_sudah_ada:
            raise Exception(
                "Ada nama kategori yang sudah tersedia. "
                "Periksa kategori terlebih dahulu."
            )

        # Pastikan kedua akun pengguna tetap tersedia
        cursor.execute("SELECT COUNT(*) FROM pengguna")

        if cursor.fetchone()[0] != 2:
            raise Exception("Jumlah akun pengguna bukan 2.")

        print("=" * 55)
        print("MEMULAI PEMBUATAN DATA TOKO ATK")
        print("=" * 55)


        map_kategori = tambah_kategori(cursor)

        daftar_supplier = tambah_supplier(cursor)

        daftar_pelanggan = tambah_pelanggan(cursor)

        daftar_barang = tambah_barang(
            cursor,
            map_kategori,
            daftar_supplier
        )

        tambah_penjualan(
            cursor,
            daftar_pelanggan,
            daftar_barang
        )

        connection.commit()

        print("\n" + "=" * 55)
        print("GENERATE DATA BERHASIL!")
        print("=" * 55)
        print("Kategori baru   : 15")
        print("Supplier baru   : 80")
        print("Pelanggan baru  : 1.000")
        print("Barang baru     : 1.500")
        print("Penjualan baru  : 800")
        print("Pengguna        : tetap 2")
        print("=" * 55)

    except Exception as e:
        connection.rollback()

        print("\nGENERATE DATA GAGAL!")
        print("Semua perubahan dibatalkan.")
        print("Penyebab:", e)

    finally:
        if cursor:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    main()
