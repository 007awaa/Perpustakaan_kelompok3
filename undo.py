from inti import cari_by_kode, hapus_dari_koleksi, sisipkan_ke_koleksi, ubah_status
from riwayat import catat_riwayat, ringkasan_buku
 
 
# ---------- U1: class Stack (LIFO) ----------

class Stack:
    """Stack buatan sendiri. Elemen terakhir di list = top (aksi paling baru)."""
 
    def __init__(self):
        self._data = []
 
    def push(self, item):
        self._data.append(item)
 
    def pop(self):
        """Ambil elemen teratas. Return None jika kosong (tidak crash)."""
        if self.is_empty():
            return None
        return self._data.pop()
 
    def peek(self):
        """Lihat elemen teratas tanpa mengeluarkannya. Return None jika kosong."""
        if self.is_empty():
            return None
        return self._data[-1]
 
    def is_empty(self):
        return len(self._data) == 0
 
    def size(self):
        return len(self._data)

    def clear(self):
        """Kosongkan stack."""
        self._data = []


# Membuat objek stack untuk menyimpan riwayat Undo
stack_undo = Stack()


 # ---------- U2: Rekam Aksi Otomatis ----------
 
def rekam_undo(aksi, kode_buku, data_pulih, posisi=None):
    """Taruh satu entri ke stack undo. Dipanggil HANYA setelah aksi berhasil.
    data_pulih: "-" (TAMBAH), status lama (PINJAM/KEMBALI), atau salinan dict buku (HAPUS)."""
    entri = {"aksi": aksi, "kode_buku": kode_buku, "data_pulih": data_pulih}
    if posisi is not None:
        entri["posisi"] = posisi
    stack_undo.push(entri)
 
 
def kosongkan_undo():
    """Kosongkan stack undo (dipanggil saat antrean pemesanan berubah, Tahap 4)."""
    stack_undo.clear()


# ---------- U3 dan U4: Undo Aksi Terakhir ----------
 
def undo_terakhir(koleksi_buku):
    print("\n--- UNDO AKSI TERAKHIR ---")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
 
    entri = stack_undo.pop()
    aksi = entri["aksi"]
    kode = entri["kode_buku"]
 
    if aksi == "HAPUS":
        # sisipkan salinan buku kembali di posisi semula
        buku = entri["data_pulih"]
        sisipkan_ke_koleksi(koleksi_buku, buku, entri["posisi"])
        print(f"Undo berhasil: buku '{buku['judul']}' dikembalikan ke koleksi.")
        catat_riwayat("UNDO", kode, buku["judul"], "-", ringkasan_buku(buku), "HAPUS")
        return
 
    buku = cari_by_kode(koleksi_buku, kode)
    if buku is None:
        print(f"Undo gagal: buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return
    judul = buku["judul"]
 
    if aksi == "TAMBAH":
        ringkasan = ringkasan_buku(buku)
        hapus_dari_koleksi(koleksi_buku, buku)
        print(f"Undo berhasil: penambahan buku '{judul}' dibatalkan.")
        catat_riwayat("UNDO", kode, judul, ringkasan, "-", "TAMBAH")
    elif aksi == "PINJAM":
        ubah_status(buku, entri["data_pulih"])
        print(f"Undo berhasil: peminjaman buku '{judul}' dibatalkan. "
              "Status dikembalikan dari Dipinjam menjadi Tersedia.")
        catat_riwayat("UNDO", kode, judul, "Dipinjam", "Tersedia", "PINJAM")
    elif aksi == "KEMBALI":
        ubah_status(buku, entri["data_pulih"])
        print(f"Undo berhasil: pengembalian buku '{judul}' dibatalkan. "
              "Status dikembalikan dari Tersedia menjadi Dipinjam.")
        catat_riwayat("UNDO", kode, judul, "Tersedia", "Dipinjam", "KEMBALI")

        # ---------- U5: Lihat Aksi Terakhir ----------
 
def lihat_aksi_terakhir():
    print("\n--- LIHAT AKSI TERAKHIR ---")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return
 
    entri = stack_undo.peek()
    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    if entri["aksi"] in ("PINJAM", "KEMBALI"):
        print(f"Aksi terakhir: {entri['aksi']} buku {entri['kode_buku']} (status lama: {entri['data_pulih']})")
    else:
        print(f"Aksi terakhir: {entri['aksi']} buku {entri['kode_buku']}")

stack_undo = Stack()