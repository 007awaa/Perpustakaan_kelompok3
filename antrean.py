from collections import deque
 
 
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
