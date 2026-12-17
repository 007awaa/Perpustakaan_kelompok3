from buku import tambah_buku, tampilkan_semua_buku
from pencarian import cari_buku, filter_buku_by_genre
from pengelolaan import update_status_buku, hapus_buku
from tampil_riwayat import tampil_semua_riwayat, tampil_riwayat_per_buku, tampil_riwayat_terbaru
from undo import undo_terakhir, lihat_aksi_terakhir
from antrean import pesan_buku, layani_pemesan, lihat_antrean

koleksi_buku = []

def tampilkan_menu():
    print("\n" + "=" * 40)
    print("        SISTEM PERPUSTAKAAN MINI")
    print("=" * 40)
    print("1. Tambah Buku Baru")
    print("2. Tampilkan Semua Buku")
    print("3. Cari Buku")
    print("4. Update Status Buku")
    print("5. Filter Buku Berdasarkan Genre")
    print("6. Hapus Buku")
    print("7. Tampilkan Riwayat")
    print("8. Riwayat per Buku")
    print("9. Riwayat Terbaru")
    print("10. Undo Aksi Terakhir")
    print("11. Lihat Aksi Terakhir")
    print("12. Pesan Buku (Antrean)")
    print("13. Layani Pemesan")
    print("14. Lihat Antrean Pemesanan")
    print("0. Keluar")
    print("-" * 40)
def menu_utama():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu [0-14]: ").strip()

        if pilihan == "1":
            tambah_buku(koleksi_buku)
        elif pilihan == "2":
            tampilkan_semua_buku(koleksi_buku)
        elif pilihan == "3":
            cari_buku(koleksi_buku)
        elif pilihan == "4":
            update_status_buku(koleksi_buku)
        elif pilihan == "5":
            filter_buku_by_genre(koleksi_buku)
        elif pilihan == "6":
            hapus_buku(koleksi_buku)
        elif pilihan == "7":
            tampil_semua_riwayat()
        elif pilihan == "8":
            tampil_riwayat_per_buku()
        elif pilihan == "9":
            tampil_riwayat_terbaru()
        elif pilihan == "10":
            undo_terakhir(koleksi_buku)
        elif pilihan == "11":
            lihat_aksi_terakhir()
        elif pilihan == "12":
            pesan_buku(koleksi_buku)
            tampil_riwayat_terbaru()
        elif pilihan == "13":
            layani_pemesan(koleksi_buku)
        elif pilihan == "14":
            lihat_antrean(koleksi_buku)
        elif pilihan == "0":
            print("\nTerima kasih. Program selesai.")
            break
        else:
            print("\n[!] Pilihan tidak valid. Masukkan angka 0 sampai 14.")

if __name__ == "__main__":
    menu_utama()
