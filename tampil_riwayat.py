# tampil_riwayat.py
# Isi     : R2 Tampilkan Seluruh Riwayat, R3 Riwayat per Buku, R4 Riwayat Terbaru
# Catatan : memakai input_wajib dan potong_teks dari buku.py, dan daftar_riwayat dari riwayat.py.
#           Semua tampilan menelusuri linked list langsung (tanpa menyalin ke list lain).
 
from buku import input_wajib, potong_teks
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
 
 
Ganti dengan:
def kode_sama(kode_a, kode_b):
    """Cocokkan kode secara utuh dan tidak case sensitive (sama seperti cari_by_kode di F3)."""
    return kode_a.lower() == kode_b.lower()
 
 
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

    # ---------- R3: Tampilkan Riwayat per Buku ----------
 
def hitung_riwayat_kode(kode):
    """Hitung jumlah catatan untuk satu kode buku (traversal, tanpa menyimpan ke list)."""
    jumlah = 0
    node = daftar_riwayat.head
    while node is not None:
        if kode_sama(node.data["kode_buku"], kode):
            jumlah += 1
        node = node.next
    return jumlah

 
def tampil_riwayat_per_buku():
    print("\n--- RIWAYAT PER BUKU ---")
    kode = input_wajib("Masukkan kode buku: ")
    if kode is None:
        return
 
    jumlah = hitung_riwayat_kode(kode)
    if jumlah == 0:
        print(f"\nTidak ada riwayat untuk buku dengan kode '{kode}'.")
        return
 
    print(f"\nMenampilkan {jumlah} riwayat untuk buku {kode}.")
    cetak_header_tabel()
    node = daftar_riwayat.head
    while node is not None:
        if kode_sama(node.data["kode_buku"], kode):
            cetak_baris_riwayat(node.data)
        node = node.next
    print(GARIS)


