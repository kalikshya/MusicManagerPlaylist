# playlist.py

class SongNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add_song(self, song):
        new_node = SongNode(song)
        if not self.head:
            self.head = self.tail = self.current = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def play_next(self):
        if self.current and self.current.next:
            self.current = self.current.next
            print(f" Next: {self.current.song['title']}")
        else:
            print(" End of playlist.")

    def play_prev(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            print(f" Previous: {self.current.song['title']}")
        else:
            print(" Start of playlist.")
