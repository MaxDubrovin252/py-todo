from fastapi import FastAPI 
from views.todo import router as todo_router
import uvicorn

app = FastAPI()

app.include_router(router=todo_router)


if __name__=='__main__':
    uvicorn.run("main:app", reload=True)
