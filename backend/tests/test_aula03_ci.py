from datetime import datetime, timedelta, timezone
import pytest

T0 = datetime(2026, 3, 10, 14, tzinfo=timezone.utc)
PLACA = "ABC1234"

def vagas(client, auth):
    r = client.get("/dashboard/resumo", headers=auth)
    assert r.status_code == 200
    return r.json()["vagas_disponiveis"]

def entrar(client, auth):
    r = client.post("/veiculos/entrada", headers=auth,
                    json={"placa": PLACA, "entrada_em": T0.isoformat()})
    assert r.status_code == 201, r.text

def sair(client, auth, segundos):
    fim = T0 + timedelta(seconds=segundos)
    return client.post("/veiculos/saida", headers=auth,
                       json={"placa": PLACA, "saida_em": fim.isoformat()})

@pytest.mark.parametrize("segundos, valor", [(3660, 1300), (86400, 3000)])
def test_saida_libera_vaga(client, auth, segundos, valor):
    inicial = vagas(client, auth)
    entrar(client, auth)
    assert vagas(client, auth) == inicial - 1
    r = sair(client, auth, segundos)
    assert r.status_code == 200, r.text
    dados = r.json()
    estadia = dados.get("estadia", dados)
    assert estadia["valor_centavos"] == valor
    assert estadia["status"] == "FINALIZADA"
    assert vagas(client, auth) == inicial

@pytest.mark.parametrize("segundos, status, codigo", [
    (86401, 409, "ATENDIMENTO_MANUAL"),
    (-1, 422, "PERIODO_INVALIDO"),
])
def test_saida_rejeitada_preserva_vaga(client, auth, segundos, status, codigo):
    entrar(client, auth)
    antes = vagas(client, auth)
    r = sair(client, auth, segundos)
    assert r.status_code == status, r.text
    assert r.json()["erro"]["codigo"] == codigo
    assert vagas(client, auth) == antes

def test_saida_sem_estadia(client, auth):
    r = sair(client, auth, 3660)
    assert r.status_code == 404, r.text
    assert r.json()["erro"]["codigo"] == "ESTADIA_ATIVA_NAO_ENCONTRADA"

def test_segunda_saida(client, auth):
    entrar(client, auth)
    assert sair(client, auth, 3660).status_code == 200
    antes = vagas(client, auth)
    r = sair(client, auth, 3660)
    assert r.status_code == 404, r.text
    assert r.json()["erro"]["codigo"] == "ESTADIA_ATIVA_NAO_ENCONTRADA"
    assert vagas(client, auth) == antes