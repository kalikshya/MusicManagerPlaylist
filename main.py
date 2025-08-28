# main.py

from songlibrary import song_library, filter_by_artist
from shuffle import recursive_shuffle
from playlist import Playlist
from playback import queue_song, upvote_party_song, play_from_queue, listening_history, play_song

playlist = Playlist()

def show_menu():
    print("\n🎵 Music Playlist Manager")
    print("1. View All Songs")
    print("2. Filter Songs by Artist")
    print("3. Shuffle Songs")
    print("4. Add Songs to Playlist")
    print("5. Play Next / Previous")
    print("6. Add Song to Queue")
    print("7. Party Mode (Upvote Song)")
    print("8. Play from Queue")
    print("9. View Listening History")
    print("0. Exit")

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            for index, song in enumerate (song_library, start = 1):
                print(f"{index}. {song['title']} by {song['artist']}")

        elif choice == "2":
            artist = input("Enter artist name: ")
            results = filter_by_artist(artist)
            if results:
                for song in results:
                    print(f"{song['title']} by {song['artist']}")
            else:
                print(" No songs found for that artist.")

        elif choice == "3":
            shuffled = recursive_shuffle(song_library.copy())
            print(" Shuffled Songs:")
            for song in shuffled:
                print(f"{song['title']} by {song['artist']}")

        elif choice == "4":
            for song in song_library:
                playlist.add_song(song)
            print(" All songs added to playlist.")

        elif choice == "5":
            nav = input("Next or Previous (n/p)? ").lower()
            if nav == "n":
                play_from_queue()
                playlist.play_next()
                if playlist.current:
                    play_song(playlist.current.song)
            elif nav == "p":
                playlist.play_prev()
                if playlist.current:
                    play_song(playlist.current.song)

        elif choice == '6':
            title = input("Enter song title to queue:")
            song = next((s for s in song_library if s ["title"].lower() ==title.lower()), None)

            if song:
                queue_song(song)
                print(f"Queued {song["title"]} by {song["artist"]}")

            else:
                print("Song not found.")



        elif choice == "7":
            title = input("Enter song title to upvote: ")
            votes = int(input("Enter vote count: "))
            song = next((s for s in song_library if s["title"].lower() == title.lower()), None)
            if song:
                upvote_party_song(song, votes)
                print(" Song upvoted for party mode.")
            else:
                print(" Song not found.")

        elif choice == "8":
            play_from_queue()

        elif choice == "9":
            print(" Listening History:")
            if listening_history:
                for song in listening_history:
                    print(f"{song['title']} by {song['artist']}")
            else:
                print("No songs played yet.")

        elif choice == "0":
            print(" Goodbye!")
            break

        else:
            print(" Invalid choice!")

if __name__ == "__main__":
    main()

