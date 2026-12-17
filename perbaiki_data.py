
import random
from datetime import datetime, timedelta
from decimal import Decimal

from db import get_connection


# ==========================================
# KONFIGURASI DATA DUMMY
# ==========================================

JUMLAH_KATEGORI = 15
JUMLAH_SUPPLIER = 80
JUMLAH_PELANGGAN = 1000
JUMLAH_BARANG = 1500
JUMLAH_PENJUALAN = 800
JUMLAH_DETAIL = 1605

random.seed()

batch = datetime.now().strftime("%Y%m%d%H%M%S")


# ==========================================
# DATA CONTOH
# ==========================================

daftar_kategori = [
    "Alat Tulis", "Buku dan Kertas", "Perlengkapan Kantor",
    "Peralatan Gambar", "Perlengkapan Sekolah",
    "Peralatan Arsip", "Perlengkapan Komputer",
    "Peralatan Lukis", "Perlengkapan Ujian",
    "Alat Kebersihan", "Perlengkapan Presentasi",
    "Peralatan Kerajinan", "Map dan Folder",
    "Alat Pengukur", "Perlengkapan Cetak"
]

daftar_produk = [
    "Pulpen", "Pensil", "Penghapus", "Penggaris",
    "Buku Tulis", "Buku Gambar", "Spidol", "Stabilo",
    "Kertas HVS", "Map Plastik", "Stopmap",
    "Correction Tape", "Lem Kertas", "Gunting",
    "Cutter", "Lakban", "Stapler", "Isi Staples",
    "Amplop", "Kertas Warna", "Pensil Warna",
    "Krayon", "Kuas Lukis", "Tinta Printer",
    "Binder", "Ordner", "Sticky Notes"
]

daftar_satuan = [
    "Pcs", "Buah", "Pack", "Rim", "Box", "Lusin"
]

nama_depan = [
    "Andi", "Budi", "Citra", "Dewi", "Eko",
    "Fitri", "Gilang", "Hendra", "Indah", "Joko",
    "Kurnia", "Lestari", "Maya", "Nanda", "Putri",
    "Rizky", "Sari", "Tono", "Wulan", "Yusuf"
]

nama_belakang = [
    "Pratama", "Saputra", "Wijaya", "Putri",
    "Permata", "Nugraha", "Ramadhan", "Santoso",
    "Hidayat", "Kusuma", "Setiawan", "Maulana"
]

daftar_kota = [
    "Bekasi", "Jakarta", "Bandung", "Bogor",
    "Depok", "Tangerang", "Semarang", "Surabaya",
    "Yogyakarta", "Malang"
]


def buat_nama():
    return (
        random.choice(nama_depan)
        + " "
        + random.choice(nama_belakang)
    )


def buat_telepon():
    return "08" + "".join(
        random.choices("0123456789", k=10)
    )


# ==========================================
# PROSES GENERATE DATA
# ==========================================

