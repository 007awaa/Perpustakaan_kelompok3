from datetime import datetime

class Node:
    """Satu node = satu catatan riwayat (data berupa dictionary)."""

    def __init__(self, data):
        self.data = data
        self.prev = None   
        self.next = None   

class DaftarRiwayat:
    """Doubly Linked List buatan sendiri, menyimpan head dan tail."""
 
    def __init__(self):
        self.head = None    # catatan paling lama
        self.tail = None    # catatan paling baru
        self.ukuran = 0     # jumlah catatan  

    def insert_akhir(self, data):
        """Tambah catatan di akhir rantai. O(1) karena memakai tail."""
        node_baru = Node(data)
        if self.tail is None:
            # rantai masih kosong: node baru jadi head sekaligus tail
            self.head = node_baru
            self.tail = node_baru
        else:
            # kenalkan node baru ke tetangganya dulu, baru tetangga kenal node baru
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru
        self.ukuran += 1

daftar_riwayat = DaftarRiwayat()

AKSI_VALID = ("TAMBAH", "PINJAM", "KEMBALI", "HAPUS", "UNDO", "PINJAM_ANTREAN")

def ringkasan_buku(buku):
    """Ringkasan 'genre; tahun terbit' untuk nilai_lama / nilai_baru."""
    return f"{buku['genre']}; {buku['tahun_terbit']}"

def catat_riwayat(aksi, kode_buku, judul, nilai_lama="-", nilai_baru="-", aksi_dibatalkan="-"):
    """Catat satu aksi sebagai node baru di akhir riwayat.
    Dipanggil HANYA setelah aksi berhasil. Catatan lama tidak pernah diubah atau dihapus."""
    if aksi not in AKSI_VALID:
        raise ValueError(f"Aksi riwayat tidak dikenal: {aksi}")
    if aksi == "UNDO" and aksi_dibatalkan not in AKSI_BISA_DIBATALKAN:
        raise ValueError("Catatan UNDO harus mengisi aksi_dibatalkan")

    catatan = {
        "no_urut": daftar_riwayat.ukuran + 1,   
        "aksi": aksi,
        "kode_buku": kode_buku,
        "judul": judul,                         
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aksi_dibatalkan": aksi_dibatalkan,     
    }

    daftar_riwayat.insert_akhir(catatan)
    print("Riwayat tercatat.")