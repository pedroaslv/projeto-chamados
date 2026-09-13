from fastapi import APIRouter, status

from app.schemas import Chamado, ChamadoCreate
from app.services import chamado_service

router = APIRouter(prefix="/chamados", tags=["chamados"])


@router.get("", response_model=list[Chamado])
def consultar_chamados():
    return chamado_service.listar_chamados()


@router.get("/{chamado_id}", response_model=Chamado)
def consultar_chamado(chamado_id: int):
    return chamado_service.buscar_chamado(chamado_id)


@router.post("", response_model=Chamado, status_code=status.HTTP_201_CREATED)
def cadastrar_chamado(dados: ChamadoCreate):
    return chamado_service.criar_chamado(dados)
