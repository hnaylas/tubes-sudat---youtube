class Node:
    def __init__(self, video):
        self.video = video
        self.prev = None
        self.next = None


class Playlist:
    """Doubly Linked List untuk playlist."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None  # video yang sedang dipilih
        self.size = 0

    def _find_node(self, id):
        node = self.head
        while node:
            if node.video.id == id:
                return node
            node = node.next
        return None

    def _unlink(self, node):
        """Melepas node dari rantai."""
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None
        self.size -= 1

    def _insert_at(self, node, posisi):
        """Memasang node pada posisi (mulai dari 1)."""
        target = self.head
        for _ in range(posisi - 1):
            if target is None:
                break
            target = target.next

        if target is None:  
            node.prev = self.tail
            if self.tail:
                self.tail.next = node
            else:
                self.head = node
            self.tail = node
        else:  
            node.prev = target.prev
            node.next = target
            if target.prev:
                target.prev.next = node
            else:
                self.head = node
            target.prev = node
        self.size += 1

    def add_video(self, video):
        if self._find_node(video.id):
            return False  
        node = Node(video)
        self._insert_at(node, self.size + 1)
        if self.current is None:
            self.current = node
        return True

    def delete_video(self, id):
        node = self._find_node(id)
        if node is None:
            return False
        if node == self.current:
            self.current = node.next or node.prev
        self._unlink(node)
        return True

    def display_playlist(self):
        if self.head is None:
            print("Playlist kosong.")
            return
        node, nomor = self.head, 1
        while node:
            tanda = "  <-- sekarang" if node == self.current else ""
            print(f"{nomor}. {node.video}{tanda}")
            node = node.next
            nomor += 1

    def next_video(self):
        if self.current is None or self.current.next is None:
            return None
        self.current = self.current.next
        return self.current.video

    def previous_video(self):
        if self.current is None or self.current.prev is None:
            return None
        self.current = self.current.prev
        return self.current.video

    def current_video(self):
        return self.current.video if self.current else None

    def move_video(self, id, posisi_baru):
        node = self._find_node(id)
        if node is None or not 1 <= posisi_baru <= self.size:
            return False
        self._unlink(node)
        self._insert_at(node, posisi_baru)
        return True