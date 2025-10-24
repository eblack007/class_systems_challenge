from lib.todo_list import TodoList
"""
When a ToDoList object is created
it contains an empty list
"""

def test_create_todo_list_object():
    todo_list = TodoList()
    assert todo_list.tasks == []
