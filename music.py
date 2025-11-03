class MusicPlaylistIterator:
    """
    An iterator that manages a music playlist, allowing movement between 
    next/previous songs and looping back to the start when the end is reached.
    """
    def __init__(self, songs):
        """Initializes the playlist and the current song index."""
        if not songs:
            raise ValueError("Playlist cannot be empty.")
        self.songs = songs
        self.current_index = 0
        self.total_songs = len(songs)
        print(f"Playlist created with {self.total_songs} songs.")

    def __iter__(self):
        """Returns the iterator object itself."""
        return self

    def __next__(self):
        """
        Implements playing the next song, cycling to the start if the end is reached.
        """
        if not self.songs:
            raise StopIteration
            
        # 1. Get the current song
        current_song = self.songs[self.current_index]
        
        # 2. Advance the index for the *next* call
        # Use the modulo operator (%) to elegantly wrap around to the start (0)
        self.current_index = (self.current_index + 1) % self.total_songs
        
        # 3. Return the song that was *just* played
        return f"▶️ Now playing: {current_song}"

    def previous(self):
        """
        Moves the current song pointer backward and returns the previous song.
        Cycles to the end of the list if currently at the first song (index 0).
        """
        if not self.songs:
            return "Playlist is empty."
            
        # Move the index back by one.
        # Python's modulo handles negative numbers correctly for circular lists:
        # e.g., (-1) % 5 = 4
        self.current_index = (self.current_index - 1) % self.total_songs
        
        previous_song = self.songs[self.current_index]
        return f"⏮️ Back to: {previous_song}"

# ====================================================================
# Example Usage and Testing
# ====================================================================

# 1. Create the playlist
my_songs = ["Song A (Intro)", "Song B", "Song C", "Song D (Closer)"]
playlist = MusicPlaylistIterator(my_songs)

print("\n--- 1. Testing Next Song (__next__) and Looping ---")

# The first call to next() plays the song at index 0 and advances the index to 1.
print(next(playlist)) # Plays Song A (Index is now 1)
print(next(playlist)) # Plays Song B (Index is now 2)
print(next(playlist)) # Plays Song C (Index is now 3)
print(next(playlist)) # Plays Song D (Index is now 0)

# Test the loop back functionality
print("--- Loop back check ---")
print(next(playlist)) # Plays Song A again (Index is now 1)


print("\n--- 2. Testing Previous Song (previous) ---")

# Current song index is 1 (Song B).
print(playlist.previous()) # Index moves from 1 to 0. Output: Song A
print(playlist.previous()) # Index moves from 0 to -1, which is (4-1=) 3. Output: Song D

# Test moving back further
print(playlist.previous()) # Index moves from 3 to 2. Output: Song C