"""Testes falsificáveis da cadeia de custódia (assinatura Ed25519 + hash encadeado).

Cada teste abaixo é uma **tentativa de falsificação**: se a cadeia aceitar qualquer uma
destas adulterações, o teste fica vermelho e as evidências devem ser consideradas
inválidas.

Rode com:
    .venv/Scripts/python.exe -m pytest tests/test_cadeia_custodia.py -v
"""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
CAMINHO = RAIZ / "scripts" / "cadeia_custodia.py"

_spec = importlib.util.spec_from_file_location("cadeia_custodia", CAMINHO)
cc = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(cc)


@pytest.fixture()
def ambiente(tmp_path, monkeypatch) -> Path:
    """Sandbox: chaves e cadeia dentro de tmp_path, arquivos rastreados em um subdir."""
    raiz = tmp_path / "repo"
    raiz.mkdir()
    (raiz / "evid").mkdir()
    (raiz / "evid" / "resultado.json").write_text('{"valor": 1}\n', encoding="utf-8")

    monkeypatch.setattr(cc, "RAIZ", raiz)
    monkeypatch.setattr(cc, "EVID", raiz / "evidencias")
    monkeypatch.setattr(cc, "CADEIA", raiz / "evidencias" / "cadeia")
    monkeypatch.setattr(cc, "PUB_DIR", raiz / "evidencias" / "chaves")
    monkeypatch.setattr(cc, "PRIV_FORA", tmp_path / "chaves_fora" / "priv.pem")
    monkeypatch.setattr(cc, "PUB_REPO", raiz / "evidencias" / "chaves" / "pub.pem")
    monkeypatch.setattr(cc, "FPR_REPO", raiz / "evidencias" / "chaves" / "pub.fpr.txt")
    monkeypatch.setattr(cc, "DIR_FORA_REPO", tmp_path / "chaves_fora")

    assert cc.cmd_chave(None) == 0
    return raiz


def _manifesto_e_assinado(raiz: Path) -> Path:
    class Args:
        raiz = ["."]
        rotulo = "teste"

    assert cc.cmd_manifesto(Args) == 0
    destino = raiz / "evidencias" / "cadeia" / "manifesto_0001.json"
    assert destino.exists()

    class AArgs:
        manifesto = str(destino)

    assert cc.cmd_assinar(AArgs) == 0
    return destino


def _verifica(destino: Path) -> dict:
    return cc.verifica_um(destino, None, checar_cadeia=False)


def test_manifesto_assinado_verifica(ambiente):
    """Contraprova base: o estado íntegro DEVE verificar (senão, o resto não prova nada)."""
    destino = _manifesto_e_assinado(ambiente)
    res = _verifica(destino)
    assert res["ok"], res
    assert res["assinatura"] == "VALIDA"
    assert res["arquivos_com_falha"] == []


def test_adulteracao_do_manifesto_e_rejeitada(ambiente):
    """Falsificação 1: alterar 1 byte do corpo assinado deve invalidar a assinatura."""
    destino = _manifesto_e_assinado(ambiente)
    dados = json.loads(destino.read_text(encoding="utf-8"))
    dados["rotulo"] = "estado FALSIFICADO"
    destino.write_text(json.dumps(dados, ensure_ascii=False, indent=2, sort_keys=True),
                       encoding="utf-8")
    res = _verifica(destino)
    assert not res["ok"]
    assert "assinatura Ed25519 INVALIDA" in res["problemas"]


def test_arquivo_adulterado_e_detectado(ambiente):
    """Falsificação 2: mudar um arquivo rastreado sem refazer o manifesto."""
    destino = _manifesto_e_assinado(ambiente)
    (ambiente / "evid" / "resultado.json").write_text('{"valor": 999}\n', encoding="utf-8")
    res = _verifica(destino)
    assert not res["ok"]
    assert any(
        ("sha256 difere" in f) or ("tamanho difere" in f) for f in res["arquivos_com_falha"]
    ), res


