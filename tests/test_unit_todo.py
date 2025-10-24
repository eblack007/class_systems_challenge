from lib.todo import Todo

"""
When a Todo object is created
It should have two instance variables:
    task: string
    complete: boolean (always False just after creation)
"""

def test_create_todo_object():
    task = Todo('Make dinner')
    assert task.task == 'Make dinner'
    assert task.complete == False


"""
Given a incomplete task
I should be able to mark it as completed
"""

def test_mark_complete():
    task = Todo('Eat food')
    assert task.complete == False
    task.mark_complete()
    assert task.complete == True