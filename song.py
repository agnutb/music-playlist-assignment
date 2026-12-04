class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration, int) or isinstance(duration,bool) or duration <= 0:
            raise ValueError("duration must be a positive integer")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

class SingleNode:
    def __init__(self,song, next=None):
        self.song = song
        self.next = next
        

class DoubleNode:
    def __init__(self,song, next=None, prev=None):
        self.song = song
        self.next = next
        self.prev = prev


class SinglyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            return None
        if self.current is self.tail:
            return self.current.song
        self.current = self.current.next
        return self.current.song 

    def total_duration(self):
        total = 0
        node = self.head
        while node:
            total = total + node.song.duration
            node = node.next
        return total

    def add_song(self,song):
        node = self.head
        while node:
            if node.song.song_id == song.song_id:
                return False
            node = node.next

        new = SingleNode(song)
        if self.size == 0:
            self.head = new
            self.tail = new
            self.current = new
        else:
            self.tail.next = new
            self.tail = new
        self.size += 1
        return True


    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        node = self.head
        i = 1
        while node:
            print(i, node.song.title, "-", node.song.artist)
            node = node.next
            i +=1

    def search_song(self,title):
        results = []
        node = self.head 
        while node:
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
        return results

    def reverse_playlist(self):
        if self.size < 2:
            return
        prev = None
        current = self.head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head, self.tail = self.tail, self.head

    def insert_song(self,position,song):
        if position < 0 or position > self.size:
            return False
        node = self.head
        while node:
            if node.song.song_id == song.song_id:
                return False
            node = node.next
        new = SingleNode(song)
        if position == 0:
            new.next = self.head
            self.head = new
            if self.size == 0:
                self.tail = new
                self.current = new
        else:
            prev_node = self.head
            for _ in range(position - 1):
                prev_node = prev_node.next
            new.next = prev_node.next
            prev_node.next = new
            if new.next is None:
                self.tail = new
        self.size += 1
        return True
    
    def remove_song(self,song_id):
        prev = None
        current = self.head 
        while current:
            if current.song.song_id == song_id:
                break
            prev = current
            current = current.next
        if current is None:
            return False
        if prev is None:
            self.head = current.next
        else:
            prev.next = current.next
        if current is self.tail:
            self.tail = prev
        if current is self.current:
            if self.size == 1:
                self.current = None
            elif current.next:
                self.current = current.next
            else:
                self.current = prev
        self.size -= 1
        return True
        
class DoublyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            return None
        if self.current is self.tail:
            return self.current.song
        self.current = self.current.next
        return self.current.song 

    def total_duration(self):
        total = 0
        node = self.head
        while node:
            total = total + node.song.duration
            node = node.next
        return total

    def add_song(self,song):
        node = self.head
        while node:
            if node.song.song_id == song.song_id:
                return False
            node = node.next

        new = DoubleNode(song)
        if self.size == 0:
            self.head = new
            self.tail = new
            self.current = new
        else:
            new.prev = self.tail
            self.tail.next = new
            self.tail = new
        self.size += 1
        return True


    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        node = self.head
        i = 1
        while node:
            print(i, node.song.title, "-", node.song.artist)
            node = node.next
            i +=1

    def search_song(self,title):
        results = []
        node = self.head 
        while node:
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
        return results

    def reverse_playlist(self):
        if self.size < 2:
            return
        current = self.head
        while current:
            current.prev, current.next = current.next, current.prev
            current = current.prev
        self.head, self.tail = self.tail, self.head

    def insert_song(self,position,song):
        if position < 0 or position > self.size:
            return False
        node = self.head
        while node:
            if node.song.song_id == song.song_id:
                return False
            node = node.next
        new = DoubleNode(song)
        if position == 0:
            new.next = self.head
            if self.head:
                self.head.prev = new
            self.head = new
            if self.size == 0:
                self.tail = new
                self.current = new
        else:
            prev_node = self.head
            for _ in range(position - 1):
                prev_node = prev_node.next
            new.next = prev_node.next
            new.prev = prev_node
            if prev_node.next:
                prev_node.next.prev = new
            else:
                self.tail = new
            prev_node.next = new
        self.size += 1
        return True
    
    def remove_song(self,song_id):
        prev = None
        current = self.head 
        while current:
            if current.song.song_id == song_id:
                break
            prev = current
            current = current.next
        if current is None:
            return False
        if prev is None:
            self.head = current.next
            if self.head:
                self.head.prev = None
        else:
            prev.next = current.next
            if current.next:
                current.next.prev = prev
        if current is self.tail:
            self.tail = prev
        if current is self.current:
            if self.size == 1:
                self.current = None
            elif current.next:
                self.current = current.next
            else:
                self.current = prev
        self.size -= 1
        return True

    def previous_song(self):
        if self.current is None:
            return None
        if self.current is self.head:
            return self.current.song
        self.current = self.current.prev
        return self.current.song


class CircularPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            return None
        self.current = self.current.next
        return self.current.song 

    def total_duration(self):
        if self.head is None:
            return 0
        total = 0
        node = self.head
        for _ in range(self.size):
            total = total + node.song.duration
            node = node.next
        return total

    def add_song(self,song):
        if self.head is not None:
            node = self.head
            for _ in range(self.size):
                if node.song.song_id == song.song_id:
                    return False
                node = node.next

        new = SingleNode(song)
        if self.size == 0:
            new.next = new
            self.head = new
            self.tail = new
            self.current = new
        else:
            self.tail.next = new
            self.tail = new
            self.tail.next = self.head
        self.size += 1
        return True


    def display_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return
        node = self.head
        for i in range(1,self.size + 1):
            print(i, node.song.title, "-", node.song.artist)
            node = node.next
        

    def search_song(self,title):
        results = []
        if self.head is None:
            return results
        node = self.head
        for _ in range(self.size):
            if node.song.title.lower() == title.lower():
                results.append(node.song)
            node = node.next
        return results

    def reverse_playlist(self):
        if self.size < 2:
            return
        old_head = self.head
        prev = None
        current = self.head
        while True:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
            if current is old_head:
                break
        self.tail = old_head
        self.head = prev
        old_head.next = prev

    def insert_song(self,position,song):
        if position < 0 or position > self.size:
            return False
        if self.head is not None:
            node = self.head
            for _ in range(self.size):
                if node.song.song_id == song.song_id:
                    return False
                node = node.next
            
        new = SingleNode(song)
        if self.size == 0:
            new.next = new
            self.head = new
            self.tail = new
            self.current = new
        elif position == 0:
            new.next = self.head
            self.head = new
            self.tail.next = self.head
        elif position == self.size:
            self.tail.next = new
            new.next = self.head
            self.tail = new
        else:
            prev_node = self.head
            for _ in range(position - 1):
                prev_node = prev_node.next
            new.next = prev_node.next
            prev_node.next = new       
        self.size += 1
        return True
    
    def remove_song(self, song_id):
        if self.head is None:
            return False
        prev = self.tail
        current = self.head
        found = False
        for _ in range(self.size):
            if current.song.song_id == song_id:
                found = True
                break
            prev = current
            current = current.next
        if not found:
            return False
        if self.size == 1:
            self.head = None
            self.tail = None
            self.current = None
            self.size = 0
            return True
        if current is self.head:
            self.head = current.next
            self.tail.next = self.head
        else:
            prev.next = current.next
            if current is self.tail:
                self.tail = prev
        if current is self.current:
            self.current = current.next
        self.size -= 1
        return True 


if __name__ == "__main__":
    a = Song(1, "A", "Artist1", "Album1", 180)
    b = Song(2, "B", "Artist2", "Album2", 240)
    c = Song(3, "C", "Artist3", "Album3", 200)
    print("=== Singly Playlist ===")
    sp = SinglyPlaylist()
    sp.add_song(a)
    sp.add_song(b)
    sp.add_song(c)
    sp.display_playlist()
    print("Duration:", sp.total_duration())
    print("Current:", sp.current_song().title)
    print("Next:", sp.next_song().title)
    sp.remove_song(2)
    print("After deleting B:")
    sp.display_playlist()
    sp.reverse_playlist()
    print("After reverse:")
    sp.display_playlist()

