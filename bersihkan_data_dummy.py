
from db import get_connection


BATCH_ID = "20261216123607"


def bersihkan_data_dummy():
    connection = get_connection()

    if connection is None:
        print("Koneksi database gagal!")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        print("=" * 55)
        print("PEMBERSIHAN DATA DUMMY TOKO ATK")
        print("=" * 55)

        # Memastikan data dummy yang ditemukan sesuai target
        cursor.execute("""
            SELECT COUNT(*)
            FROM barang
            WHERE kode_barang LIKE %s
        """, (f"DMB-{BATCH_ID}-%",))
        jumlah_barang = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM penjualan
            WHERE kode_transaksi LIKE %s
        """, (f"DMT-{BATCH_ID}-%",))
        jumlah_penjualan = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM kategori
            WHERE nama_kategori LIKE %s
        """, (f"Dummy {BATCH_ID}%",))
        jumlah_kategori = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM supplier
            WHERE email LIKE 'supplier%@contoh.test'
        """)
        jumlah_supplier = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM pelanggan
            WHERE email LIKE 'pelanggan%@contoh.test'
        """)
        jumlah_pelanggan = cursor.fetchone()[0]

        print("Data dummy yang ditemukan:")
        print("Barang       :", jumlah_barang)
        print("Penjualan    :", jumlah_penjualan)
        print("Kategori     :", jumlah_kategori)
        print("Supplier     :", jumlah_supplier)
        print("Pelanggan    :", jumlah_pelanggan)

        # Pemeriksaan jumlah agar tidak menghapus data yang tidak sesuai
        if (
            jumlah_barang != 1500
            or jumlah_penjualan != 800
            or jumlah_kategori != 15
            or jumlah_supplier != 80
            or jumlah_pelanggan != 1000
        ):
            raise Exception(
                "Jumlah data tidak sesuai target. "
                "Pembersihan dibatalkan."
            )

        # Konfirmasi sebelum penghapusan
        print("\nData sudah diperiksa.")
        konfirmasi = input(
            "Ketik HAPUS untuk melanjutkan pembersihan: "
        )

        if konfirmasi != "HAPUS":
            connection.rollback()
            print("Pembersihan dibatalkan.")
            return

        # 1. Menghapus detail transaksi dummy
        cursor.execute("""
            DELETE d
            FROM detail_penjualan d
            JOIN penjualan p
                ON d.id_penjualan = p.id_penjualan
            WHERE p.kode_transaksi LIKE %s
        """, (f"DMT-{BATCH_ID}-%",))

        detail_terhapus = cursor.rowcount

        # 2. Menghapus transaksi dummy
        cursor.execute("""
            DELETE FROM penjualan
            WHERE kode_transaksi LIKE %s
        """, (f"DMT-{BATCH_ID}-%",))

        penjualan_terhapus = cursor.rowcount

        # 3. Menghapus barang dummy
        cursor.execute("""
            DELETE FROM barang
            WHERE kode_barang LIKE %s
        """, (f"DMB-{BATCH_ID}-%",))

        barang_terhapus = cursor.rowcount

        # 4. Menghapus kategori dummy
        cursor.execute("""
            DELETE FROM kategori
            WHERE nama_kategori LIKE %s
        """, (f"Dummy {BATCH_ID}%",))

        kategori_terhapus = cursor.rowcount

        # 5. Menghapus supplier dummy
        cursor.execute("""
            DELETE FROM supplier
            WHERE email LIKE 'supplier%@contoh.test'
        """)

        supplier_terhapus = cursor.rowcount

        # 6. Menghapus pelanggan dummy
        cursor.execute("""
            DELETE FROM pelanggan
            WHERE email LIKE 'pelanggan%@contoh.test'
        """)

        pelanggan_terhapus = cursor.rowcount

        # Memastikan akun pengguna tetap ada
        cursor.execute("""
            SELECT COUNT(*) FROM pengguna
        """)
        jumlah_pengguna = cursor.fetchone()[0]

        if jumlah_pengguna != 2:
            raise Exception(
                "Jumlah akun pengguna berubah. "
                "Transaksi dibatalkan."
            )

        # Simpan seluruh perubahan
        connection.commit()

        print("\n" + "=" * 55)
        print("PEMBERSIHAN BERHASIL!")
        print("=" * 55)
        print("Detail transaksi :", detail_terhapus)
        print("Penjualan        :", penjualan_terhapus)
        print("Barang           :", barang_terhapus)
        print("Kategori         :", kategori_terhapus)
        print("Supplier         :", supplier_terhapus)
        print("Pelanggan        :", pelanggan_terhapus)
        print("Akun pengguna    :", jumlah_pengguna)
        print("=" * 55)

    except Exception as e:
        connection.rollback()
        print("\nPEMBERSIHAN GAGAL!")
        print("Perubahan dibatalkan.")
        print("Penyebab:", e)

    finally:
        if cursor:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    bersihkan_data_dummy()