def test_arquivo_removido_e_detectado(ambiente):
    """Falsificação 3: apagar arquivo rastreado."""
    destino = _manifesto_e_assinado(ambiente)
    (ambiente / "evid" / "resultado.json").unlink()
    res = _verifica(destino)
    assert not res["ok"]
    assert any("ausente" in f for f in res["arquivos_com_falha"])


def test_remocao_da_assinatura_e_rejeitada(ambiente):
    """Falsificação 4: remover o campo assinatura."""
    destino = _manifesto_e_assinado(ambiente)
    dados = json.loads(destino.read_text(encoding="utf-8"))
    dados.pop("assinatura")
    destino.write_text(json.dumps(dados, ensure_ascii=False, indent=2, sort_keys=True),
                       encoding="utf-8")
    res = _verifica(destino)
    assert not res["ok"]
    assert "sem campo assinatura" in res["problemas"]


def test_elo_de_cadeia_quebrado_e_detectado(ambiente):
    """Falsificação 5: reescrever prev_hash (remover/reordenar elos da cadeia)."""
    destino = _manifesto_e_assinado(ambiente)
    res = cc.verifica_um(destino, "0" * 64, checar_cadeia=True)
    assert not res["ok"]
    assert any("elo de cadeia quebrado" in p for p in res["problemas"])


def test_segunda_geracao_encadeia(ambiente):
    """Contraprova: um segundo manifesto válido deve apontar para o hash do primeiro."""
    _manifesto_e_assinado(ambiente)
    primeiro = ambiente / "evidencias" / "cadeia" / "manifesto_0001.json"

    class Args:
        raiz = ["."]
        rotulo = "segundo estado"

    assert cc.cmd_manifesto(Args) == 0
    segundo = ambiente / "evidencias" / "cadeia" / "manifesto_0002.json"
    assert json.loads(segundo.read_text(encoding="utf-8"))["prev_hash"] == cc.hash_manifesto(
        primeiro
    )

    class AArgs:
        manifesto = str(segundo)

    assert cc.cmd_assinar(AArgs) == 0
    res1 = cc.verifica_um(primeiro, None, checar_cadeia=True)
    res2 = cc.verifica_um(segundo, res1["hash_do_manifesto"], checar_cadeia=True)
    assert res1["ok"] and res2["ok"], (res1, res2)


def test_cmd_verificar_tudo_sem_manifesto(ambiente):
    """Regressão do bug de 12/10: `verificar --tudo` não pode explodir por `--manifesto`
    ser None (TypeError em Path(None))."""
    _manifesto_e_assinado(ambiente)

    class Args:
        tudo = True
        manifesto = None

    assert cc.cmd_verificar(Args) == 0


def test_snapshot_antigo_deriva_e_informativa(ambiente):
    """Regra nova: só o manifesto CORRENTE tem que bater com a árvore de trabalho.

    Um manifesto antigo é um snapshot assinado; arquivo que mudou depois é deriva
    informativa (a assinatura protege o registro). Sem essa regra, `verificar --tudo`
    ficaria permanentemente vermelho após a primeira evolução do repositório.
    """
    primeiro = _manifesto_e_assinado(ambiente)
    (ambiente / "evid" / "resultado.json").write_text('{"valor": 2}\n', encoding="utf-8")

    # modo estrito (manifesto avulso): continua falhando — é o modo de snapshot único
    riguro = cc.verifica_um(primeiro, None, checar_cadeia=False)
    assert not riguro["ok"], riguro

    # como snapshot antigo: deriva informativa; assinatura/elo continuam exigidos
    antigo = cc.verifica_um(primeiro, None, checar_cadeia=True, deriva_e_info=True)
    assert antigo["ok"], antigo
    assert antigo["arquivos_com_deriva"], antigo
    assert antigo["arquivos_com_falha"] == [], antigo

    # e o manifesto corrente tem que bater com a árvore atual
    class Args:
        raiz = ["."]
        rotulo = "estado atualizado"

    assert cc.cmd_manifesto(Args) == 0
    segundo = ambiente / "evidencias" / "cadeia" / "manifesto_0002.json"

    class AArgs:
        manifesto = str(segundo)

    assert cc.cmd_assinar(AArgs) == 0
    res2 = cc.verifica_um(segundo, antigo["hash_do_manifesto"], checar_cadeia=True)
    assert res2["ok"] and res2["arquivos_com_deriva"] == [], res2

    # falseabilidade da regra: se o manifesto corrente tiver deriva, ele FALHA
    (ambiente / "evid" / "resultado.json").write_text('{"valor": 3}\n', encoding="utf-8")
    corrente = cc.verifica_um(segundo, antigo["hash_do_manifesto"], checar_cadeia=True)
    assert not corrente["ok"], corrente
    assert corrente["arquivos_com_falha"], corrente


