
import pymysql


# Konfigurasi database
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = ""
DB_NAME = "db_toko_atk"
DB_PORT = 3306


def buat_koneksi():
    """
    Membuat koneksi ke database MySQL.
    """

    try:
        koneksi = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            port=DB_PORT,
            cursorclass=pymysql.cursors.DictCursor
        )

        return koneksi

    except pymysql.MySQLError as error:
        raise RuntimeError(
            f"Gagal menghubungkan ke database: {error}"
        )
