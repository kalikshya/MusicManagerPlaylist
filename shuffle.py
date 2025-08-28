import random

def recursive_shuffle(songs, shuffled=None):
    if shuffled is None:
        shuffled = []
    if not songs:
        return shuffled
    index = random.randint(0, len(songs) - 1)
    shuffled.append(songs.pop(index))
    return recursive_shuffle(songs, shuffled)
