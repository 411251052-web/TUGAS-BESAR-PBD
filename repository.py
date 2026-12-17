
from db import buat_koneksi
import pymysql


class DataError(Exception):
    """Menangani kesalahan dalam pengolahan data."""
    pass


def ambil_semua(kata_kunci=""):
    """
    Mengambil seluruh data barang.
    Bisa melakukan pencarian berdasarkan nama,
    kategori, dan merek.
    """

    koneksi = None

    try:
        koneksi = buat_koneksi()

        with koneksi.cursor() as cursor:

            if kata_kunci:
                sql = """
                    SELECT * FROM barang
                    WHERE nama_barang LIKE %s
                    OR kategori LIKE %s
                    OR merek LIKE %s
                    ORDER BY id_barang DESC
                """

                pola = f"%{kata_kunci}%"

                cursor.execute(
                    sql,
                    (pola, pola, pola)
                )

            else:
                sql = """
                    SELECT * FROM barang
                    ORDER BY id_barang DESC
                """

                cursor.execute(sql)

            return cursor.fetchall()

    except pymysql.MySQLError as error:
        raise DataError(f"Gagal mengambil data: {error}")

    finally:
        if koneksi:
            koneksi.close()


def ambil_berdasarkan_id(id_barang):
    """
    Mengambil satu data barang berdasarkan ID.
    """

    koneksi = None

    try:
        koneksi = buat_koneksi()

        with koneksi.cursor() as cursor:

            sql = """
                SELECT * FROM barang
                WHERE id_barang = %s
            """

            cursor.execute(sql, (id_barang,))

            return cursor.fetchone()

    except pymysql.MySQLError as error:
        raise DataError(f"Gagal mengambil detail barang: {error}")

    finally:
        if koneksi:
            koneksi.close()


def tambah(data):
    """
    Menambahkan data barang baru.
    """

    koneksi = None

    try:
        koneksi = buat_koneksi()

        with koneksi.cursor() as cursor:

            sql = """
                INSERT INTO barang
                (
                    nama_barang,
                    kategori,
                    merek,
                    harga_beli,
                    harga_jual,
                    stok,
                    satuan,
                    lokasi_rak,
                    tanggal_masuk
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """

            nilai = (
                data["nama_barang"],
                data["kategori"],
                data["merek"],
                data["harga_beli"],
                data["harga_jual"],
                data["stok"],
                data["satuan"],
                data["lokasi_rak"],
                data["tanggal_masuk"]
            )

            cursor.execute(sql, nilai)

        koneksi.commit()

    except pymysql.MySQLError as error:
        if koneksi:
            koneksi.rollback()

        raise DataError(f"Gagal menambahkan data: {error}")

    finally:
        if koneksi:
            koneksi.close()


def ubah(id_barang, data):
    """
    Memperbarui data barang berdasarkan ID.
    """

    koneksi = None

    try:
        koneksi = buat_koneksi()

        with koneksi.cursor() as cursor:

            sql = """
                UPDATE barang SET
                    nama_barang = %s,
                    kategori = %s,
                    merek = %s,
                    harga_beli = %s,
                    harga_jual = %s,
                    stok = %s,
                    satuan = %s,
                    lokasi_rak = %s,
                    tanggal_masuk = %s
                WHERE id_barang = %s
            """

            nilai = (
                data["nama_barang"],
                data["kategori"],
                data["merek"],
                data["harga_beli"],
                data["harga_jual"],
                data["stok"],
                data["satuan"],
                data["lokasi_rak"],
                data["tanggal_masuk"],
                id_barang
            )

            cursor.execute(sql, nilai)

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT id_barang FROM barang WHERE id_barang = %s",
                    (id_barang,)
                )

                if cursor.fetchone() is None:
                    raise DataError("Data barang tidak ditemukan.")

        koneksi.commit()

    except pymysql.MySQLError as error:
        if koneksi:
            koneksi.rollback()

        raise DataError(f"Gagal mengubah data: {error}")

    except DataError:
        if koneksi:
            koneksi.rollback()
        raise

    finally:
        if koneksi:
            koneksi.close()


def hapus(id_barang):
    """
    Menghapus data barang berdasarkan ID.
    """

    koneksi = None

    try:
        koneksi = buat_koneksi()

        with koneksi.cursor() as cursor:

            sql = """
                DELETE FROM barang
                WHERE id_barang = %s
            """

            cursor.execute(sql, (id_barang,))

            if cursor.rowcount == 0:
                raise DataError("Data barang tidak ditemukan.")

        koneksi.commit()

    except pymysql.MySQLError as error:
        if koneksi:
            koneksi.rollback()

        raise DataError(f"Gagal menghapus data: {error}")

    except DataError:
        if koneksi:
            koneksi.rollback()
        raise

    finally:
        if koneksi:
            koneksi.close()
