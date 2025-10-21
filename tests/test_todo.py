from lib.todo import Todo

"""
When I create a new task
The name of the task and the task being incomplete should be set correctly
"""

def test_new_task():
    todo = Todo("Wash the car")
    assert todo.task == "Wash the car"
    assert todo.complete == False

"""
When I create a new task, and mark it as complete
The task should be correctly marked as complete
"""

def test_new_task():
    todo = Todo("Wash the car")
    todo.mark_complete()
    assert todo.complete == True
