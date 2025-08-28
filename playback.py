# playback.py

from collections import deque
import heapq

play_next_queue = deque()
party_queue = []
listening_history = []

def play_song(song):
    print(f"🎶 Now playing: {song['title']} by {song['artist']}")
    listening_history.append(song)

def queue_song(song):
    play_next_queue.append(song)

def upvote_party_song(song, votes):
    heapq.heappush(party_queue, (-votes, song))  # Max-heap

def play_from_queue():
    if play_next_queue:
        song = play_next_queue.popleft()
        play_song(song)
    elif party_queue:
        _, song = heapq.heappop(party_queue)
        play_song(song)
    else:
        print(" No songs in queue.")
