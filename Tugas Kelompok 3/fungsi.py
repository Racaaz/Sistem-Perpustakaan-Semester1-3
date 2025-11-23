import json
from datetime import datetime
from collections import Counter

def tambah_anggota(file_json):
    # Minta input dari pengguna
    anggota_baru = {
        "NIM": input("Masukkan NIM: "),
        "Nama Lengkap": input("Masukkan Nama Lengkap: "),
        "Program Studi": input("Masukkan Program Studi: "),
        "Tahun Masuk": int(input("Masukkan Tahun Masuk: "))
    }

    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {"anggota": []}

    data["anggota"].append(anggota_baru)

    with open(file_json, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("✅  anggota baru berhasil ditambahkan ke file JSON.")

def tambah_buku(file_json):
    # Minta input dari pengguna
    buku_baru = {
        "id": input("Masukkan ID Buku: "),
        "Judul Buku": input("Masukkan Judul Buku: "),
        "Pengarang": input("Masukkan Nama Pengarang: "),
        "Tahun Terbit": int(input("Masukkan Tahun Terbit: ")),
        "Penerbit": str(input("Masukkan Nama Penerbit: ")),
        "Tempat Terbit": input("Masukkan Tempat Terbit: "),
        "Jumlah Eksemplar": int(input("Masukkan Jumlah Eksemplar: "))
    }

    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {"buku": []}

    data["buku"].append(buku_baru)

    with open(file_json, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("✅ Buku berhasil ditambahkan ke file JSON.")


def tampilkan_buku(file_json):
    with open("list.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for buku in data["buku"]:
        print(f"{buku['id']} - {buku['Judul Buku']} - {buku['Pengarang']} - {buku['Tahun Terbit']} - {buku['Penerbit']} - {buku['Tempat Terbit']} - {buku['Jumlah Eksemplar']} ")

def tampilkan_anggota(file_json):
    with open("list.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    print("\n📊 Daftar anggota yang sudah registrasi")
    for anggota in data["anggota"]:
        print(f"{anggota['NIM']} - {anggota['Nama Lengkap']} - {anggota['Program Studi']} - {anggota['Tahun Masuk']}")


def cari_buku(file_json, keyword):
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("❌ File tidak ditemukan.")
        return

    hasil = []
    for buku in data.get("buku", []):
        if keyword.lower() in buku.get("Judul Buku", "").lower() or keyword.lower() in buku.get("Pengarang", "").lower():
            hasil.append(buku)

    if hasil:
        print(f"✅ Ditemukan {len(hasil)} buku yang cocok dengan kata kunci '{keyword}':\n")
        for b in hasil:
            print(f"- {b['id']} | {b['Judul Buku']} | {b['Pengarang']} | {b['Tahun Terbit']}")
    else:
        print(f"🔍 Tidak ditemukan buku dengan kata kunci '{keyword}'.")



def peminjaman_buku(file_json):
    # Baca data JSON
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("❌ File tidak ditemukan.")
        return

    # Validasi ID Anggota
    while True:
        id_anggota = input("Masukkan ID Anggota: ").strip()
        anggota_terdaftar = any(anggota["NIM"] == id_anggota for anggota in data.get("anggota", []))
        if anggota_terdaftar:
            break
        print("❌ ID Anggota tidak ditemukan. Silakan daftar terlebih dahulu atau ulangi input.")

    # Validasi ID Buku
    while True:
        id_buku = input("Masukkan ID Buku: ").strip()
        buku = next((b for b in data.get("buku", []) if b["id"] == id_buku), None)
        if not buku:
            print("❌ ID Buku tidak ditemukan. Ulangi input.")
            continue
        if buku.get("Jumlah Eksemplar", 0) < 1:
            print("❌ Buku tidak tersedia (stok habis). Ulangi input.")
            continue
        break

    # Kurangi stok buku
    buku["Jumlah Eksemplar"] -= 1

    # Buat data peminjaman
    transaksi = {
        "id_peminjaman": f"P{len(data.get('peminjaman', [])) + 1:03}",
        "id_anggota": id_anggota,
        "id_buku": id_buku,
        "tanggal_pinjam": datetime.now().strftime("%Y-%m-%d"),
        "tanggal_kembali": None
    }

    # Simpan transaksi ke JSON
    data.setdefault("peminjaman", []).append(transaksi)

    with open(file_json, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("✅ Peminjaman berhasil dicatat.")


def pengembalian_buku(file_json):
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("❌ File tidak ditemukan.")
        return

    # Input ID Buku atau ID Anggota
    keyword = input("Masukkan ID Buku atau ID Anggota: ").strip()

    # Cari transaksi peminjaman yang belum dikembalikan
    transaksi = next(
        (p for p in data.get("peminjaman", [])
         if (p["id_buku"] == keyword or p["id_anggota"] == keyword)
         and p["tanggal_kembali"] is None),
        None
    )

    if not transaksi:
        print("🔍 Tidak ditemukan transaksi peminjaman aktif untuk ID tersebut.")
        return

    # Perbarui tanggal pengembalian
    transaksi["tanggal_kembali"] = datetime.now().strftime("%Y-%m-%d")

    # Tambah stok buku
    for buku in data.get("buku", []):
        if buku["id"] == transaksi["id_buku"]:
            buku["Jumlah Eksemplar"] += 1
            break

    # Simpan kembali ke file JSON
    with open(file_json, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("✅ Pengembalian berhasil diproses dan data diperbarui.")

def laporan_buku(file_json):
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("❌ File tidak ditemukan.")
        return

    daftar_buku = data.get("buku", [])
    daftar_peminjaman = data.get("peminjaman", [])

    # a. Total buku
    total_buku = len(daftar_buku)

    # b. Buku paling banyak dipinjam
    hitung_peminjaman = Counter(p["id_buku"] for p in daftar_peminjaman)
    if hitung_peminjaman:
        id_terbanyak = hitung_peminjaman.most_common(1)[0][0]
        buku_terbanyak = next((b for b in daftar_buku if b["id"] == id_terbanyak), None)
    else:
        buku_terbanyak = None

    # c. Daftar buku lengkap dengan stok
    print("\n📚 Daftar Buku Lengkap:")
    for b in daftar_buku:
        print(f"- {b['id']} | {b['Judul Buku']} | Stok: {b['Jumlah Eksemplar']}")

    # d. Daftar buku yang habis stoknya
    habis = [b for b in daftar_buku if b.get("Jumlah Eksemplar", 0) == 0]

    # Tampilkan laporan
    print("\n📊 Laporan Koleksi Buku")
    print(f"- Total Judul Buku: {total_buku}")
    if buku_terbanyak:
        print(f"- Buku Paling Banyak Dipinjam: {buku_terbanyak['Judul Buku']} ({hitung_peminjaman[id_terbanyak]} kali)")
    else:
        print("- Buku Paling Banyak Dipinjam: Belum ada data peminjaman.")

    print("\n📕 Buku Habis Stok:")
    if habis:
        for b in habis:
            print(f"- {b['id']} | {b['Judul Buku']}")
    else:
        print("- Tidak ada buku yang habis stok.")

def laporan_peminjaman_aktif(file_json):
    import json
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"❌ File '{file_json}' tidak ditemukan.")
        return

    print("\n📋 Laporan Peminjaman Aktif:")
    for p in data.get("peminjaman", []):
        if p["tanggal_kembali"] is None:
            buku = next((b for b in data["buku"] if b["id"] == p["id_buku"]), {})
            anggota = next((a for a in data["anggota"] if a["NIM"] == p["id_anggota"]), {})
            print(f"- {p['id_buku']} | {buku.get('Judul Buku', '???')} | {anggota.get('Nama Lengkap', '???')} | {p['tanggal_pinjam']}")

def laporan_pengembalian(file_json):
    import json
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"❌ File '{file_json}' tidak ditemukan.")
        return

    print("\n📦 Laporan Pengembalian Buku:")
    for p in data.get("peminjaman", []):
        if p["tanggal_kembali"] is not None:
            buku = next((b for b in data["buku"] if b["id"] == p["id_buku"]), {})
            anggota = next((a for a in data["anggota"] if a["NIM"] == p["id_anggota"]), {})
            print(f"- {p['id_buku']} | {buku.get('Judul Buku', '???')} | {anggota.get('Nama Lengkap', '???')} | {p['tanggal_pinjam']} → {p['tanggal_kembali']}")

def laporan_semua_status(file_json):
    import json
    try:
        with open(file_json, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"❌ File '{file_json}' tidak ditemukan.")
        return

    print("\n🔄 Laporan Semua Transaksi:")
    for p in data.get("peminjaman", []):
        buku = next((b for b in data.get("buku", []) if b.get("id") == p.get("id_buku")), None)
        anggota = next((a for a in data.get("anggota", []) if a.get("NIM") == p.get("id_anggota")), None)

        judul_buku = buku.get("Judul Buku") if buku else "???"
        nama_anggota = anggota.get("Nama Lengkap") if anggota else "???"
        tanggal_kembali = p.get("tanggal_kembali") if p.get("tanggal_kembali") else "-"
        status = "Selesai" if p.get("tanggal_kembali") else "Belum Kembali"

        print(f"- {p['id_buku']} | {judul_buku} | {nama_anggota} | {p['tanggal_pinjam']} → {tanggal_kembali} | Status: {status}")

# #  pemanggilan fungsi tambah anggota
# # tambah_anggota("list.json")


# #  pemanggilan fungsi tambah buku
# # tambah_buku("list.json")


# # pemanggilan fungsi tampilkan buku
# tampilkan_buku()


# # pemanggilan fungsi tampilkan anggota
# # tampilkan_anggota()

# #Mencari buku
# kata_kunci = input("Masukkan judul atau nama pengarang: ")
# cari_buku("list.json", kata_kunci)

