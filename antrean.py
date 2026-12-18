from collections import deque
 
from buku import input_wajib
from inti import cari_by_kode, ubah_status
from riwayat import catat_riwayat
from undo import kosongkan_undo
 
 
# ---------- Q1: class Queue (FIFO) ----------
 
class Queue:
    """Queue buatan sendiri. Elemen paling kiri di deque = front (paling lama menunggu)."""
 
    def __init__(self):
        self._data = deque()
 
    def enqueue(self, item):
        self._data.append(item)
 
    def dequeue(self):
        """Keluarkan elemen terdepan. Return None jika kosong (tidak crash)."""
        if self.is_empty():
            return None
        return self._data.popleft()
 
    def front(self):
        """Lihat elemen terdepan tanpa mengeluarkannya. Return None jika kosong."""
        if self.is_empty():
            return None
        return self._data[0]
 
    def is_empty(self):
        return len(self._data) == 0
 
    def size(self):
        return len(self._data)
 
    def to_list(self):
        """Salinan isi antrean dari depan ke belakang. Hanya untuk tampilan."""
        return list(self._data)
 
 
# Penampung antrean per buku: kunci = kode_buku, nilai = objek Queue
antrean_pemesanan = {}
 
# Nomor pemesanan terakhir untuk seluruh sistem (naik hanya jika pemesan berhasil masuk)
nomor_pesan_terakhir = 0
 
 
# ---------- Q1: fungsi bantu (dipakai F4, F6, Q3, Q4) ----------
 
def jumlah_pemesan(kode_buku):
    """Jumlah pemesan yang sedang mengantre untuk satu buku."""
    if kode_buku not in antrean_pemesanan:
        return 0
    return antrean_pemesanan[kode_buku].size()
 
 
def bisa_dipinjam_langsung(buku):
    """Buku bisa dipinjam langsung jika berstatus Tersedia DAN tidak punya pemesan."""
    return buku["status"] == "Tersedia" and jumlah_pemesan(buku["kode_buku"]) == 0

# ---------- Q3: Pesan Buku (Masuk Antrean) ----------
 
def pesan_buku(koleksi_buku):
    global nomor_pesan_terakhir
    print("\n--- PESAN BUKU (MASUK ANTREAN) ---")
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
 
    # buku yang bisa dipinjam langsung tidak perlu antre
    if bisa_dipinjam_langsung(buku):
        print(f"\nBuku '{buku['judul']}' tersedia dan tidak ada antrean. "
              "Gunakan menu Update status untuk meminjam.")
        return
 
    nama = input_wajib("Nama pemesan: ")
    if nama is None:
        return
 
    kode_buku = buku["kode_buku"]
    if kode_buku not in antrean_pemesanan:
        antrean_pemesanan[kode_buku] = Queue()   # antrean dibuat saat pemesan pertama masuk
 
    nomor_pesan_terakhir += 1
    antrean_pemesanan[kode_buku].enqueue({"no_pesan": nomor_pesan_terakhir, "nama_pemesan": nama})
    posisi = antrean_pemesanan[kode_buku].size()
    print(f"\nPemesan {nama} masuk antrean buku '{buku['judul']}' "
          f"(no. pesan {nomor_pesan_terakhir}, posisi {posisi}).")
 
    # Q5: antrean berubah, jadi stack undo dikosongkan (tidak direkam sebagai entri undo)
    kosongkan_undo()

    # ---------- Q4: Layani Pemesan (Pinjamkan dari Antrean) ----------
 
def minta_pilihan_layani():
    """Minta pilihan y / t / n sampai valid."""
    while True:
        pilihan = input("Pilihan (y = pinjamkan, t = pemesan tidak jadi, n = kembali): ").strip().lower()
        if pilihan in ("y", "t", "n"):
            return pilihan
        print("  [!] Ketik 'y', 't', atau 'n'.")
 
 
def layani_pemesan(koleksi_buku):
    print("\n--- LAYANI PEMESAN ---")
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
 
    # periksa antrean dan status SEBELUM front() dan dequeue()
    if jumlah_pemesan(buku["kode_buku"]) == 0:
        print(f"\nTidak ada pemesan untuk buku '{buku['judul']}'.")
        return
    if buku["status"] != "Tersedia":
        print(f"\nBuku '{buku['judul']}' masih berstatus Dipinjam. "
              "Pemesan baru bisa dilayani setelah buku dikembalikan.")
        return
 
    antrean = antrean_pemesanan[buku["kode_buku"]]
    pemesan = antrean.front()   # hanya melihat, belum mengeluarkan
    print(f"\nPemesan terdepan: no. pesan {pemesan['no_pesan']}, nama {pemesan['nama_pemesan']}")
    pilihan = minta_pilihan_layani()
 
    if pilihan == "y":
        antrean.dequeue()
        ubah_status(buku, "Dipinjam")   # fungsi inti, bukan F4 (tidak merekam undo)
        print(f"Buku '{buku['judul']}' dipinjamkan kepada {pemesan['nama_pemesan']} "
              f"(no. pesan {pemesan['no_pesan']}). Status diubah: Tersedia menjadi Dipinjam.")
        catat_riwayat("PINJAM_ANTREAN", buku["kode_buku"], buku["judul"], "Tersedia", "Dipinjam")
        kosongkan_undo()   # Q5: antrean berubah, stack undo dikosongkan
    elif pilihan == "t":
        antrean.dequeue()   # hanya mengeluarkan pemesan; status, riwayat, dan stack undo tidak berubah
        print(f"Pemesan {pemesan['nama_pemesan']} dikeluarkan dari antrean (tidak jadi).")
    else:
        print(f"Proses dibatalkan. Pemesan {pemesan['nama_pemesan']} tetap berada di urutan terdepan.")

# ---------- Q6: Lihat Antrean Pemesanan ----------
 
def lihat_antrean(koleksi_buku):
    print("\n--- ANTREAN PEMESANAN ---")
    ada_antrean = False
 
    for kode_buku, antrean in antrean_pemesanan.items():
        if antrean.is_empty():
            continue   # buku dengan antrean kosong tidak ditampilkan
        ada_antrean = True
        buku = cari_by_kode(koleksi_buku, kode_buku)
        judul = buku["judul"] if buku is not None else "(buku tidak ditemukan)"
        status = buku["status"] if buku is not None else "-"
 
        print(f"\nBuku: '{judul}' ({kode_buku}, status {status}, menunggu {antrean.size()})")
        print("-" * 50)
        print(f"{'Posisi':<8}{'No. Pesan':<12}{'Nama Pemesan':<30}")
        print("-" * 50)
        for posisi, pemesan in enumerate(antrean.to_list(), start=1):
            print(f"{posisi:<8}{pemesan['no_pesan']:<12}{pemesan['nama_pemesan']:<30}")
        print("-" * 50)
        print(f"Berikutnya: {antrean.front()['nama_pemesan']}.")
 
    if not ada_antrean:
        print("Belum ada antrean pemesanan.")
