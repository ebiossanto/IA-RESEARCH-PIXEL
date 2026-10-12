# Recuperação de materiais — 2026-10-12

**Autor da execução:** agente de desenvolvimento no terminal `PIXEL`
**Ambiente:** Windows 10 · Python 3.12.10 · `.venv` local (numpy 2.5.4, Pillow 12.3.0, cryptography 50.0.2, pytest 9.1.1)
**Classificação:** evidência técnica interna reproduzível — **não** é certificação

---

## 1. O que se perdeu

A atualização da pasta `PIXEL` de 12/10/2026 10:35:54 removeu do disco os fontes do
codec da frente B. O diretório `02_DESENVOLVIMENTO/B_Glifos/codec_glifos/` tem *mtime*
10:35:54 — o mesmo das pastas criadas nessa atualização — e hoje só contém
`__pycache__/`.

| Artefato | No disco hoje | No histórico do git |
|---|---|---|
| `codec_glifos/{gf256,reedsolomon,bezier,carateristicas,codebook,codec,canal,experimentos}.py` | **ausentes** | **nunca estiveram** (`git ls-files` não os lista; `git log --diff-filter=D` não tem commits de deleção) |
| `B_Glifos/testes_codec_glifos.py` | **ausente** | **nunca esteve** |
| `__pycache__/*.cpython-312.pyc` (8 módulos) | presentes | — (`.pyc` é ignorado pelo `.gitignore` antigo) |
| `__pycache__/testes_codec_glifos.cpython-312-pytest-9.1.1.pyc` | presente | — |

**Cobertura da busca por cópias externas** (para ser falseável, o que *não* foi achado
também é registrado):

| Raiz pesquisada | Procura | Resultado |
|---|---|---|
| `Desktop`, `Documents`, `Downloads` deste usuário | `bezier.py`, `codec.py`, `testes_codec_glifos.py`, `experimentos.py` | só arquivos não relacionados (`.venv`, outros projetos) |
| mesmo conjunto + `Videos`, `Pictures` | 4 `.md` apagados na reorganização de 03/10 | nenhum |
| `E:\Users\Euzebio\Desktop\projetos` (profundidade 5–6) | pasta `Cifra*` e os `.md` apagados | nenhum |
| caminhos citados no `LEIA-ME.md` | `C:\Users\Euzebio\Desktop\Imaginação\Cifra`, `E:\Users\Euzebio\Desktop\projetos\Imaginação\Cifra`, `C:\Users\Euzebio\Downloads\Downloads` | **não existem** nesta máquina (`Imaginação` existe, mas sem subpasta `Cifra`) |
| `C:\Users` recursivo | pasta `Imaginação` | busca excedeu 300 s — **inconclusiva** (limitação declarada) |

Conclusão: **não há cópia local dos fontes**; o que sobrou foi bytecode.

---

## 2. O que foi recuperado

`scripts/recupera_codec_pyc.py` valida o cabeçalho de cada `.pyc` (magic do CPython 3.12
= `cb0d0d0a`), calcula SHA-256, grava cópia *sourceless* (`modulo.pyc` ao lado, layout que
o Python importa sem fonte) e emite o `dis` completo como evidência legível.

```powershell
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --check
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --restore
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --dis
```

| Origem (`__pycache__`) | Destino | SHA-256 (bytecode) | cópia idêntica |
|---|---|---|---|
| `gf256.cpython-312.pyc` | `codec_glifos/gf256.pyc` | `c485fda77389fcaf3046f4bdfa0ad149…` | ✅ |
| `reedsolomon.cpython-312.pyc` | `codec_glifos/reedsolomon.pyc` | `662021edb117403661e73f788186459d…` | ✅ |
| `bezier.cpython-312.pyc` | `codec_glifos/bezier.pyc` | `ef99fd0fb4b322d54f07834e9842da6b…` | ✅ |
| `carateristicas.cpython-312.pyc` | `codec_glifos/carateristicas.pyc` | `0fcbedc424db62287acc6eb4994d677b…` | ✅ |
| `codebook.cpython-312.pyc` | `codec_glifos/codebook.pyc` | `19a4339249f6db3eeb7fa4cc11c21a9e…` | ✅ |
| `codec.cpython-312.pyc` | `codec_glifos/codec.pyc` | `d0fbf0d81f3ea813bc12306e8cf2625c…` | ✅ |
| `canal.cpython-312.pyc` | `codec_glifos/canal.pyc` | `4f5139845af64a804694415958aa4495…` | ✅ |
| `experimentos.cpython-312.pyc` | `codec_glifos/experimentos.pyc` | `0be08ce0e68090cba9dd14fbb019aaaf…` | ✅ |
| `testes_codec_glifos…pytest-9.1.1.pyc` | `B_Glifos/testes_codec_glifos.pyc` | `7ff4e52ede49aa476e312994b1fdd18d…` | ✅ |