def test_exclusoes_valem_em_qualquer_nivel():
    """Regressão do incidente de 12/10: caches/venv/.git valem em QUALQUER nível.

    Um `.pytest_cache/` aninhado (`02_DESENVOLVIMENTO/B_Glifos/.pytest_cache/`) foi
    hasheado por acidente no manifesto_0002; depois que os caches foram limpos,
    `verificar --tudo` acusou "ausente" — falso alarme que esconde um problema real.
    """
    for caminho in (
        ".venv/Lib/site-packages/numpy/__pycache__/x.pyc",
        "02_DESENVOLVIMENTO/B_Glifos/.pytest_cache/README.md",
        "a/b/c/__pycache__/mod.pyc",
        ".git/objects/ab/cdef",
        "evidencias/cadeia/manifesto_0001.json",
        "evidencias/chaves/chave_ed25519_pixel.pem",
    ):
        assert cc._excluido(caminho), caminho

    # arquivos de evidência NÃO podem ser excluídos
    for caminho in (
        "scripts/auditoria_codec.py",
        "evidencias/auditoria_codec_2026-10-12.json",
        "03_PROVAS_e_RESULTADOS/execucoes/suite_final_2026-10-12.log",
    ):
        assert not cc._excluido(caminho), caminho

    # os .pyc versionados de propósito também ficam fora do MANIFESTO (o git é quem
    # os protege; o manifesto protege a prova)
    assert cc._excluido("02_DESENVOLVIMENTO/B_Glifos/codec_glifos/bezier.pyc")


def test_chave_publica_e_publica_e_sobrevive_a_um_clone():
    """Duas condições falseáveis para a verificação funcionar em OUTRA máquina:

    (1) o arquivo versionado é uma chave **pública** (a privada só existe fora do
        repositório — `PIXEL_CHAVE_DIR`/`~/.pixel/chaves`);
    (2) ele NÃO está no `.gitignore` — caso contrário um clone não o levaria e
        `verificar` abortaria com "chave publica versionada ausente", tornando a
        cadeia não verificável fora desta máquina.
    """
    assert cc.PUB_REPO.exists(), f"chave pública ausente: {cc.PUB_REPO}"
    pem = cc.PUB_REPO.read_bytes()
    assert b"-----BEGIN PUBLIC KEY-----" in pem[:100], pem[:60]
    assert b"PRIVATE" not in pem, "uma chave PRIVADA está no repositório"

    privada = cc.PRIV_FORA.resolve()
    assert privada.exists(), f"chave privada esperada fora do repo: {privada}"
    assert Path(cc.RAIZ).resolve() not in privada.parents, "a privada está dentro do repo"
    assert privada != cc.PUB_REPO.resolve()

    if shutil.which("git") is None:
        pytest.skip("git indisponível")
    ignorado = subprocess.run(
        ["git", "check-ignore", "-q", str(cc.PUB_REPO)], cwd=cc.RAIZ
    )
    assert ignorado.returncode == 1, (
        f"{cc.PUB_REPO.name} está no .gitignore: um clone não a levaria "
        "e a cadeia ficaria não verificável fora desta máquina"
    )


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
