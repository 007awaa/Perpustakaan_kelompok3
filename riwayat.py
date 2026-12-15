# riwayat.py
# Isi     : Tahap 2 - riwayat buku memakai Doubly Linked List dengan pointer tail
# Catatan : file ini tidak meng-import file lain (arah import satu arah).

from datetime import datetime

# Aksi yang boleh dicatat. UNDO dan PINJAM_ANTREAN ditambahkan di tahap berikutnya.
AKSI_VALID = ("TAMBAH", "PINJAM", "KEMBALI", "HAPUS")


class Node:
    """Satu node = satu catatan riwayat (data berupa dictionary)."""

    def __init__(self, data):
        self.data = data
        self.prev = None   # catatan sebelumnya (lebih lama)
        self.next = None   # catatan sesudahnya (lebih baru)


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


# Satu objek riwayat untuk seluruh program (disimpan di memori)
daftar_riwayat = DaftarRiwayat()


def ringkasan_buku(buku):
    """Ringkasan 'genre; tahun terbit' untuk nilai_lama / nilai_baru."""
    return f"{buku['genre']}; {buku['tahun_terbit']}"


def catat_riwayat(aksi, kode_buku, judul, nilai_lama="-", nilai_baru="-"):
    """Catat satu aksi sebagai node baru di akhir riwayat.
    Dipanggil HANYA setelah aksi berhasil. Catatan lama tidak pernah diubah atau dihapus."""
    if aksi not in AKSI_VALID:
        raise ValueError(f"Aksi riwayat tidak dikenal: {aksi}")

    catatan = {
        "no_urut": daftar_riwayat.ukuran + 1,   # naik otomatis, riwayat tidak pernah dihapus
        "aksi": aksi,
        "kode_buku": kode_buku,
        "judul": judul,                          # disimpan agar riwayat terbaca walau buku sudah dihapus
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    daftar_riwayat.insert_akhir(catatan)
    print("Riwayat tercatat.")