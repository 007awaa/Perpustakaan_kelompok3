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