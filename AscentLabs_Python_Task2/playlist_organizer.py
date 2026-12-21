import random

FILE_NAME = "playlist.txt"


def load_playlist():
    try:
        with open(FILE_NAME, "r") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_playlist(songs):
    with open(FILE_NAME, "w") as file:
        for song in songs:
            file.write(song + "\n")


def show_playlist(songs):
    if not songs:
        print("The playlist is empty.")
        return

    print("\nYour playlist:")
    for number, song in enumerate(songs, start=1):
        print(f"{number}. {song}")


songs = load_playlist()
print("Playlist Organizer")
print(f"Loaded {len(songs)} song(s).")

while True:
    print("\n1. Show playlist")
    print("2. Add song")
    print("3. Remove song")
    print("4. Shuffle playlist")
    print("5. Sort alphabetically")
    print("6. Find longest title")
    print("7. Save and exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        show_playlist(songs)

    elif choice == "2":
        song = input("Enter song title: ").strip()
        if song == "":
            print("Song title cannot be empty.")
        elif song in songs:
            print("That song is already in the playlist.")
        else:
            songs.append(song)
            print("Song added.")

    elif choice == "3":
        song = input("Enter the title to remove: ").strip()
        if song in songs:
            songs.remove(song)
            print("Song removed.")
        else:
            print("Song was not found.")

    elif choice == "4":
        random.shuffle(songs)
        print("Playlist shuffled.")
        show_playlist(songs)

    elif choice == "5":
        songs.sort(key=str.lower)
        print("Playlist sorted.")
        show_playlist(songs)

    elif choice == "6":
        if songs:
            longest_song = max(songs, key=len)
            print("Longest title:", longest_song)
            print("Number of characters:", len(longest_song))
        else:
            print("The playlist is empty.")

    elif choice == "7":
        save_playlist(songs)
        print("Playlist saved. Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 7.")
