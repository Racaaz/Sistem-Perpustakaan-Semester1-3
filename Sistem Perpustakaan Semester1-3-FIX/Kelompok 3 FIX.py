import os
import fungsi_1  # Pastikan file fungsi_1.py berada satu folder dengan file ini
import pwinput  # pip install pwinput (install di terminal)

# fungsi_1 untuk membersihkan layar (agar support Windows & Linux/Mac)
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

usn = ""
password = ""
lanjut = "" 

clear_screen()
print("Selamat Datang di Perpustakaan Jurusan Teknik Elektro Politeknik Negeri Pontianak")

# Loop Login
while usn != "Kelompok 3" or password != "Mobile_3":
    usn = input("Masukkan Username: ")
    password = pwinput.pwinput(prompt="Masukkan password Anda: ", mask='*')
    
    if usn == "Kelompok 3" and password == "Mobile_3":
        print("\nLogin Berhasil! Silakan Tekan Enter untuk Masuk Sistem.")
        input() # Tunggu enter
        
        # Loop Menu Utama
        while lanjut.lower() != "n": # Ubah logika agar loop jalan selama bukan 'n'
            clear_screen()
            print("=" * 10, "SISTEM PERPUSTAKAAN", "=" * 10)
            print("1.  Registrasi Anggota")
            print("2.  Tambah Buku")
            print("3.  Lihat Daftar & Cari Buku")
            print("4.  Peminjaman Buku")
            print("5.  Pengembalian Buku")
            print("6.  Laporan Koleksi Buku (Statistik)")
            print("7.  Laporan Riwayat Peminjaman (Lengkap)")
            print("8.  Tampilkan Semua Anggota")
            print("9.  Update/Edit Buku")
            print("10. Hapus Buku")
            print("11. Update/Edit Anggota")
            print("12. Hapus Anggota")
            print("0.  Keluar")
            print("=" * 40)
            
            try:
                pilihan = int(input("Pilih menu (0-12): "))
            except ValueError:
                print("❌ Input harus berupa angka!")
                input("Tekan Enter untuk kembali...")
                continue

            print("\n")

            if pilihan == 1:
                fungsi_1.tambah_anggota()
            
            elif pilihan == 2:
                fungsi_1.tambah_buku()
            
            elif pilihan == 3:
                print("=" * 10, "DAFTAR BUKU", "=" * 10)
                fungsi_1.tampilkan_buku()
                print("-" * 40)
                cari = input("Ingin mencari buku? (y/n): ")
                if cari.lower() == 'y':
                    kata_kunci = input("Masukkan judul atau nama pengarang: ")
                    fungsi_1.cari_buku(kata_kunci)
            
            elif pilihan == 4:
                fungsi_1.peminjaman_buku()
            
            elif pilihan == 5:
                fungsi_1.pengembalian_buku()
            
            elif pilihan == 6:
                # Laporan Buku/Statistik
                fungsi_1.laporan_statistik()
            
            elif pilihan == 7:
                # Menggabungkan Laporan Peminjaman, Pengembalian, dan Status
                # Karena fungsi_1.py baru menyatukan ini dalam satu laporan lengkap
                fungsi_1.laporan_lengkap()
            
            elif pilihan == 8:
                fungsi_1.tampilkan_anggota()
            
            elif pilihan == 9:
                fungsi_1.tampilkan_buku() # Tampilkan dulu agar user tahu ID-nya
                print("-" * 20)
                id_buku = input("Masukkan ID buku yang ingin diupdate: ")
                fungsi_1.update_buku(id_buku)
            
            elif pilihan == 10:
                fungsi_1.tampilkan_buku()
                print("-" * 20)
                id_buku = input("Masukkan ID buku yang ingin dihapus: ")
                fungsi_1.delete_buku(id_buku)
            
            elif pilihan == 11:
                fungsi_1.tampilkan_anggota()
                print("-" * 20)
                nim = input("Masukkan NIM Anggota yang ingin diupdate: ")        
                fungsi_1.update_anggota(nim)
            
            elif pilihan == 12:
                fungsi_1.tampilkan_anggota()
                print("-" * 20)
                nim = input("Masukkan NIM Anggota yang ingin dihapus: ")        
                fungsi_1.delete_anggota(nim)
            
            elif pilihan == 0:
                konfirmasi = input("Apakah anda yakin ingin keluar? (y/n): ")
                if konfirmasi.lower() == 'y':
                    print("Terima kasih sudah menggunakan sistem perpustakaan kami.")
                    exit()
            
            else:
                print("❌ Pilihan tidak tersedia.")

            # Pause sebelum kembali ke menu
            print("\n")
            input("Tekan Enter untuk kembali ke menu utama...")
            lanjut = "y"

    else:
        print("❌ Login gagal! Username atau Password salah.")
        retry = input("Coba lagi? (y/n): ")
        if retry.lower() != 'y':
            print("Terima kasih.")
            break
        clear_screen()