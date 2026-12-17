
from db import get_connection

import hashlib
import secrets
import hmac




def get_all_barang():
    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                barang.id_barang,
                barang.kode_barang,
                barang.nama_barang,
                kategori.nama_kategori,
                supplier.nama_supplier,
                barang.harga_beli,
                barang.harga_jual,
                barang.stok,
                barang.stok_minimum,
                barang.satuan
            FROM barang
            INNER JOIN kategori
                ON barang.id_kategori = kategori.id_kategori
            LEFT JOIN supplier
                ON barang.id_supplier = supplier.id_supplier
            WHERE barang.status = 'aktif'
            ORDER BY barang.id_barang ASC
        """

        cursor.execute(query)
        hasil = cursor.fetchall()

        return hasil

    except Exception as e:
        print("Gagal mengambil data barang:", e)
        return []

    finally:
        if cursor:
            cursor.close()

        connection.close()
        
def get_all_kategori():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM kategori
            ORDER BY id_kategori ASC
        """

        cursor.execute(query)
        data = cursor.fetchall()

        return data

    except Exception as e:
        print("Gagal mengambil data kategori:", e)
        return []

    finally:
        cursor.close()
        connection.close()

def tambah_barang(kode, nama, id_kategori, id_supplier,
                  harga_beli, harga_jual, stok, stok_minimum, satuan):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO barang
            (kode_barang, nama_barang, id_kategori, id_supplier,
             harga_beli, harga_jual, stok, stok_minimum, satuan)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            kode, nama, id_kategori, id_supplier,
            harga_beli, harga_jual, stok, stok_minimum, satuan
        )

        cursor.execute(query, values)
        connection.commit()

        return True

    except Exception as e:
        connection.rollback()
        print("Gagal menambahkan barang:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()

def tambah_barang_banyak(daftar_barang):

    connection = get_connection()

    if connection is None:
        return False, "Koneksi database gagal."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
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
        """

        values = []

        for barang in daftar_barang:
            values.append((
                barang["kode"],
                barang["nama"],
                barang["kategori"],
                barang["supplier"],
                barang["harga_beli"],
                barang["harga_jual"],
                barang["stok"],
                barang["stok_minimum"],
                barang["satuan"]
            ))

        cursor.executemany(query, values)
        connection.commit()

        return True, (
            f"{cursor.rowcount} barang berhasil ditambahkan."
        )

    except Exception as e:
        connection.rollback()
        print("Gagal menambahkan banyak barang:", e)

        return False, f"Gagal menyimpan barang: {e}"

    finally:
        if cursor:
            cursor.close()

        connection.close()

def cari_barang(kata_kunci="", id_kategori=None):

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                barang.id_barang,
                barang.kode_barang,
                barang.nama_barang,
                kategori.nama_kategori,
                supplier.nama_supplier,
                barang.harga_beli,
                barang.harga_jual,
                barang.stok,
                barang.stok_minimum,
                barang.satuan
            FROM barang
            INNER JOIN kategori
                ON barang.id_kategori = kategori.id_kategori
            LEFT JOIN supplier
                ON barang.id_supplier = supplier.id_supplier
            WHERE 1=1
        """

        parameter = []

        # Pencarian kode dan nama barang
        if kata_kunci:
            query += """
                AND (
                    barang.kode_barang LIKE %s
                    OR barang.nama_barang LIKE %s
                    OR kategori.nama_kategori LIKE %s
                )
            """

            nilai = f"%{kata_kunci}%"

            parameter.extend([
                nilai,
                nilai,
                nilai
            ])

        # Filter berdasarkan kategori
        if id_kategori is not None:
            query += """
                AND barang.id_kategori = %s
            """

            parameter.append(id_kategori)

        query += " ORDER BY barang.id_barang ASC"

        cursor.execute(query, tuple(parameter))

        return cursor.fetchall()

    except Exception as e:
        print("Gagal mencari barang:", e)
        return []

    finally:
        if cursor:
            cursor.close()

        connection.close()

def update_barang(id_barang, nama, id_kategori, id_supplier,
                  harga_beli, harga_jual, stok, stok_minimum, satuan):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE barang
            SET
                nama_barang = %s,
                id_kategori = %s,
                id_supplier = %s,
                harga_beli = %s,
                harga_jual = %s,
                stok = %s,
                stok_minimum = %s,
                satuan = %s
            WHERE id_barang = %s
        """

        values = (
            nama, id_kategori, id_supplier,
            harga_beli, harga_jual, stok,
            stok_minimum, satuan, id_barang
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal mengubah data barang:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


def hapus_barang(id_barang):
    connection = get_connection()

    if connection is None:
        return False, "Koneksi database gagal."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE barang
            SET status = 'nonaktif'
            WHERE id_barang = %s
              AND status = 'aktif'
        """

        cursor.execute(query, (id_barang,))
        connection.commit()

        if cursor.rowcount > 0:
            return True, "Barang berhasil dinonaktifkan."

        return False, "Barang tidak ditemukan atau sudah dinonaktifkan."

    except Exception as e:
        connection.rollback()
        print("Gagal menonaktifkan barang:", e)
        return False, f"Gagal menonaktifkan barang: {e}"

    finally:
        if cursor:
            cursor.close()

        connection.close()

def get_barang_by_id(id_barang):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM barang
            WHERE id_barang = %s
        """

        cursor.execute(query, (id_barang,))
        hasil = cursor.fetchone()

        return hasil

    except Exception as e:
        print("Gagal mengambil detail barang:", e)
        return None

    finally:
        if cursor:
            cursor.close()
        connection.close()
def tambah_kategori(nama_kategori, deskripsi):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO kategori (nama_kategori, deskripsi)
            VALUES (%s, %s)
        """

        cursor.execute(query, (nama_kategori, deskripsi))
        connection.commit()

        return True

    except Exception as e:
        print("Gagal menambahkan kategori:", e)
        connection.rollback()
        return False

    finally:
        cursor.close()
        connection.close()


def update_kategori(id_kategori, nama_kategori, deskripsi):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            UPDATE kategori
            SET nama_kategori = %s,
                deskripsi = %s
            WHERE id_kategori = %s
        """

        cursor.execute(
            query,
            (nama_kategori, deskripsi, id_kategori)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        print("Gagal memperbarui kategori:", e)
        connection.rollback()
        return False

    finally:
        cursor.close()
        connection.close()
def hapus_kategori(id_kategori):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM kategori
            WHERE id_kategori = %s
        """

        cursor.execute(query, (id_kategori,))
        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal menghapus kategori:", e)
        return False

    finally:
        cursor.close()
        connection.close()
def get_all_supplier():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id_supplier,
                nama_supplier,
                alamat,
                no_telepon,
                email
            FROM supplier
            ORDER BY id_supplier ASC
        """

        cursor.execute(query)

        data = cursor.fetchall()

        return data

    except Exception as e:
        print("Gagal mengambil data supplier:", e)
        return []

    finally:
        cursor.close()
        connection.close()


def get_all_pelanggan():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id_pelanggan,
                nama_pelanggan,
                alamat,
                no_telepon,
                email
            FROM pelanggan
            ORDER BY id_pelanggan ASC
        """

        cursor.execute(query)

        data = cursor.fetchall()

        return data

    except Exception as e:
        print("Gagal mengambil data pelanggan:", e)
        return []

    finally:
        cursor.close()
        connection.close()


def tambah_supplier(nama_supplier, alamat, no_telepon, email):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO supplier (
                nama_supplier,
                alamat,
                no_telepon,
                email
            )
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (nama_supplier, alamat, no_telepon, email)
        )

        connection.commit()

        return True

    except Exception as e:
        connection.rollback()
        print("Gagal menambahkan supplier:", e)
        return False

    finally:
        cursor.close()
        connection.close()
