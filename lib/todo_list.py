# File: lib/todo_list.py
class TodoList:
    def __init__(self):
        self._todo_list = []

    def add(self, todo):
        # Parameters:
        #   todo: an instance of Todo
        # Returns:
        #   Nothing
        # Side-effects:
        #   Adds the todo to the list of todos
        self._todo_list.append(todo)

    def incomplete(self):
        # Returns:
        #   A list of Todo instances representing the todos that are not complete
        incomplete_tasks = []
        for todo in self._todo_list:
            if todo.complete == False:
                incomplete_tasks.append(todo.task)
        return incomplete_tasks

    def complete(self):
        # Returns:
        #   A list of Todo instances representing the todos that are complete
        incomplete_tasks = []
        for todo in self._todo_list:
            if todo.complete == True:
                incomplete_tasks.append(todo.task)
        return incomplete_tasks


    def give_up(self):
        # Returns:
        #   Nothing
        # Side-effects:
        #   Marks all todos as complete
        for todo in self._todo_list:
            if todo.complete == False:
                todo.mark_complete()