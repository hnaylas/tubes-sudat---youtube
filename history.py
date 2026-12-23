class Node:
    def __init__(self, video):
        self.video = video
        self.prev = None
        self.next = None


class WatchHistory:
    """Doubly Linked List untuk Watch History dan Watch Later."""
    def __init__(self):
        # Linked List Watch History
        self.history_head = None
        self.history_tail = None
        self.current_history = None
        self.history_size = 0

        # Linked List Watch Later
        self.later_head = None
        self.later_tail = None
        self.later_size = 0

    # WATCH HISTORY
    def add_history(self, video):
        """Menambahkan video yang sudah ditonton."""
        node = Node(video)

        if self.history_head is None:
            self.history_head = node
            self.history_tail = node
        else:
            node.prev = self.history_tail
            self.history_tail.next = node
            self.history_tail = node

        self.current_history = node
        self.history_size += 1

    def display_history(self):
        """Menampilkan semua riwayat tontonan."""
        if self.history_head is None:
            print("Riwayat tontonan kosong.")
            return

        node = self.history_head
        nomor = 1

        print("\n=== WATCH HISTORY ===")
        while node:
            tanda = " <-- sekarang" if node == self.current_history else ""
            print(f"{nomor}. {node.video}{tanda}")
            node = node.next
            nomor += 1

    def delete_history(self, id):
        """Menghapus semua riwayat dengan ID video tertentu."""
        node = self.history_head
        ditemukan = False

        while node:
            berikutnya = node.next

            if node.video.id == id:
                ditemukan = True
                if node == self.current_history:
                    self.current_history = node.prev or node.next
                if node.prev:
                    node.prev.next = node.next
                else:
                    self.history_head = node.next
                if node.next:
                    node.next.prev = node.prev
                else:
                    self.history_tail = node.prev

                node.prev = None
                node.next = None
                self.history_size -= 1
            node = berikutnya

        if ditemukan:
            if self.history_head is None:
                self.current_history = None
            print("Riwayat berhasil dihapus.")
        else:
            print("Video tidak ditemukan dalam riwayat.")
        return ditemukan

    def next_history(self):
        """Berpindah ke riwayat yang lebih baru."""
        if self.current_history is None:
            return None
        if self.current_history.next is None:
            return None
        self.current_history = self.current_history.next
        return self.current_history.video

    def previous_history(self):
        """Berpindah ke riwayat yang lebih lama."""
        if self.current_history is None:
            return None
        if self.current_history.prev is None:
            return None
        self.current_history = self.current_history.prev
        return self.current_history.video

    # WATCH LATER

    def add_watch_later(self, video):
        """Menambahkan video ke daftar Watch Later."""
        node_sekarang = self.later_head

        while node_sekarang:
            if node_sekarang.video.id == video.id:
                print("Video sudah ada di Watch Later.")
                return False
            node_sekarang = node_sekarang.next

        node = Node(video)

        if self.later_head is None:
            self.later_head = node
            self.later_tail = node
        else:
            node.prev = self.later_tail
            self.later_tail.next = node
            self.later_tail = node

        self.later_size += 1
        print("Video berhasil ditambahkan ke Watch Later.")
        return True

    def display_watch_later(self):
        """Menampilkan daftar Watch Later."""
        if self.later_head is None:
            print("Daftar Watch Later kosong.")
            return

        node = self.later_head
        nomor = 1

        print("\n=== WATCH LATER ===")
        while node:
            print(f"{nomor}. {node.video}")
            node = node.next
            nomor += 1

    def delete_watch_later(self, id):
        """Menghapus video dari Watch Later."""
        node = self.later_head

        while node:
            if node.video.id == id:
                if node.prev:
                    node.prev.next = node.next
                else:
                    self.later_head = node.next

                if node.next:
                    node.next.prev = node.prev
                else:
                    self.later_tail = node.prev

                node.prev = None
                node.next = None
                self.later_size -= 1

                print("Video berhasil dihapus dari Watch Later.")
                return True

            node = node.next

        print("Video tidak ditemukan di Watch Later.")
        return False