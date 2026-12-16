# tampil_riwayat.py
# Isi     : R2 Tampilkan Seluruh Riwayat, R3 Riwayat per Buku, R4 Riwayat Terbaru
# Catatan : memakai input_wajib dan potong_teks dari buku.py, dan daftar_riwayat dari riwayat.py.
#           Semua tampilan menelusuri linked list langsung (tanpa menyalin ke list lain).
 
from buku import potong_teks
from riwayat import daftar_riwayat
 
GARIS = "-" * 110
 
 
def cetak_header_tabel():
    print(GARIS)
    print(f"{'No':<4}{'Waktu':<20}{'Aksi':<16}{'Kode':<8}{'Judul Buku':<22}{'Nilai Lama':<20}{'Nilai Baru':<20}")
    print(GARIS)
 
 
def cetak_baris_riwayat(catatan):
    print(f"{catatan['no_urut']:<4}"
          f"{catatan['waktu']:<20}"
          f"{catatan['aksi']:<16}"
          f"{potong_teks(catatan['kode_buku'], 7):<8}"
          f"{potong_teks(catatan['judul'], 21):<22}"
          f"{potong_teks(catatan['nilai_lama'], 19):<20}"
          f"{potong_teks(catatan['nilai_baru'], 19):<20}")
 
 
# ---------- R2: Tampilkan Seluruh Riwayat ----------
 
def tampil_semua_riwayat():
    print("\n--- RIWAYAT BUKU ---")
    if daftar_riwayat.head is None:
        print("Belum ada riwayat.")
        return
 
    jumlah_tambah = jumlah_pinjam = jumlah_kembali = jumlah_hapus = 0
 
    cetak_header_tabel()
    # traversal dari head (paling lama) sampai ujung (paling baru)
    node = daftar_riwayat.head
    while node is not None:
        cetak_baris_riwayat(node.data)
        aksi = node.data["aksi"]
        if aksi == "TAMBAH":
            jumlah_tambah += 1
        elif aksi == "PINJAM":
            jumlah_pinjam += 1
        elif aksi == "KEMBALI":
            jumlah_kembali += 1
        elif aksi == "HAPUS":
            jumlah_hapus += 1
        node = node.next
    print(GARIS)
    print(f"Ringkasan: TAMBAH {jumlah_tambah} | PINJAM {jumlah_pinjam} | "
          f"KEMBALI {jumlah_kembali} | HAPUS {jumlah_hapus} | Total {daftar_riwayat.ukuran}")

