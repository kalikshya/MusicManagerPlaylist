# songlibrary.py

song_library = [
    {"title": "Hey Jude", "artist": "The Beatles"},
    {"title": "Come Together", "artist": "The Beatles"},
    {"title": "Blinding Lights", "artist": "The Weeknd"},
    {"title": "Save Your Tears", "artist": "The Weeknd"},
    {"title": "Young and Beautiful", "artist": "Lana Del Rey"},
    {"title": "Summertime Sadness", "artist": "Lana Del Rey"},
    {"title": "Love Story", "artist": "Taylor Swift"},
    {"title": "Cardigan", "artist": "Taylor Swift"},
    {"title": "Shape of You", "artist": "Ed Sheeran"},
    {"title": "Perfect", "artist": "Ed Sheeran"}
]

def filter_by_artist(artist_name):
    return [song for song in song_library if song["artist"].lower() == artist_name.lower()]
