from models.todo import TodoCreate, TodoSchema as Todo, TodoUpdate
from typing import Optional, List

class TodoService:
    def __init__(self):
        self.nextId:int = 1
        self.todos:List[Todo] = []


    def create(self, todo:TodoCreate)->int:
        new_todo = Todo(id=self.nextId, title=todo.title,description=todo.description)
        self.todos.append(new_todo)
        self.nextId+=1
        return new_todo.id
    
    def get_all(self)->List[Todo]:
        return self.todos
    

    def get_by_id(self,id:int)->Optional[Todo]:
        for todo in self.todos:
            if id == todo.id:
                return todo
            return None


    def update(self,id:int, todo_data:TodoUpdate)->Optional[Todo]:
        for i, todo in enumerate(self.todos):
            if todo.id == id:
                if todo_data.title is not None:
                    self.todos[i].title = todo_data.title
                if todo_data.description is not None:
                    self.todos[i].description = todo_data.description
                return todo
            return None
        

    def delete(self, id:int)->bool:
        for i , todo in enumerate(self.todos):
            if todo.id == id:
                del self.todos[i]
                return True
            return False

