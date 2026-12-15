# riwayat.py
# Isi     : Tahap 2 - riwayat buku memakai Singly Linked List (Minggu 9)
# Catatan : file ini tidak meng-import file lain (arah import satu arah).

from datetime import datetime


class Node:
    """Satu node = satu catatan riwayat (data berupa dictionary)."""

    def __init__(self, data):
        self.data = data
        self.next = None   # catatan sesudahnya (lebih baru)


class DaftarRiwayat:
    """Singly Linked List buatan sendiri, hanya menyimpan head."""

    def __init__(self):
        self.head = None    # catatan paling lama
        self.ukuran = 0     # jumlah catatan

    def insert_akhir(self, data):
        """Tambah catatan di akhir rantai. Harus berjalan dari head sampai ujung: O(n)."""
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
        else:
            saat_ini = self.head
            while saat_ini.next is not None:
                saat_ini = saat_ini.next
            saat_ini.next = node_baru
        self.ukuran += 1


# Satu objek riwayat untuk seluruh program (disimpan di memori)
daftar_riwayat = DaftarRiwayat()