def update_supplier(id_supplier, nama_supplier, alamat, no_telepon, email):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            UPDATE supplier
            SET
                nama_supplier = %s,
                alamat = %s,
                no_telepon = %s,
                email = %s
            WHERE id_supplier = %s
        """

        cursor.execute(
            query,
            (nama_supplier, alamat, no_telepon, email, id_supplier)
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal memperbarui supplier:", e)
        return False

    finally:
        cursor.close()
        connection.close()

def hapus_supplier(id_supplier):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM supplier
            WHERE id_supplier = %s
        """

        cursor.execute(query, (id_supplier,))

        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal menghapus supplier:", e)
        return False

    finally:
        cursor.close()
        connection.close()

def tambah_pelanggan(nama_pelanggan, alamat, no_telepon, email):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO pelanggan (
                nama_pelanggan,
                alamat,
                no_telepon,
                email
            )
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (nama_pelanggan, alamat, no_telepon, email)
        )

        connection.commit()

        return True

    except Exception as e:
        connection.rollback()
        print("Gagal menambahkan pelanggan:", e)
        return False

    finally:
        cursor.close()
        connection.close()

def update_pelanggan(
    id_pelanggan,
    nama_pelanggan,
    alamat,
    no_telepon,
    email
):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            UPDATE pelanggan
            SET
                nama_pelanggan = %s,
                alamat = %s,
                no_telepon = %s,
                email = %s
            WHERE id_pelanggan = %s
        """

        cursor.execute(
            query,
            (
                nama_pelanggan,
                alamat,
                no_telepon,
                email,
                id_pelanggan
            )
        )

        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal memperbarui pelanggan:", e)
        return False

    finally:
        cursor.close()
        connection.close()

def hapus_pelanggan(id_pelanggan):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM pelanggan
            WHERE id_pelanggan = %s
        """

        cursor.execute(query, (id_pelanggan,))
        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal menghapus pelanggan:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()

