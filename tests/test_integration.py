from lib.todo_list import TodoList
from lib.todo import Todo

"""
Given a todo list object
when tasks are added to it
They should be added to the list
"""

def test_add_tasks_to_todo_object():
    todo_list = TodoList()
    task1 = Todo('Clean my room')
    task2 = Todo('Walk the dog')
    todo_list.add(task1)
    todo_list.add(task2)
    assert todo_list.tasks == [task1, task2]

"""
Given a todo_list which contains incomplete tasks
SHould be able to return a list of todo instances which are incomplete
"""

def test_return_list_of_incomplete_task_instances():
    todo_list = TodoList()
    task1 = Todo('Clean my room')
    task2 = Todo('Walk the dog')
    task3 = Todo('Clean car')
    task3.mark_complete()
    todo_list.add(task1)
    todo_list.add(task2)
    todo_list.add(task3)
    assert todo_list.incomplete() == [task1, task2]


"""
Given a todo_list which contains incomplete tasks
SHould be able to return a list of todo instances which are incomplete
"""

def test_return_list_of_complete_task_instances():
    todo_list = TodoList()
    task1 = Todo('Clean my room')
    task2 = Todo('Walk the dog')
    task3 = Todo('Clean car')
    todo_list.add(task1)
    todo_list.add(task2)
    todo_list.add(task3)
    task3.mark_complete()
    assert todo_list.complete() == [task3]

"""
Given a todo list with incomplete tasks
when I give up all tasks should be marked as complete
"""

def test_give_up():
    
    todo_list = TodoList()
    task1 = Todo('Clean my room')
    task2 = Todo('Walk the dog')
    task3 = Todo('Clean car')
    todo_list.add(task1)
    todo_list.add(task2)
    todo_list.add(task3)
    todo_list.give_up()
    assert todo_list.incomplete() == []