import json
from datetime import datetime
from collections import Counter

# --- KONFIGURASI NAMA FILE ---
FILE_BUKU = "buku.json"
FILE_ANGGOTA = "anggota.json"
FILE_LAPORAN = "laporan.json"

# --- HELPER FUNCTIONS (BACA/TULIS JSON) ---
def load_json(filename, root_key):
    """Membaca file JSON. Jika file tidak ada, kembalikan struktur kosong."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {root_key: []}

def save_json(filename, data):
    """Menulis data ke file JSON dengan format rapi."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

# ==========================================
# 1. MANAJEMEN ANGGOTA (anggota.json)
# ==========================================

def tambah_anggota():
    data = load_json(FILE_ANGGOTA, "anggota")
    
    print("\n--- Tambah Anggota Baru ---")
    anggota_baru = {
        "NIM": input("Masukkan NIM: "),
        "Nama Lengkap": input("Masukkan Nama Lengkap: "),
        "Program Studi": input("Masukkan Program Studi: "),
        "Tahun Masuk": int(input("Masukkan Tahun Masuk: "))
    }

    # Validasi NIM Unik
    if any(a["NIM"] == anggota_baru["NIM"] for a in data["anggota"]):
        print("⚠️ Gagal: NIM tersebut sudah terdaftar.")
    else:
        data["anggota"].append(anggota_baru)
        save_json(FILE_ANGGOTA, data)
        print("✅ Anggota berhasil ditambahkan.")

def tampilkan_anggota():
    data = load_json(FILE_ANGGOTA, "anggota")
    print(f"\n{'NIM':<15} | {'Nama Lengkap':<25} | {'Prodi'}")
    print("-" * 60)
    for a in data["anggota"]:
        print(f"{a['NIM']:<15} | {a['Nama Lengkap']:<25} | {a['Program Studi']}")

def update_anggota(nim):
    data = load_json(FILE_ANGGOTA, "anggota")
    anggota = next((a for a in data["anggota"] if a["NIM"] == nim), None)
    
    if not anggota:
        print(f"❌ Anggota dengan NIM {nim} tidak ditemukan.")
        return

    print(f"\nUbah Data: {anggota['Nama Lengkap']}")
    print("(Tekan Enter jika tidak ingin mengubah data)")
    
    nama = input("Nama Lengkap Baru: ").strip()
    prodi = input("Program Studi Baru: ").strip()
    tahun = input("Tahun Masuk Baru: ").strip()

    if nama: anggota["Nama Lengkap"] = nama
    if prodi: anggota["Program Studi"] = prodi
    if tahun: anggota["Tahun Masuk"] = int(tahun)
    
    save_json(FILE_ANGGOTA, data)
    print("✅ Data anggota berhasil diperbarui.")

def delete_anggota(nim):
    data = load_json(FILE_ANGGOTA, "anggota")
    # Filter list untuk membuang NIM yang cocok
    data_baru = [a for a in data["anggota"] if a["NIM"] != nim]
    
    if len(data_baru) < len(data["anggota"]):
        data["anggota"] = data_baru
        save_json(FILE_ANGGOTA, data)
        print(f"✅ Anggota dengan NIM {nim} berhasil dihapus.")
    else:
        print("❌ NIM tidak ditemukan.")

# ==========================================
# 2. MANAJEMEN BUKU (buku.json)
# ==========================================

def tambah_buku():
    data = load_json(FILE_BUKU, "buku")
    
    print("\n--- Tambah Buku Baru ---")
    buku_baru = {
        "id": input("Masukkan ID Buku (misal B99): "),
        "Judul Buku": input("Judul Buku: "),
        "Pengarang": input("Pengarang: "),
        "Tahun Terbit": int(input("Tahun Terbit: ")),
        "Penerbit": input("Penerbit: "),
        "Tempat Terbit": input("Tempat Terbit: "),
        "Jumlah Eksemplar": int(input("Jumlah Stok: "))
    }
    
    # Cek ID unik sederhana
    if any(b["id"] == buku_baru["id"] for b in data["buku"]):
        print("⚠️ ID Buku sudah ada.")
        return

    data["buku"].append(buku_baru)
    save_json(FILE_BUKU, data)
    print("✅ Buku berhasil ditambahkan.")

