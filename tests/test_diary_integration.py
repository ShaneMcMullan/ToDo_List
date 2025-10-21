from lib.diary import Diary
from lib.diary_entry import DiaryEntry

"""
When we add a new diary entry
We can see it added to the entry list
"""

def test_add_dairy_entry():
    diary = Diary()
    diary_entry = DiaryEntry("Monday 20th October", "Today, I went to work and the gym.")
    diary.add(diary_entry)
    assert diary.all() == [diary_entry]

def test_count_entry_words():
    diary = Diary()
    diary_entry1 = DiaryEntry("Monday 20th October", "I am going to make some pasta for dinner.")
    diary_entry2 = DiaryEntry("Monday 20th October", "I am going to play with my dog and my cat.")
    diary.add(diary_entry1)
    diary.add(diary_entry2)
    result = diary.count_words()
    assert result == 20

def test_reading_time_of_all_entries():
    diary = Diary()
    diary_entry1 = DiaryEntry("Monday 20th October", "I am going to make some pasta for dinner.")
    diary_entry2 = DiaryEntry("Monday 20th October", "I am going to play with my dog and my cat.")
    diary.add(diary_entry1)
    diary.add(diary_entry2)
    assert diary.reading_time(100) == 0.2

def test_reading_chunk_all_entries_once():
    diary = Diary()
    diary_entry1 = DiaryEntry("Monday 20th October", "I am going to make some pasta for dinner.")
    diary_entry2 = DiaryEntry("Monday 20th October", "I am going to play with my dog and my cat.")
    diary.add(diary_entry1)
    diary.add(diary_entry2)
    assert diary.find_best_entry_for_reading_time(3, 3)