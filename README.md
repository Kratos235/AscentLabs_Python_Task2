# Playlist Organizer

This program manages a small playlist from the terminal. Songs can be added, removed, shuffled and sorted. It can also find the longest song title.

## Features

- Show the current playlist.
- Add a song (blank titles and duplicates are not added).
- Remove a song, with a message if it is not in the list.
- Shuffle the playlist.
- Sort songs alphabetically.
- Find the longest song title.
- Save the playlist in `playlist.txt` and load it the next time the program starts.

## How to run

Python 3 is required. No extra packages are needed.

```bash
python playlist_organizer.py
```
The `playlist.txt` file is created when you choose **Save and exit**.

## Sample output

```text
Playlist Organizer
Loaded 0 song(s).

1. Show playlist
2. Add song
3. Remove song
4. Shuffle playlist
5. Sort alphabetically
6. Find longest title
7. Save and exit
Choose an option: 2
Enter song title: Yellow
Song added.

Choose an option: 2
Enter song title: Bohemian Rhapsody
Song added.

Choose an option: 2
Enter song title: Viva La Vida
Song added.

Choose an option: 3
Enter the title to remove: Believer
Song was not found.

Choose an option: 5
Playlist sorted.

Your playlist:
1. Bohemian Rhapsody
2. Viva La Vida
3. Yellow

Choose an option: 6
Longest title: Bohemian Rhapsody
Number of characters: 18

Choose an option: 7
Playlist saved. Goodbye!
```

## Files

- `playlist_organizer.py` - program code.
- `playlist.txt` - created automatically to store the playlist.

## Small note

The playlist is saved in the same folder as the Python file. If the file does not exist yet, the program starts with an empty playlist.
