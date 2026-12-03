from fastapi import APIRouter, Depends, Response

from src.core.dependencies import get_current_user, get_service
from src.core.security import TOKEN_MINUTES
from src.models.entities import Usuario
from src.schemas.auth import LoginIn, RegistroIn, TokenOut, UsuarioOut
from src.schemas.boards import TableroCreate, TableroList, TableroOut
from src.schemas.tasks import TareaCreate, TareaList, TareaOut
from src.services.project import ProjectService

router = APIRouter(prefix="/api")


@router.post("/registro", response_model=UsuarioOut, status_code=201)
def register(data: RegistroIn, service: ProjectService = Depends(get_service)):
    return service.register(data)


@router.post("/token", response_model=TokenOut)
def login(data: LoginIn, service: ProjectService = Depends(get_service)):
    token = service.login(data.usuario, data.password)
    return TokenOut(access_token=token, expires_in=TOKEN_MINUTES * 60)


@router.get("/tableros", response_model=TableroList)
def list_boards(
    actor: Usuario = Depends(get_current_user), service: ProjectService = Depends(get_service)
):
    return {"tableros": service.list_boards(actor)}


@router.post("/tableros", response_model=TableroOut, status_code=201)
def create_board(
    data: TableroCreate,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return service.create_board(data, actor)


@router.get("/tableros/{board_id}/tareas", response_model=TareaList)
def list_tasks(
    board_id: int,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return {"tareas": service.list_tasks(board_id, actor)}


@router.post("/tableros/{board_id}/tareas", response_model=TareaOut, status_code=201)
def create_task(
    board_id: int,
    data: TareaCreate,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return service.create_task(board_id, data, actor)


@router.get("/tareas/{task_id}", response_model=TareaOut)
def get_task(
    task_id: int,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    return service.get_task(task_id, actor)


@router.delete("/tareas/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    actor: Usuario = Depends(get_current_user),
    service: ProjectService = Depends(get_service),
):
    service.delete_task(task_id, actor)
    return Response(status_code=204)