Relatórios máquina: `evidencias/recuperacao_codec_{check,restore,dis}_2026-10-12.json`
e `evidencias/dis/*.dis.txt` (9 arquivos, `dis` de módulo inteiro).

Como o pytest só coleta `*.py`, o módulo-espelho
`02_DESENVOLVIMENTO/B_Glifos/test_recuperado_pytest.py` reexporta os testes restaurados.

---

## 3. Prova de que a recuperação funciona

| Execução | Comando | Resultado | Evidência |
|---|---|---|---|
| Suíte normal | `pytest test_recuperado_pytest.py -v -rs` | **20 passed, 3 skipped** em 234 s | `03_PROVAS_e_RESULTADOS/execucoes/codec_recuperado_2026-10-12.{log,junit.xml}` |
| Harness exaustivo | `PIXEL_RIGOR=1 pytest …` | **23 passed** em 711 s | `03_PROVAS_e_RESULTADOS/execucoes/codec_rigor_2026-10-12.{log,junit.xml}` |

Os 3 *skips* são condicionais a `PIXEL_RIGOR != 1` (`testes_codec_glifos.py:237,242,249`);
com a variável ligada eles rodam e passam.

**Como falsear:** qualquer vermelho nestes dois logs invalida a recuperação e, por
consequência, todo o pacote de evidências que depende do codec.

---

## 4. Lacuna que *não* foi recuperada

O `.pytest_cache` histórico (`.pytest_cache/v/cache/nodeids`, gravado em 12/10 01:40)
lista **24 nodeids**; o bytecode recuperado produz **23**. Falta:

```
02_DESENVOLVIMENTO/B_Glifos/testes_codec_glifos.py::test_canonicizacao_reduz_rotacao_a_mesmo_phi
```

É exatamente o teste que constava como **única falha** no `lastfailed` histórico. Ou
seja: a versão do arquivo executada às 01:40 continha um teste que o `.pyc` de 01:32 não
contém, e ele falhava. Esse caso **não existe mais em nenhum artefato** e precisa ser
reescrito do zero (ver `05_PRODUCAO_E_CERTIFICACAO/PLANO_DE_PENDENCIAS.md`).

---

## 4.1. Defeito exposto pela recuperação: rotação não é tolerada (C-03)

Com o codec restaurado foi possível, pela primeira vez, medir o comportamento sob
rotação com um harness cujo saneamento passa. Resultado (`evidencias/ensaio_rotacao_glifos_2026-10-12.json`,
comando em `scripts/ensaio_rotacao_glifos.py`):

| Ensaio | Saneamento θ=0 | Resultado |
|---|---|---|
| rotação global da página a 1° | — | **falha** — `Reed-Solomon rejeitou o bloco 0` |
| rotação por-glifo + recomposição (1°, 2°, 5°, 10°) | **passa** (mensagem `PIXEL` correta, 0 erros RS) | **falha em todos** |

Como falsear: `0°` por-glifo decodifica `PIXEL` correta (logo, a montagem do ensaio está
válida); qualquer ângulo ≥ 1° recusa o bloco. Ver `03_PROVAS_e_RESULTADOS/REVISAO_CRIPTOGRAFICA_E_SEGURANCA.md`
(análise) e `scripts/ensaio_rotacao_glifos.py` (ensaio reproduzível).

---

## 5. Materiais recebidos (zips)

Os três `.zip` na raiz (11/10 2026 21:17) foram extraídos para
`05_PRODUCAO_E_CERTIFICACAO/recebido_2026-10-11/`:

| Zip | Conteúdo | Observação |
|---|---|---|
| `(1)` | `pixel_cli.py`, `test_pixel_cli.py`, `pyproject.toml`, `ric-proof.json`, `MANIFEST.json` | CLI independente de provas RIC |
| `(2)` | `Makefile`, `.gitignore` | material de build |
| `(3)` | 9 documentos `PIXEL — *.md`, `SKILL.md`, `PIXEL.md`, `README.md`, `LEIA-ME.md`, `unit-tests.txt` | declaração de conformidade interna e estado verificável de 11/10 |

Nada foi sobrescrito: extração em subpastas novas.

---

## 6. Materiais históricos ainda ausentes (lista fechada)

1. Fontes `.py` originais de `codec_glifos` e `testes_codec_glifos.py` (recuperados como
   `.pyc`; fonte legível original continua perdida).
2. O teste `test_canonicizacao_reduz_rotacao_a_mesmo_phi` (seção 4).
3. Os cinco `.md` apagados na reorganização de 03/10 — numeração já regenerada em
   `RIC_Resultados_Regenerados.md`, mas os arquivos em si não estão nesta máquina.
4. Os backups citados no `LEIA-ME.md` (`…\Imaginação\Cifra`, `E:\…`, `Downloads\Downloads`)
   — inacessíveis a partir deste host.

Itens 3 e 4 exigem o disco/máquina antiga. Enquanto isso, esta pasta declara a perda em
vez de fingir continuidade.
