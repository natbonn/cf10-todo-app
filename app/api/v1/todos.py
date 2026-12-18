from fastapi import APIRouter, HTTPException, status

from app.api.deps import TodoServiceDep
from app.schemas.todo import TodoRead, TodoCreate, TodoUpdate


router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("/", response_model=list[TodoRead], status_code=status.HTTP_200_OK)
def get_todos(service: TodoServiceDep) -> list[TodoRead]:
