import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"


def ambil_semua():
    try:
        response = requests.get(BASE_URL, timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Gagal terhubung ke server API: {e}")
        return

    if response.status_code == 200:
        data = response.json()
        print("\n=== DAFTAR MAHASISWA ===")
        if not data:
            print("Belum ada data mahasiswa.")
            return
        for mhs in data:
            print(
                f"ID: {mhs.get('id')} | Nama: {mhs.get('nama')} | "
                f"NIM: {mhs.get('nim')} | Jurusan: {mhs.get('jurusan')}"
            )
    else:
        print(f"Gagal mengambil data (status code: {response.status_code}).")


def ambil_satu(id_mhs):
    try:
        response = requests.get(f"{BASE_URL}/{id_mhs}", timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Gagal terhubung ke server API: {e}")
        return

    if response.status_code == 200:
        mhs = response.json()
        print("\n=== DETAIL MAHASISWA ===")
        print(f"ID      : {mhs.get('id')}")
        print(f"Nama    : {mhs.get('nama')}")
        print(f"NIM     : {mhs.get('nim')}")
        print(f"Jurusan : {mhs.get('jurusan')}")
    elif response.status_code == 404:
        print(f"Data mahasiswa dengan ID {id_mhs} tidak ditemukan.")
    else:
        print(f"Terjadi kesalahan (status code: {response.status_code}).")


def tambah_mahasiswa():
    nama = input("Masukkan nama: ").strip()
    nim = input("Masukkan NIM: ").strip()
    jurusan = input("Masukkan jurusan (default: Informatika): ").strip() or "Informatika"

    payload = {
        "nama": nama,
        "nim": nim,
        "jurusan": jurusan,
    }

    try:
        response = requests.post(BASE_URL, json=payload, timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Gagal terhubung ke server API: {e}")
        return

    if response.status_code == 201:
        mhs = response.json()
        print(f"Berhasil menambahkan mahasiswa: {mhs.get('nama')} (ID: {mhs.get('id')}).")
    elif response.status_code == 400:
        pesan = response.json().get("pesan", "Nama atau NIM tidak boleh kosong.")
        print(f"Gagal menambah data: {pesan}")
    else:
        print(f"Gagal menambah data (status code: {response.status_code}).")


def hapus_mahasiswa(id_mhs):
    try:
        response = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Gagal terhubung ke server API: {e}")
        return

    if response.status_code == 200:
        print(f"Mahasiswa dengan ID {id_mhs} berhasil dihapus.")
    elif response.status_code == 404:
        print(f"Data mahasiswa dengan ID {id_mhs} tidak ditemukan.")
    else:
        print(f"Gagal menghapus data (status code: {response.status_code}).")


def menu():
    while True:
        print("\n=== MENU DATA MAHASISWA ===")
        print("1. Lihat semua mahasiswa (GET)")
        print("2. Cari mahasiswa berdasarkan id (GET)")
        print("3. Tambah mahasiswa (POST)")
        print("4. Hapus mahasiswa (DELETE)")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ").strip()
        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_input = input("Masukkan ID mahasiswa: ").strip()
            if id_input.isdigit():
                ambil_satu(int(id_input))
            else:
                print("ID harus berupa angka.")
        elif pilihan == "3":
            tambah_mahasiswa()
        elif pilihan == "4":
            id_input = input("Masukkan ID mahasiswa yang akan dihapus: ").strip()
            if id_input.isdigit():
                hapus_mahasiswa(int(id_input))
            else:
                print("ID harus berupa angka.")
        elif pilihan == "5":
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih 1-5.")


if __name__ == "__main__":
    menu()