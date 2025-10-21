from lib.todo_list import TodoList

"""
When I don't add an item to my todo list
And I call incomplete() to search for all uncompleted tasks
An empty list would be returned
"""

def test_no_task_incomplete_list():
    todo_list = TodoList()
    assert todo_list.incomplete() == []

"""
When I don't add an item to my todo list
And I call complete() to search for all completed tasks
An empty list would be returned
"""

def test_no_task_complete_list():
    todo_list = TodoList()
    assert todo_list.complete() == []