def get_barang_untuk_transaksi():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id_barang,
                kode_barang,
                nama_barang,
                harga_jual,
                stok
            FROM barang
            WHERE stok > 0
            ORDER BY nama_barang ASC
        """

        cursor.execute(query)

        data_barang = cursor.fetchall()

        return data_barang

    except Exception as e:
        print("Gagal mengambil data barang:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()

# ==========================================
# FUNGSI HASH PASSWORD
# ==========================================

def buat_password_hash(password):

    salt = secrets.token_hex(16)

    hasil_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        600000
    ).hex()

    return salt + "$" + hasil_hash


# ==========================================
# MEMVERIFIKASI PASSWORD
# ==========================================

def verifikasi_password(password, password_hash):

    try:
        salt, hash_asli = password_hash.split("$", 1)

        hasil_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            600000
        ).hex()

        return hmac.compare_digest(
            hasil_hash,
            hash_asli
        )

    except (ValueError, AttributeError):
        return False


# ==========================================
# PROSES LOGIN PENGGUNA
# ==========================================

def login_pengguna(username, password):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id_pengguna,
                nama_pengguna,
                username,
                password_hash,
                role
            FROM pengguna
            WHERE username = %s
            LIMIT 1
        """

        cursor.execute(query, (username,))
        pengguna = cursor.fetchone()

        if pengguna is None:
            return None

        password_benar = verifikasi_password(
            password,
            pengguna["password_hash"]
        )

        if not password_benar:
            return None

        # Menghapus hash sebelum data dikembalikan
        pengguna.pop("password_hash", None)

        return pengguna

    except Exception as e:
        print("Terjadi kesalahan saat login:", e)
        return None

    finally:
        if cursor:
            cursor.close()

        connection.close()


# ==========================================
# MENAMPILKAN SEMUA PENGGUNA
# ==========================================