def generate_dummy():

    koneksi = get_connection()

    if koneksi is None:
        print("Koneksi database gagal!")
        return

    cursor = koneksi.cursor()

    try:

        koneksi.start_transaction()

        print("\nMulai membuat data dummy...\n")

        # ----------------------------------
        # 1. DATA KATEGORI
        # ----------------------------------

        id_kategori_list = []

        for i in range(JUMLAH_KATEGORI):

            nama = (
                f"Dummy {batch} "
                f"{daftar_kategori[i]}"
            )

            cursor.execute(
                """
                INSERT INTO kategori
                (nama_kategori, deskripsi)
                VALUES (%s, %s)
                """,
                (
                    nama,
                    "Kategori data dummy untuk pengujian aplikasi."
                )
            )

            id_kategori_list.append(cursor.lastrowid)

        print("15 kategori berhasil dibuat.")

        # ----------------------------------
        # 2. DATA SUPPLIER
        # ----------------------------------

        id_supplier_list = []

        for i in range(JUMLAH_SUPPLIER):

            nama = f"Dummy {batch} Supplier {i + 1:03d}"

            cursor.execute(
                """
                INSERT INTO supplier
                (nama_supplier, alamat, no_telepon, email)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    nama,
                    f"Jl. Supplier No. {i + 1}, {random.choice(daftar_kota)}",
                    buat_telepon(),
                    f"supplier{i + 1}.{batch}@dummy.test"
                )
            )

            id_supplier_list.append(cursor.lastrowid)

        print("80 supplier berhasil dibuat.")

        # ----------------------------------
        # 3. DATA PELANGGAN
        # ----------------------------------

        id_pelanggan_list = []

        for i in range(JUMLAH_PELANGGAN):

            nama = buat_nama()

            cursor.execute(
                """
                INSERT INTO pelanggan
                (nama_pelanggan, no_telepon, alamat, email)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    nama,
                    buat_telepon(),
                    f"Jl. Pelanggan No. {i + 1}, {random.choice(daftar_kota)}",
                    f"pelanggan{i + 1}.{batch}@dummy.test"
                )
            )

            id_pelanggan_list.append(cursor.lastrowid)

        print("1.000 pelanggan berhasil dibuat.")

        # ----------------------------------
        # 4. DATA BARANG
        # ----------------------------------

        id_barang_list = []

        for i in range(JUMLAH_BARANG):

            nama_produk = random.choice(daftar_produk)

            kode = f"DMB-{batch}-{i + 1:04d}"

            harga_beli = random.randrange(1000, 50000, 500)
            harga_jual = harga_beli + random.randrange(1000, 20000, 500)

            stok = random.randint(60, 150)

            cursor.execute(
                """
                INSERT INTO barang
                (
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
                """,
                (
                    kode,
                    f"{nama_produk} Dummy {i + 1:04d}",
                    random.choice(id_kategori_list),
                    random.choice(id_supplier_list),
                    harga_beli,
                    harga_jual,
                    stok,
                    random.randint(3, 10),
                    random.choice(daftar_satuan)
                )
            )

            id_barang_list.append({
                "id_barang": cursor.lastrowid,
                "harga_jual": Decimal(str(harga_jual)),
                "stok": stok
            })

        print("1.500 barang berhasil dibuat.")

        # ----------------------------------
        # 5. AMBIL PENGGUNA YANG SUDAH ADA
        # ----------------------------------

        cursor.execute(
            """
            SELECT id_pengguna
            FROM pengguna
            WHERE role IN ('admin', 'kasir')
            """
        )

        id_pengguna_list = [
            row[0] for row in cursor.fetchall()
        ]

        if not id_pengguna_list:
            raise Exception(
                "Tidak ditemukan akun admin atau kasir."
            )

        # ----------------------------------
        # 6. DATA PENJUALAN DAN DETAIL
        # ----------------------------------

        total_detail = 0

        for i in range(JUMLAH_PENJUALAN):

            # Lima transaksi pertama memiliki 3 detail.
            # Sisanya memiliki 2 detail.
            jumlah_detail = 3 if i < 5 else 2

            barang_dipilih = random.sample(
                id_barang_list,
                jumlah_detail
            )

            detail_data = []
            total_harga = Decimal("0")

            for barang in barang_dipilih:

                jumlah = random.randint(1, 4)

                harga = barang["harga_jual"]

                subtotal = harga * jumlah

                detail_data.append({
                    "id_barang": barang["id_barang"],
                    "jumlah": jumlah,
                    "harga_jual": harga,
                    "subtotal": subtotal
                })

                total_harga += subtotal

            uang_bayar = (
                (int(total_harga) // 10000) + 1
            ) * 10000

            kembalian = Decimal(uang_bayar) - total_harga

            tanggal = datetime.now() - timedelta(
                days=random.randint(0, 365),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )

            kode_transaksi = (
                f"DMT-{batch}-{i + 1:04d}"
            )

            cursor.execute(
                """
                INSERT INTO penjualan
                (
                    kode_transaksi,
                    id_pelanggan,
                    id_pengguna,
                    tanggal_penjualan,
                    total_harga,
                    uang_bayar,
                    kembalian
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    kode_transaksi,
                    random.choice(id_pelanggan_list),
                    random.choice(id_pengguna_list),
                    tanggal,
                    total_harga,
                    uang_bayar,
                    kembalian
                )
            )

            id_penjualan = cursor.lastrowid

            for detail in detail_data:

                cursor.execute(
                    """
                    INSERT INTO detail_penjualan
                    (
                        id_penjualan,
                        id_barang,
                        jumlah,
                        harga_jual,
                        subtotal
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        id_penjualan,
                        detail["id_barang"],
                        detail["jumlah"],
                        detail["harga_jual"],
                        detail["subtotal"]
                    )
                )

                # Mengurangi stok barang dummy.
                cursor.execute(
                    """
                    UPDATE barang
                    SET stok = stok - %s
                    WHERE id_barang = %s
                    AND stok >= %s
                    """,
                    (
                        detail["jumlah"],
                        detail["id_barang"],
                        detail["jumlah"]
                    )
                )

                if cursor.rowcount != 1:
                    raise Exception(
                        "Stok barang tidak mencukupi."
                    )

                total_detail += 1

        # ----------------------------------
        # 7. SIMPAN SELURUH DATA
        # ----------------------------------

        koneksi.commit()

        print("\n================================")
        print("GENERATE DATA DUMMY BERHASIL!")
        print("================================")
        print("Kategori        :", JUMLAH_KATEGORI)
        print("Supplier        :", JUMLAH_SUPPLIER)
        print("Pelanggan       :", JUMLAH_PELANGGAN)
        print("Barang          :", JUMLAH_BARANG)
        print("Penjualan       :", JUMLAH_PENJUALAN)
        print("Detail Penjualan:", total_detail)
        print("--------------------------------")
        print("TOTAL DATA      :", (
            JUMLAH_KATEGORI
            + JUMLAH_SUPPLIER
            + JUMLAH_PELANGGAN
            + JUMLAH_BARANG
            + JUMLAH_PENJUALAN
            + total_detail
        ))
        print("================================")

    except Exception as e:

        koneksi.rollback()

        print("\nGAGAL MEMBUAT DATA DUMMY!")
        print("Penyebab:", e)
        print("Seluruh perubahan dibatalkan.")

    finally:

        cursor.close()
        koneksi.close()


if __name__ == "__main__":
    generate_dummy()
