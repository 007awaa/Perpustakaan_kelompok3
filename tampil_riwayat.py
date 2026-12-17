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
 
 
def label_aksi(catatan):
    """Aksi UNDO ditampilkan bersama aksi yang dibatalkan, contoh: UNDO (HAPUS)."""
    if catatan["aksi"] == "UNDO":
        return f"UNDO ({catatan['aksi_dibatalkan']})"
    return catatan["aksi"]
 
 
def cetak_baris_riwayat(catatan):

    print(f"{catatan['no_urut']:<4}"
          f"{catatan['waktu']:<20}"
          f"{label_aksi(catatan):<16}"
          f"{potong_teks(catatan['kode_buku'], 7):<8}"
          f"{potong_teks(catatan['judul'], 21):<22}"
          f"{potong_teks(catatan['nilai_lama'], 19):<20}"
          f"{potong_teks(catatan['nilai_baru'], 19):<20}")
 
 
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
    jumlah_undo = jumlah_pinjam_antrean = 0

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
        elif aksi == "UNDO":
            jumlah_undo += 1
        elif aksi == "PINJAM_ANTREAN":
            jumlah_pinjam_antrean += 1

        node = node.next
    print(GARIS)
    print(f"Ringkasan: TAMBAH {jumlah_tambah} | PINJAM {jumlah_pinjam} | KEMBALI {jumlah_kembali} | "
          f"HAPUS {jumlah_hapus} | UNDO {jumlah_undo} | PINJAM_ANTREAN {jumlah_pinjam_antrean} | "
          f"Total {daftar_riwayat.ukuran}")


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

# ---------- R4: Riwayat Terbaru Lebih Dulu ----------
 
def minta_jumlah_terbaru():
    """Minta N sampai valid (angka bulat > 0). Return None jika petugas mengetik 'batal'."""
    while True:
        isi = input_wajib("Jumlah riwayat yang ditampilkan (N): ")
        if isi is None:
            return None
        if not isi.isdecimal() or int(isi) <= 0:
            print("  [!] N harus berupa angka bulat lebih dari 0.")
            continue
        return int(isi)
 
 
def tampil_riwayat_terbaru():
    print("\n--- RIWAYAT TERBARU ---")
    if daftar_riwayat.tail is None:
        print("Belum ada riwayat.")
        return
 
    n = minta_jumlah_terbaru()
    if n is None:
        return
 
    # jika N melebihi jumlah catatan, tampilkan semuanya tanpa error
    jumlah = min(n, daftar_riwayat.ukuran)
    print(f"\nMenampilkan {jumlah} riwayat terbaru.")
    cetak_header_tabel()
    # mulai langsung dari tail lalu mundur lewat prev (tidak perlu berjalan dari head)
    node = daftar_riwayat.tail
    for _ in range(jumlah):
        cetak_baris_riwayat(node.data)
        node = node.prev
    print(GARIS)