def get_all_pengguna():

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                id_pengguna,
                nama_pengguna,
                username,
                role
            FROM pengguna
            ORDER BY id_pengguna ASC
        """

        cursor.execute(query)

        return cursor.fetchall()

    except Exception as e:
        print("Gagal mengambil data pengguna:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()


# ==========================================
# MENGAMBIL PENGGUNA BERDASARKAN ID
# ==========================================

def get_pengguna_by_id(id_pengguna):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM pengguna
            WHERE id_pengguna = %s
        """

        cursor.execute(query, (id_pengguna,))

        return cursor.fetchone()

    except Exception as e:
        print("Gagal mengambil pengguna:", e)
        return None

    finally:
        if cursor:
            cursor.close()
        connection.close()


# ==========================================
# MENAMBAHKAN PENGGUNA
# ==========================================

def tambah_pengguna(nama_pengguna, username, password, role):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        password_hash = buat_password_hash(password)

        query = """
            INSERT INTO pengguna (
                nama_pengguna,
                username,
                password_hash,
                role
            )
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (nama_pengguna, username, password_hash, role)
        )

        connection.commit()

        return True

    except Exception as e:
        connection.rollback()
        print("Gagal menambahkan pengguna:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


# ==========================================
# MENGEDIT PENGGUNA
# ==========================================

def update_pengguna(
    id_pengguna,
    nama_pengguna,
    username,
    password,
    role
):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        if password:

            password_hash = buat_password_hash(password)

            query = """
                UPDATE pengguna
                SET
                    nama_pengguna = %s,
                    username = %s,
                    password_hash = %s,
                    role = %s
                WHERE id_pengguna = %s
            """

            cursor.execute(
                query,
                (
                    nama_pengguna,
                    username,
                    password_hash,
                    role,
                    id_pengguna
                )
            )

        else:

            query = """
                UPDATE pengguna
                SET
                    nama_pengguna = %s,
                    username = %s,
                    role = %s
                WHERE id_pengguna = %s
            """

            cursor.execute(
                query,
                (
                    nama_pengguna,
                    username,
                    role,
                    id_pengguna
                )
            )

        connection.commit()

        return True


    except Exception as e:
        connection.rollback()
        print("Gagal mengedit pengguna:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


# ==========================================
# MENGHAPUS PENGGUNA
# ==========================================

def hapus_pengguna(id_pengguna):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            DELETE FROM pengguna
            WHERE id_pengguna = %s
        """

        cursor.execute(query, (id_pengguna,))

        connection.commit()

        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Gagal menghapus pengguna:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()


from datetime import datetime
from decimal import Decimal


