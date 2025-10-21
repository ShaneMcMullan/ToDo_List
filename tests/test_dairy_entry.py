from lib.diary_entry import DiaryEntry

"""
When we add a new diary entry
We can see it added to the entry list
"""

def test_initialisation_and_gets_title_and_contents():
    diary_entry = DiaryEntry("Test title", "Test contents")
    assert diary_entry.title == "Test title"
    assert diary_entry.contents == "Test contents"

def test_count_words_returns_number_of_words():
    diary_entry = DiaryEntry("Test title", "Test contents")
    assert diary_entry.count_words() == 2

def test_reading_time_for_single_entry():
    diary_entry = DiaryEntry("Test title", "Test contents")
    assert diary_entry.reading_time(2) == 1

def test_reading_chunk():
    diary_entry = DiaryEntry("Test title", "Test contents for this test")
    assert diary_entry.reading_chunk(2, 1) == "Test contents"
    assert diary_entry.reading_chunk(2, 1) == "for this"
    assert diary_entry.reading_chunk(2, 1) == "test"
    assert diary_entry.reading_chunk(2, 1) == "Test contents"