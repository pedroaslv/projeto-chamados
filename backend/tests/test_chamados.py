import app.db as db_module
from fastapi.testclient import TestClient

db_module.BANCO_PATH = db_module.BANCO_PATH.parent / "chamados_teste.db"
db_module.BANCO_PATH.unlink(missing_ok=True)
db_module.inicializar_banco()

from app.main import app  # noqa: E402  (import após ajustar o caminho do banco de teste)

client = TestClient(app)


def test_consulta_lista_vazia_inicialmente():
    resposta = client.get("/chamados")
    assert resposta.status_code == 200
    assert isinstance(resposta.json(), list)


def test_cadastro_valido_retorna_201_e_aparece_na_listagem():
    corpo = {
        "titulo": "Não consigo acessar o sistema",
        "descricao": "A tela de autenticação informa que minhas credenciais são inválidas.",
        "prioridade": "alta",
    }
    resposta = client.post("/chamados", json=corpo)
    assert resposta.status_code == 201
    chamado = resposta.json()
    assert chamado["titulo"] == corpo["titulo"]
    assert chamado["prioridade"] == "alta"
    assert chamado["status"] == "aberto"
    assert "id" in chamado
    assert "criado_em" in chamado

    listagem = client.get("/chamados")
    assert any(c["id"] == chamado["id"] for c in listagem.json())


def test_consulta_por_id_retorna_o_chamado_criado():
    corpo = {
        "titulo": "Impressora não funciona",
        "descricao": "A impressora do setor financeiro não liga.",
        "prioridade": "baixa",
    }
    criado = client.post("/chamados", json=corpo).json()

    resposta = client.get(f"/chamados/{criado['id']}")
    assert resposta.status_code == 200
    assert resposta.json()["id"] == criado["id"]


def test_consulta_por_id_inexistente_retorna_404():
    resposta = client.get("/chamados/999999")
    assert resposta.status_code == 404
    erro = resposta.json()
    assert erro["erro"] == "CHAMADO_NAO_ENCONTRADO"


def test_titulo_ausente_retorna_400_padronizado():
    corpo = {
        "descricao": "Descrição qualquer.",
        "prioridade": "baixa",
    }
    resposta = client.post("/chamados", json=corpo)
    assert resposta.status_code == 400
    erro = resposta.json()
    assert erro["erro"] == "DADOS_INVALIDOS"
    assert "titulo" in erro["campos"]


def test_descricao_ausente_retorna_400_padronizado():
    corpo = {
        "titulo": "Título qualquer",
        "prioridade": "baixa",
    }
    resposta = client.post("/chamados", json=corpo)
    assert resposta.status_code == 400
    erro = resposta.json()
    assert erro["erro"] == "DADOS_INVALIDOS"
    assert "descricao" in erro["campos"]


def test_prioridade_invalida_retorna_400_padronizado():
    corpo = {
        "titulo": "Título qualquer",
        "descricao": "Descrição qualquer.",
        "prioridade": "urgente",
    }
    resposta = client.post("/chamados", json=corpo)
    assert resposta.status_code == 400
    erro = resposta.json()
    assert erro["erro"] == "DADOS_INVALIDOS"
    assert "prioridade" in erro["campos"]
