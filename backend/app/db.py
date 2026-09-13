import sqlite3
from pathlib import Path

BANCO_PATH = Path(__file__).resolve().parent.parent / "chamados.db"
SCRIPT_CRIACAO = (
    Path(__file__).resolve().parent.parent.parent
    / "database"
    / "001_criar_tabela_chamados.sql"
)


def obter_conexao() -> sqlite3.Connection:
    conexao = sqlite3.connect(BANCO_PATH)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco() -> None:
    with obter_conexao() as conexao:
        conexao.executescript(SCRIPT_CRIACAO.read_text(encoding="utf-8"))
