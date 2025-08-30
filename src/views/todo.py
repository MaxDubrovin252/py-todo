from fastapi import APIRouter, Path, HTTPException
from models.todo import TodoCreate, TodoSchema as Todo, TodoUpdate
from service.todo import TodoService
from typing import Annotated


router = APIRouter(prefix='/todos', tags=['todo-crud'])
todo_service = TodoService()



@router.post('/')
def create(todo:TodoCreate):
    id = todo_service.create(todo=todo)
    print(f"new todo with id:", id)
    return {
        "todo_id":id
    }
    

@router.get('/')
def get_all():
    return todo_service.get_all()



@router.get('/{todo_id}', response_model=Todo)
def get_by_id(id:int):
    todo = todo_service.get_by_id(id)
    if todo is None:
        raise HTTPException(status_code=404, detail='todo was not found')
    return todo

@router.put('/{todo_id}')
def udpate(id:int, new_todo:TodoUpdate):
    updated_todo = todo_service.update(id=id,todo_data=new_todo)    
    if not updated_todo:
        return {"error":"cannot find todo or smtm went wrong"}

    return {"todo was succesfully update":updated_todo}

@router.delete('/{todo_id}')
def delete(id:int):
    res = todo_service.delete(id=id)
    if res == None:
        return {
            "status":"not found your todo"
        }
    return {
        "is_complete":res
    }