def tampilkan_buku():
    data = load_json(FILE_BUKU, "buku")
    print(f"\n{'ID':<5} | {'Judul Buku':<40} | {'Stok'}")
    print("-" * 60)
    for b in data["buku"]:
        print(f"{b['id']:<5} | {b['Judul Buku'][:38]:<40} | {b['Jumlah Eksemplar']}")

def cari_buku(keyword):
    data = load_json(FILE_BUKU, "buku")
    hasil = [b for b in data["buku"] if keyword.lower() in b["Judul Buku"].lower() or keyword.lower() in b["Pengarang"].lower()]

    if hasil:
        print(f"\n✅ Ditemukan {len(hasil)} buku:")
        for b in hasil:
            print(f"- {b['id']} | {b['Judul Buku']} | {b['Pengarang']}")
    else:
        print(f"🔍 Tidak ditemukan buku dengan kata kunci '{keyword}'.")

def update_buku(id_buku):
    data = load_json(FILE_BUKU, "buku")
    buku = next((b for b in data["buku"] if b["id"] == id_buku), None)
    
    if not buku:
        print("❌ Buku tidak ditemukan.")
        return

    print(f"\nEdit Buku: {buku['Judul Buku']}")
    judul = input(f"Judul Baru (Enter utk lewati): ").strip()
    stok = input(f"Stok Baru (Enter utk lewati): ").strip()

    if judul: buku["Judul Buku"] = judul
    if stok: buku["Jumlah Eksemplar"] = int(stok)

    save_json(FILE_BUKU, data)
    print("✅ Data buku diperbarui.")

def delete_buku(id_buku):
    data = load_json(FILE_BUKU, "buku")
    data_baru = [b for b in data["buku"] if b["id"] != id_buku]
    
    if len(data_baru) < len(data["buku"]):
        data["buku"] = data_baru
        save_json(FILE_BUKU, data)
        print("✅ Buku berhasil dihapus.")
    else:
        print("❌ ID Buku tidak ditemukan.")

# ==========================================
# 3. TRANSAKSI (Melibatkan 3 File)
# ==========================================

def peminjaman_buku():
    # Load semua database
    data_anggota = load_json(FILE_ANGGOTA, "anggota")
    data_buku = load_json(FILE_BUKU, "buku")
    data_pinjam = load_json(FILE_LAPORAN, "peminjaman")

    print("\n--- Form Peminjaman ---")
    # Validasi Anggota
    id_anggota = input("Masukkan NIM Peminjam: ").strip()
    if not any(a["NIM"] == id_anggota for a in data_anggota["anggota"]):
        print("❌ Data anggota tidak ditemukan. Harap registrasi dulu.")
        return

    # Validasi Buku
    id_buku = input("Masukkan ID Buku: ").strip()
    buku = next((b for b in data_buku["buku"] if b["id"] == id_buku), None)
    
    if not buku:
        print("❌ Buku tidak ditemukan.")
        return
    if buku["Jumlah Eksemplar"] < 1:
        print("❌ Stok buku habis, tidak bisa dipinjam.")
        return

    # Proses Transaksi
    buku["Jumlah Eksemplar"] -= 1  # Kurangi stok
    
    transaksi_baru = {
        "id_peminjaman": f"P{len(data_pinjam['peminjaman']) + 1:03}",
        "id_anggota": id_anggota,
        "id_buku": id_buku,
        "tanggal_pinjam": datetime.now().strftime("%Y-%m-%d"),
        "tanggal_kembali": None
    }
    data_pinjam["peminjaman"].append(transaksi_baru)

    # Simpan perubahan ke DUA file
    save_json(FILE_BUKU, data_buku)
    save_json(FILE_LAPORAN, data_pinjam)
    
    print("✅ Peminjaman berhasil dicatat.")

