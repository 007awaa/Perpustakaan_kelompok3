from buku import input_wajib, cari_by_kode, konfirmasi
from inti import ubah_status, hapus_dari_koleksi
from riwayat import catat_riwayat, ringkasan_buku
from undo import rekam_undo
from antrean import jumlah_pemesan, bisa_dipinjam_langsung
import buku

def update_status_buku(koleksi_buku):
    print("\n--- UPDATE STATUS BUKU ---")
    if len(koleksi_buku) == 0:
        print("Belum ada buku dalam koleksi.")
        return

    kode = input_wajib("Masukkan kode buku: ")
    if kode is None:
        return

    buku = cari_by_kode(koleksi_buku, kode)
    if buku is None:
        print(f"\nBuku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return

    print(f"\nJudul          : {buku['judul']}")
    print(f"Pengarang      : {buku['pengarang']}")
    print(f"Status saat ini: {buku['status']}")


    status_lama = buku["status"]
    if status_lama == "Tersedia":
        status_baru = "Dipinjam"
        kata_kerja = "dipinjam"
    else:
        status_baru = "Tersedia"
        kata_kerja = "dikembalikan"

    if konfirmasi(f"\nUbah status menjadi '{status_baru}'? (y/n): "):
        ubah_status(buku, status_baru)
        print(f"Buku '{buku['judul']}' berhasil {kata_kerja}. "
              f"Status diubah: {status_lama} menjadi {status_baru}.")
        aksi = "PINJAM" if status_baru == "Dipinjam" else "KEMBALI"
        if aksi == "KEMBALI" and jumlah_pemesan(buku["kode_buku"]) > 0:
            print(f"Buku '{buku['judul']}' memiliki {jumlah_pemesan(buku['kode_buku'])} "
                  "pemesan di antrean. Gunakan menu Layani pemesan.")

        catat_riwayat(aksi, buku["kode_buku"], buku["judul"], status_lama, status_baru)   # Tahap 2 (R1)
        rekam_undo(aksi, buku["kode_buku"], status_lama)                                   # Tahap 3 (U2)

    else:
        print("Perubahan status dibatalkan.")


def hapus_buku(koleksi_buku):
    print("\n--- HAPUS BUKU ---")
    if len(koleksi_buku) == 0:
        print("Belum ada buku dalam koleksi.")
        return

    kode = input_wajib("Masukkan kode buku yang akan dihapus: ")
    if kode is None:
        return

    buku = cari_by_kode(koleksi_buku, kode)
    if buku is None:
        print(f"\nBuku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return


    if buku["status"] == "Dipinjam":
            print(f"\nBuku '{buku['judul']}' tidak dapat dihapus karena sedang dalam status Dipinjam.")
            print("Pastikan buku dikembalikan terlebih dahulu sebelum dihapus dari koleksi.")
            return
    
    if buku["status"] == "Tersedia" and not bisa_dipinjam_langsung(buku):
        print(f"\nBuku '{buku['judul']}' tidak dapat dipinjam langsung karena memiliki "
              f"{jumlah_pemesan(buku['kode_buku'])} pemesan di antrean. Gunakan menu Layani pemesan.")
        return
 
    if jumlah_pemesan(buku["kode_buku"]) > 0:
        print(f"\nBuku '{buku['judul']}' tidak dapat dihapus karena masih memiliki "
              f"{jumlah_pemesan(buku['kode_buku'])} pemesan di antrean. "
              "Layani atau keluarkan pemesan terlebih dahulu.")
        return
 
    print(f"\nJudul     : {buku['judul']}")
    print(f"Pengarang : {buku['pengarang']}")
    print(f"Genre     : {buku['genre']}")
    print(f"Status    : {buku['status']}")
    
    if konfirmasi("\nYakin ingin menghapus buku ini? (y/n): "):
        catat_riwayat(aksi, buku["kode_buku"], buku["judul"], status_lama, status_baru)   # Tahap 2 (R1)
        rekam_undo(aksi, buku["kode_buku"], status_lama)                                   # Tahap 3 (U2)

        print(f"Buku '{buku['judul']}' dengan kode {buku['kode_buku']} berhasil dihapus dari koleksi.")
        catat_riwayat("HAPUS", buku["kode_buku"], buku["judul"], ringkasan_buku(buku), "-")   # Tahap 2 (R1)
        rekam_undo("HAPUS", buku["kode_buku"], salinan, posisi)                               # Tahap 3 (U2)

    else:
        print("Penghapusan dibatalkan.")