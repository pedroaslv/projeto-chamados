from app.db import obter_conexao
from app.schemas import ChamadoCreate

PRIORIDADES_PERMITIDAS = {"baixa", "media", "alta"}


class PrioridadeInvalidaError(Exception):
    pass


class ChamadoNaoEncontradoError(Exception):
    pass


def listar_chamados() -> list[dict]:
    with obter_conexao() as conexao:
        linhas = conexao.execute(
            "SELECT id, titulo, descricao, prioridade, status, criado_em FROM chamados ORDER BY id"
        ).fetchall()
        return [dict(linha) for linha in linhas]


def buscar_chamado(chamado_id: int) -> dict:
    with obter_conexao() as conexao:
        linha = conexao.execute(
            "SELECT id, titulo, descricao, prioridade, status, criado_em FROM chamados WHERE id = ?",
            (chamado_id,),
        ).fetchone()
        if linha is None:
            raise ChamadoNaoEncontradoError()
        return dict(linha)


def criar_chamado(dados: ChamadoCreate) -> dict:
    if dados.prioridade not in PRIORIDADES_PERMITIDAS:
        raise PrioridadeInvalidaError("Use baixa, media ou alta.")

    with obter_conexao() as conexao:
        cursor = conexao.execute(
            "INSERT INTO chamados (titulo, descricao, prioridade) VALUES (?, ?, ?)",
            (dados.titulo, dados.descricao, dados.prioridade),
        )
        conexao.commit()
        return buscar_chamado(cursor.lastrowid)