def pengembalian_buku():
    data_pinjam = load_json(FILE_LAPORAN, "peminjaman")
    data_buku = load_json(FILE_BUKU, "buku")

    print("\n--- Form Pengembalian ---")
    keyword = input("Masukkan ID Buku atau NIM Peminjam: ").strip()

    # Cari transaksi yang belum kembali (tanggal_kembali is None)
    transaksi = next(
        (p for p in data_pinjam["peminjaman"] 
         if (p["id_buku"] == keyword or p["id_anggota"] == keyword) 
         and p["tanggal_kembali"] is None), 
        None
    )

    if not transaksi:
        print("🔍 Tidak ditemukan peminjaman aktif untuk data tersebut.")
        return

    # Update Data
    transaksi["tanggal_kembali"] = datetime.now().strftime("%Y-%m-%d")

    # Kembalikan Stok
    buku = next((b for b in data_buku["buku"] if b["id"] == transaksi["id_buku"]), None)
    if buku:
        buku["Jumlah Eksemplar"] += 1
        print(f"📦 Stok buku '{buku['Judul Buku']}' bertambah kembali.")

    save_json(FILE_LAPORAN, data_pinjam)
    save_json(FILE_BUKU, data_buku)
    print("✅ Pengembalian berhasil diproses.")

# ==========================================
# 4. LAPORAN & STATISTIK
# ==========================================

def laporan_lengkap():
    """Menggabungkan data dari 3 file untuk tampilan lengkap"""
    buku_data = load_json(FILE_BUKU, "buku").get("buku", [])
    anggota_data = load_json(FILE_ANGGOTA, "anggota").get("anggota", [])
    pinjam_data = load_json(FILE_LAPORAN, "peminjaman").get("peminjaman", [])

    print("\n" + "="*85)
    print(f"{'ID':<6} | {'Peminjam':<20} | {'Judul Buku':<30} | {'Tgl Pinjam':<12} | {'Status'}")
    print("="*85)

    for p in pinjam_data:
        # Lookup Nama Anggota (Foreign Key: id_anggota -> NIM)
        nama_anggota = "Unknown"
        for a in anggota_data:
            if a["NIM"] == p["id_anggota"]:
                nama_anggota = a["Nama Lengkap"]
                break
        
        # Lookup Judul Buku (Foreign Key: id_buku -> id)
        judul_buku = "Unknown"
        for b in buku_data:
            if b["id"] == p["id_buku"]:
                judul_buku = b["Judul Buku"]
                break
        
        # Tentukan Status
        status = p["tanggal_kembali"] if p["tanggal_kembali"] else "DIPINJAM"
        
        print(f"{p['id_peminjaman']:<6} | {nama_anggota[:20]:<20} | {judul_buku[:28]:<30} | {p['tanggal_pinjam']:<12} | {status}")
    print("="*85)

def laporan_statistik():
    buku_data = load_json(FILE_BUKU, "buku").get("buku", [])
    pinjam_data = load_json(FILE_LAPORAN, "peminjaman").get("peminjaman", [])

    print("\n📊 --- STATISTIK PERPUSTAKAAN ---")
    
    # 1. Buku Terlaris
    if pinjam_data:
        id_list = [p["id_buku"] for p in pinjam_data]
        most_common = Counter(id_list).most_common(1)
        if most_common:
            id_top = most_common[0][0]
            count = most_common[0][1]
            
            # Cari judulnya
            judul_top = next((b["Judul Buku"] for b in buku_data if b["id"] == id_top), id_top)
            print(f"🏆 Buku Terpopuler : {judul_top} ({count} kali dipinjam)")
    else:
        print("🏆 Buku Terpopuler : Belum ada data.")

    # 2. Stok Habis
    habis = [b["Judul Buku"] for b in buku_data if b["Jumlah Eksemplar"] <= 0]
    if habis:
        print(f"⚠️ Stok Habis      : {', '.join(habis)}")
    else:
        print("✅ Stok Aman       : Semua buku tersedia.")