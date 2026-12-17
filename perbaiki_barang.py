
from db import get_connection


# Awalan kode untuk setiap kategori
PREFIX_KATEGORI = {
    "Buku dan Kertas": "BKK",
    "Pulpen dan Spidol": "PUL",
    "Pensil dan Krayon": "PSK",
    "Penghapus dan Correction Tape": "PGH",
    "Penggaris dan Geometri": "PGR",
    "Lem dan Perekat": "LEM",
    "Map dan Arsip": "MAP",
    "Peralatan Potong": "POT",
    "Perlengkapan Kantor": "KTR",
    "Peralatan Gambar dan Lukis": "LKS",
    "Perlengkapan Komputer": "KOM",
    "Amplop dan Kemasan": "AMP",
    "Perlengkapan Sekolah": "SKL",
    "Perlengkapan Presentasi": "PRS",
    "Perlengkapan Kerajinan": "KRJ"
}


# Perkiraan rentang harga jual eceran untuk data simulasi.
# Harga dibuat bervariasi dalam kelipatan Rp500.
RENTANG_HARGA = {
    "Buku dan Kertas": (2500, 25000),
    "Pulpen dan Spidol": (2000, 15000),
    "Pensil dan Krayon": (2000, 40000),
    "Penghapus dan Correction Tape": (1500, 15000),
    "Penggaris dan Geometri": (2000, 25000),
    "Lem dan Perekat": (2500, 20000),
    "Map dan Arsip": (1500, 25000),
    "Peralatan Potong": (3000, 30000),
    "Perlengkapan Kantor": (2000, 50000),
    "Peralatan Gambar dan Lukis": (3000, 60000),
    "Perlengkapan Komputer": (5000, 150000),
    "Amplop dan Kemasan": (1000, 15000),
    "Perlengkapan Sekolah": (2000, 40000),
    "Perlengkapan Presentasi": (2000, 75000),
    "Perlengkapan Kerajinan": (1000, 30000)
}


def bulatkan_500(nilai):
    return ((nilai + 250) // 500) * 500


def main():
    connection = get_connection()

    if connection is None:
        print("Koneksi database gagal!")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        # Ambil hanya barang yang dibuat oleh generator
        cursor.execute("""
            SELECT
                b.id_barang,
                b.id_kategori,
                k.nama_kategori
            FROM barang b
            JOIN kategori k
                ON b.id_kategori = k.id_kategori
            WHERE b.kode_barang LIKE 'GEN-20261216-%'
            ORDER BY b.id_kategori, b.id_barang
        """)

        daftar_barang = cursor.fetchall()

        if not daftar_barang:
            print("Tidak ditemukan barang dengan kode generator lama.")
            print("Tidak ada data yang diubah.")
            return

        nomor_kategori = {}
        jumlah_berhasil = 0

        for id_barang, id_kategori, nama_kategori in daftar_barang:

            if nama_kategori not in PREFIX_KATEGORI:
                raise Exception(
                    f"Kategori tidak dikenali: {nama_kategori}"
                )

            if nama_kategori not in RENTANG_HARGA:
                raise Exception(
                    f"Rentang harga belum tersedia: {nama_kategori}"
                )

            # Nomor barang dimulai dari 0001 untuk setiap kategori
            nomor_kategori[nama_kategori] = (
                nomor_kategori.get(nama_kategori, 0) + 1
            )

            nomor = nomor_kategori[nama_kategori]
            prefix = PREFIX_KATEGORI[nama_kategori]

            kode_baru = f"{prefix}{nomor:04d}"

            # Tentukan harga jual berdasarkan kategori
            harga_min, harga_max = RENTANG_HARGA[nama_kategori]

            harga_awal = harga_min + (
                (id_barang * 137) % (harga_max - harga_min + 1)
            )

            harga_jual = bulatkan_500(harga_awal)
            harga_jual = max(
                harga_min,
                min(harga_jual, harga_max)
            )

            # Harga beli sekitar 80% dari harga jual
            harga_beli = bulatkan_500(
                (harga_jual * 4) // 5
            )

            cursor.execute("""
                UPDATE barang
                SET
                    kode_barang = %s,
                    harga_beli = %s,
                    harga_jual = %s
                WHERE id_barang = %s
            """, (
                kode_baru,
                harga_beli,
                harga_jual,
                id_barang
            ))

            jumlah_berhasil += 1

        connection.commit()

        print("\n" + "=" * 50)
        print("PERBAIKAN DATA BARANG BERHASIL!")
        print("=" * 50)
        print("Jumlah barang diperbaiki:", jumlah_berhasil)
        print("\nKode barang sekarang menggunakan prefix kategori.")

        for kategori, jumlah in nomor_kategori.items():
            prefix = PREFIX_KATEGORI[kategori]
            print(f"{kategori}: {prefix}0001 sampai {prefix}{jumlah:04d}")

        print("=" * 50)

    except Exception as e:
        connection.rollback()

        print("\nPERBAIKAN GAGAL!")
        print("Semua perubahan dibatalkan.")
        print("Penyebab:", e)

    finally:
        if cursor:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    main()
