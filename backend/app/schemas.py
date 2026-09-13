from pydantic import BaseModel


class ChamadoCreate(BaseModel):
    titulo: str
    descricao: str
    prioridade: str


class Chamado(BaseModel):
    id: int
    titulo: str
    descricao: str
    prioridade: str
    status: str
    criado_em: str
