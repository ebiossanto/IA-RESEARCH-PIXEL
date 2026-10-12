# PIXEL — Registro de execução

**Data:** 2026-10-11  
**Ambiente:** Ubuntu Sandbox  
**Python:** 3.12.3

| ID | Comando | Resultado | Artefato |
|---|---|---|---|
| T-001 | `python3 -m unittest -v` | 3 testes aprovados | `evidence/unit-tests.txt` |
| P-001/P-002 | `python3 pixel_cli.py prove --vertices 4` | 64 grafos; 24 permutações por grafo; todas as alegações `PASS` | `evidence/ric-proof.json` |
| I-001 | `python3 pixel_cli.py manifest --root . --output evidence/MANIFEST.json` | 17 arquivos; manifesto `PASS` | `evidence/MANIFEST.json` |

**SHA-256 do manifesto:** `173a2fa9bb67fcb77b7aa581f607b29d25e3a523c5a57371917b4173b9a41401`

O manifesto exclui `MANIFEST.json`, `.git`, `__pycache__` e arquivos `.pyc` para evitar circularidade e ruído de execução.
