 
def cari_by_kode(koleksi_buku, kode):
    """Cari satu buku berdasarkan kode (tidak case sensitive). Return dict atau None."""
    for buku in koleksi_buku:
        if buku["kode_buku"].lower() == kode.lower():
            return buku
    return None
 
 
def tambah_ke_koleksi(koleksi_buku, buku_baru):
    """Tambahkan buku di akhir koleksi."""
    koleksi_buku.append(buku_baru)
 
 
def hapus_dari_koleksi(koleksi_buku, buku):
    """Keluarkan buku dari koleksi. Return indeks buku SEBELUM dikeluarkan (untuk Undo)."""
    for indeks in range(len(koleksi_buku)):
        if koleksi_buku[indeks] is buku:
            koleksi_buku.pop(indeks)
            return indeks
    return -1
 
 
def sisipkan_ke_koleksi(koleksi_buku, buku, posisi):
    """Sisipkan buku kembali di posisi semula."""
    koleksi_buku.insert(posisi, buku)
 
 
def ubah_status(buku, status_baru):
    """Ubah status satu buku."""
    buku["status"] = status_baru
