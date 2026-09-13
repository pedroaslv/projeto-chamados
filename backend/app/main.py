from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.db import inicializar_banco
from app.routers.chamados import router as chamados_router
from app.services.chamado_service import ChamadoNaoEncontradoError, PrioridadeInvalidaError


@asynccontextmanager
async def lifespan(app: FastAPI):
    inicializar_banco()
    yield


app = FastAPI(title="System of a Call - API de Chamados", lifespan=lifespan)

app.include_router(chamados_router)


@app.get("/")
def home():
    return {"mensagem": "System of a Call"}


def erro_padronizado(campos: dict[str, str]) -> dict:
    return {
        "erro": "DADOS_INVALIDOS",
        "mensagem": "Não foi possível cadastrar o chamado.",
        "campos": campos,
    }


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    campos = {}
    for erro in exc.errors():
        campo = erro["loc"][-1]
        campos[str(campo)] = "Este campo é obrigatório."
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=erro_padronizado(campos),
    )


@app.exception_handler(PrioridadeInvalidaError)
async def prioridade_invalida_handler(request: Request, exc: PrioridadeInvalidaError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=erro_padronizado({"prioridade": str(exc)}),
    )


@app.exception_handler(ChamadoNaoEncontradoError)
async def chamado_nao_encontrado_handler(request: Request, exc: ChamadoNaoEncontradoError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "erro": "CHAMADO_NAO_ENCONTRADO",
            "mensagem": "Não existe chamado com o id informado.",
        },
    )
