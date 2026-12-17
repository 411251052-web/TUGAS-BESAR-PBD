
from db import buat_koneksi

try:
    koneksi = buat_koneksi()

    print("Koneksi MySQL berhasil!")

    with koneksi.cursor() as cursor:

        cursor.execute("SELECT DATABASE()")
        database = cursor.fetchone()

        print("Database aktif:", database)

        cursor.execute("SHOW TABLES")
        tabel = cursor.fetchall()

        print("Daftar tabel:")

        for item in tabel:
            print(item)

    koneksi.close()

except Exception as error:
    print("Koneksi gagal:", error)
