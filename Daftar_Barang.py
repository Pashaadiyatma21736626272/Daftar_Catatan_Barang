#Program Aplikasi Catatan/Daftar Barang
daftar_barang = []

# Menambahkan Barang 
def tambah_item():
  item = input("Masukkan nama barang: ")
  daftar_barang.append(item)
  print(f">{item}> telah ditambahkan ke daftar barang.")
  
  
# Melihat Daftar Barang 
def lihat_daftar():
    if not daftar_barang:
       print("Daftar barang kosong.")
    else:
       print("Daftar barang:")
       for i, item in enumerate(daftar_barang, 1):
            print(f"{i}. {item}")
            
    
# Menghapus Daftar Barang 
def hapus_item():
   item = input("Masukkan nama barang yang ingin dihapus: ")
   if item in daftar_barang:
      daftar_barang.remove(item)
      print(f">{item}> telah dihapus dari daftar barang. ")
   else:   
      print(f"item <{item}> tidak ditemukan.")
      
# Menu
while True:
   print("\nMenu:")
   print("1. Tambah Barang ")
   print("2. Lihat Daftar Barang ")
   print("3. Hapus Barang ")
   print("4. Keluar ")

   pilihan = input("Pilih opsi (1-4): ")

   if pilihan == "1":
      tambah_item()
   elif pilihan == "2":
      lihat_daftar()
   elif pilihan == "3":
      hapus_item()
   elif pilihan == "4":
      print("Terima kasih telah menggunakan Program Aplikasi ini! ")
      print("@pasha_adiyatma")
      break
   else:
      print("Pilihan tidak valid.silakan coba lagi.")