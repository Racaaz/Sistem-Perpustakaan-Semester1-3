import os
os.system('cls')
import fungsi
import json

usn = ""
password = ""
lanjut = "" 

while usn != "Kelompok 3" or password != "Mobile":
  usn = input("Masukkan Username: ")
  password = input("Masukkan Password: ")
  while lanjut != "y":
    if usn == "Kelompok 3" and password == "Mobile":
      print('\n')
      print("=" * 10, "Sistem Perpustakaan", "=" * 10)
      print("1. Registrasi Anggota")
      print("2. Tambah Buku")
      print("3. Lihat Daftar Buku")
      print("4. Peminjaman Buku")
      print("5. Pengembalian Buku")
      print("6. Laporan Buku")
      print("7. Laporan Peminjaman")
      print("8. Laporan Pengembalian")
      print("9. Laporan Semua Status")
      print("10. Tampilkan Semua Anggota")
      print("0. Keluar")
      pilihan = int(input("Pilih menu sistem perpustakaan yang ingin diakses, dari 0-10: "))
      if pilihan == 1:
        fungsi.tambah_anggota("list.json")
      elif pilihan == 2:
        fungsi.tambah_buku("list.json")
      elif pilihan == 3:
        print("=" * 10, "Daftar Buku", "=" * 10)
        fungsi.tampilkan_buku("list.json")
        print("=" * 50)
        kata_kunci = input("Masukkan judul atau nama pengarang: ")
        fungsi.cari_buku("list.json", kata_kunci)
        print("=" * 50)
      elif pilihan == 4:
        fungsi.peminjaman_buku("list.json")
      elif pilihan == 5:
        fungsi.pengembalian_buku("list.json")
      elif pilihan == 6:
        fungsi.laporan_buku("list.json")
      elif pilihan == 7:
        fungsi.laporan_peminjaman_aktif("list.json")
      elif pilihan == 8:
        fungsi.laporan_pengembalian("list.json")
      elif pilihan == 9:
        fungsi.laporan_semua_status("list.json")
      elif pilihan == 10:
        fungsi.tampilkan_anggota("list.json")
      elif pilihan == 0:
        lanjut = input("Apakah anda ingin berhenti? y/n ")
      else:
        print("Pilihan tidak sesuai, masukkan ulang!")

    else:
      print("Login gagal, silahkan coba lagi!")
      usn = input("Masukkan Username: ")
      password = input("Masukkan Password: ")

print("Terima kasih sudah menggunakan sistem perpustakaan kami")

#Ade pernah hack di sini :)
#Hati hati Kalian
