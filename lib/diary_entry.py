# File: lib/diary_entry.py

class DiaryEntry:
    # Public Properties:
    #   title: a string
    #   contents: a string

    def __init__(self, title, contents): # title, contents are strings
        # Side-effects:
        #   Sets the title and contents properties
        self.title = title
        self.contents = contents
        self._stop_off_point = 0

    def count_words(self):
        # Returns:
        #   An integer representing the number of words in the contents
        words = self.contents.split()
        return len(words)

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        # Returns:
        #   An integer representing an estimate of the reading time in minutes
        #   for the contents at the given wpm.
        words = self.contents.split()
        return len(words)/wpm

    def reading_chunk(self, wpm, minutes):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   A string representing a chunk of the contents that the user could
        #   read in the given number of minutes.
        # If called again, `reading_chunk` should return the next chunk,
        # skipping what has already been read, until the contents is fully read.
        # The next call after that it should restart from the beginning.
        words = self.contents.split()
        if self._stop_off_point >= len(words):
            self._stop_off_point = 0
        
        amount_of_words_to_read = wpm * minutes
        start_point = self._stop_off_point
        end_point = self._stop_off_point + amount_of_words_to_read
        next_words_to_read = " ".join(words[start_point:end_point])
        self._stop_off_point += amount_of_words_to_read
        return next_words_to_read