def simpan_transaksi(id_pelanggan, id_pengguna, daftar_barang, uang_bayar):

    connection = get_connection()

    if connection is None:
        return False, "Koneksi database gagal."

    cursor = None

    try:
        cursor = connection.cursor()

        total_harga = Decimal("0.00")

        # Memeriksa barang dan menghitung total
        for item in daftar_barang:

            id_barang = item["id_barang"]
            jumlah = int(item["jumlah"])

            if jumlah <= 0:
                raise ValueError("Jumlah barang harus lebih dari 0.")

            cursor.execute(
                """
                SELECT harga_jual, stok
                FROM barang
                WHERE id_barang = %s
                FOR UPDATE
                """,
                (id_barang,)
            )

            barang = cursor.fetchone()

            if barang is None:
                raise ValueError("Barang tidak ditemukan.")

            harga_jual = Decimal(str(barang[0]))
            stok = int(barang[1])

            if jumlah > stok:
                raise ValueError(
                    f"Stok tidak mencukupi. Stok tersedia: {stok}"
                )

            item["harga_jual"] = harga_jual
            item["subtotal"] = harga_jual * jumlah

            total_harga += item["subtotal"]

        # Memeriksa pembayaran
        uang_bayar = Decimal(str(uang_bayar))

        if uang_bayar < total_harga:
            raise ValueError("Uang pembayaran masih kurang.")

        kembalian = uang_bayar - total_harga

        # Membuat kode transaksi unik
        kode_transaksi = (
            "TRX" + datetime.now().strftime("%Y%m%d%H%M%S%f")
        )

        # Menyimpan transaksi utama
        cursor.execute(
            """
            INSERT INTO penjualan
            (
                kode_transaksi,
                id_pelanggan,
                id_pengguna,
                total_harga,
                uang_bayar,
                kembalian
            )
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                kode_transaksi,
                id_pelanggan,
                id_pengguna,
                total_harga,
                uang_bayar,
                kembalian
            )
        )

        id_penjualan = cursor.lastrowid

        # Menyimpan detail dan mengurangi stok
        for item in daftar_barang:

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
                    item["id_barang"],
                    item["jumlah"],
                    item["harga_jual"],
                    item["subtotal"]
                )
            )

            cursor.execute(
                """
                UPDATE barang
                SET stok = stok - %s
                WHERE id_barang = %s
                """,
                (item["jumlah"], item["id_barang"])
            )

        connection.commit()

        return True, kode_transaksi

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_all_riwayat_penjualan():
    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                p.id_penjualan,
                p.kode_transaksi,
                p.tanggal_penjualan,
                COALESCE(pl.nama_pelanggan, 'Pelanggan Umum') AS nama_pelanggan,
                pg.nama_pengguna,
                p.total_harga,
                p.uang_bayar,
                p.kembalian
            FROM penjualan p
            LEFT JOIN pelanggan pl
                ON p.id_pelanggan = pl.id_pelanggan
            LEFT JOIN pengguna pg
                ON p.id_pengguna = pg.id_pengguna
            ORDER BY p.id_penjualan DESC
        """

        cursor.execute(query)
        return cursor.fetchall()

    except Exception as e:
        print("Gagal mengambil riwayat penjualan:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()

def get_detail_riwayat_penjualan(id_penjualan):
    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                dp.id_detail,
                b.kode_barang,
                b.nama_barang,
                dp.jumlah,
                dp.harga_jual,
                dp.subtotal
            FROM detail_penjualan dp
            JOIN barang b
                ON dp.id_barang = b.id_barang
            WHERE dp.id_penjualan = %s
            ORDER BY dp.id_detail ASC
        """

        cursor.execute(query, (id_penjualan,))
        return cursor.fetchall()

    except Exception as e:
        print("Gagal mengambil detail transaksi:", e)
        return []

    finally:
        if cursor:
            cursor.close()
        connection.close()

def get_laporan_penjualan(tanggal_awal, tanggal_akhir):

    connection = get_connection()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                p.id_penjualan,
                p.kode_transaksi,
                p.tanggal_penjualan,
                COALESCE(pl.nama_pelanggan, 'Pelanggan Umum') AS nama_pelanggan,
                pg.nama_pengguna,
                p.total_harga,
                p.uang_bayar,
                p.kembalian
            FROM penjualan p
            LEFT JOIN pelanggan pl
                ON p.id_pelanggan = pl.id_pelanggan
            LEFT JOIN pengguna pg
                ON p.id_pengguna = pg.id_pengguna
            WHERE DATE(p.tanggal_penjualan)
                BETWEEN %s AND %s
            ORDER BY p.tanggal_penjualan DESC
        """

        cursor.execute(query, (tanggal_awal, tanggal_akhir))

        return cursor.fetchall()

    except Exception as e:
        print("Gagal mengambil laporan penjualan:", e)
        return []

    finally:
        if cursor:
            cursor.close()

        connection.close()

# ==========================================
# RESET PASSWORD PENGGUNA
# ==========================================

def reset_password_pengguna(username, password_baru):

    connection = get_connection()

    if connection is None:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        password_hash = buat_password_hash(password_baru)

        query = """
            UPDATE pengguna
            SET password_hash = %s
            WHERE username = %s
        """

        cursor.execute(
            query,
            (password_hash, username)
        )

        connection.commit()

        return cursor.rowcount == 1

    except Exception as e:
        connection.rollback()
        print("Gagal reset password:", e)
        return False

    finally:
        if cursor:
            cursor.close()

        connection.close()

