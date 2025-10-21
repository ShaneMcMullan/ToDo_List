from lib.todo_list import TodoList
from lib.todo import Todo

"""
When I add an item to my todo list
And I search the list of incomplete tasks
The added task would appear in the incompleted list
"""

def test_add_incomplete_task_and_list_uncomplete():
    todo_list = TodoList()
    todo_task = Todo("Clean the kitchen")
    todo_list.add(todo_task)
    assert todo_list.incomplete() == ["Clean the kitchen"]

"""
When I add an item to my todo list
And I search the list of complete tasks
No list should appear
"""

def test_add_incomplete_task_and_list_complete():
    todo_list = TodoList()
    todo_task = Todo("Clean the kitchen")
    todo_list.add(todo_task)
    assert todo_list.complete() == []

"""
When I add an item to my todo list
And I mark a task as being completed, then search the list of complete tasks
The completed task should appear in the completed list
"""

def test_add_incomplete_task_and_list_complete():
    todo_list = TodoList()
    todo_task = Todo("Clean the kitchen")
    todo_list.add(todo_task)
    todo_task.mark_complete()
    assert todo_list.complete() == ["Clean the kitchen"]

"""
When I add an item to my todo list
And I call give_up to mark all tasks as completed, then search the list of complete tasks
The completed task should appear in the completed list
"""

def test_add_incomplete_task_and_list_complete():
    todo_list = TodoList()
    todo_task = Todo("Clean the kitchen")
    todo_list.add(todo_task)
    assert todo_list.incomplete() == ["Clean the kitchen"]
    todo_list.give_up()
    assert todo_list.complete() == ["Clean the kitchen"]