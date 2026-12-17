
from repository import reset_password_pengguna

# Reset password Admin
hasil_admin = reset_password_pengguna(
    "admin01",
    "Admin123!"
)

# Reset password Kasir
hasil_kasir = reset_password_pengguna(
    "kasir01",
    "Kasir123!"
)

if hasil_admin:
    print("Password Admin berhasil diubah!")
else:
    print("Password Admin gagal diubah!")

if hasil_kasir:
    print("Password Kasir berhasil diubah!")
else:
    print("Password Kasir gagal diubah!")
