# Recuperando e reconstruindo as fontes perdidas do codec (fronteira B)

**Autor:** agente de desenvolvimento · **Data:** 2026-10-12 · **Status:** análise +
proposta executável

> Contexto: os fontes `.py` de `02_DESENVOLVIMENTO/B_Glifos/codec_glifos/` não existem
> mais no disco nem no git; restou só bytecode (`__pycache__/*.cpython-312.pyc`). Este
> documento descreve **como** a recuperação foi feita, **quão fiel** ela é, **onde ela
> termina** e **como reconstruir fonte legível auditável** a partir daqui.

---

## 1. O que se recuperou e o que não

| Artefato | Estado | Prova |
|---|---|---|
| 8 módulos do pacote `codec_glifos` | bytecode restaurado, importa e roda | `evidencias/recuperacao_codec_restore_2026-10-12.json` |
| suíte de testes | restaurada e executável | `03_PROVAS_e_RESULTADOS/execucoes/codec_{recuperado,rigor}_2026-10-12.junit.xml` |
| **fonte legível `.py`** | **perdida** — não recuperável por bytecode | — |
| 1 teste histórico (`test_canonicizacao_reduz_rotacao_a_mesmo_phi`) | perdido (não está no `.pyc`) | `.pytest_cache/v/cache/nodeids` (24) vs testes restaurados (23) |

O `.pyc` **não contém** comentários, nomes de variáveis locais descartados, docstrings de
funções cujo doc foi otimizado fora, nem formatação. Portanto "recuperar o fonte" a partir
de `.pyc` é **descompilação**, com perda garantida — não uma restauração bit-a-bit.

## 2. Como a recuperação foi feita (reproduzível)

`scripts/recupera_codec_pyc.py` tem três modos:

```powershell
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --check     # valida magic + sha256
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --restore    # grava *.pyc ao lado
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --dis        # emite dis legível
```

1. **`--check`** confere o cabeçalho de cada `.pyc` contra o magic do CPython 3.12
   (`cb0d0d0a`) e calcula SHA-256 do bytecode. Um `.pyc` de outra versão seria rejeitado,
   não importado às cegas.
2. **`--restore`** grava uma cópia *sourceless* (`codec_glifos/modulo.pyc`) — layout que o
   Python importa nativamente — preservando o original intacto em `__pycache__/`.
3. **`--dis`** produz `evidencias/dis/*.dis.txt`: o despejo `dis` completo de cada módulo.
   É isso que permite auditar o comportamento **sem** confiar no binário.

**Como falsear:** qualquer divergência de hash entre `__pycache__` e a cópia restaurada
faz `--restore` reportar `hash_identico: false`; o magic errado aborta o modo `--check`.

## 3. Quão fiel é a recuperação — e como foi provada

A prova de fidelidade não é "importou e rodou"; é **a suíte de testes do próprio codec**:

| Execução | Resultado | Evidência |
|---|---|---|
| `pytest test_recuperado_pytest.py -v -rs` | 20 passed, 3 skipped (234 s) | `execucoes/codec_recuperado_2026-10-12.{log,junit.xml}` |
| `PIXEL_RIGOR=1 pytest …` | 23 passed (711 s) | `execucoes/codec_rigor_2026-10-12.{log,junit.xml}` |

Os 3 *skips* são condicionais a `PIXEL_RIGOR=1` (código do próprio módulo). Ou seja: os
8 módulos recuperados passam no contrato funcional que eles mesmos documentam — round-trip
de bytes/símbolos, correção de erros RS, GF(256), canonicização, composição/segmentação.

**Limite dessa prova:** testes verdes provam *conformidade com os testes*, não que o
código é seguro ou correto em geral. `scripts/auditoria_codec.py` existe exatamente para
atacar as propriedades que os testes não cobrem (ver `REVISAO_CRIPTOGRAFICA_E_SEGURANCA.md`).

## 4. Da bytecode para fonte legível auditável — método

Objetivo: reescrever `.py` legível, **sem inventar comportamento**. Regra de ouro: *toda
linha reescrita tem que ser sustentada por evidência* (`dis` + teste + medição).

### Passo 1 — levantamento estático por módulo
Para cada módulo, extrair de `dis`:
- assinaturas de funções (argumentos, defaults, `kwonly`);
- constantes literais (números, strings, `None`) — ex.: parâmetros do Reed-Solomon;
- chamadas a módulos externos (`numpy`, `PIL`, `cryptography`) — revela as primitivas usadas;
- blocos `try/except`, `raise`, `return` — o grafo de controle do erro.

Isso é exatamente o conteúdo de `evidencias/dis/*.dis.txt`.

### Passo 2 — reescrita guiada por teste (golden tests)
Reescrever uma função, rodar a suíte, comparar. A suíte (23 casos) é o *oráculo*: se a
reescrita divergir, um teste vermelho acusa. Iterar por módulo na ordem das dependências:
`gf256 → reedsolomon → bezier → carateristicas → codebook → canal → codec → experimentos`.

### Passo 3 — prova de equivalência comportamental (diferencial)
Antes de substituir o `.pyc` recuperado pelo `.py` reescrito, rodar **os dois** sobre as
mesmas entradas e comparar saídas:

```powershell
# esboço: para cada entrada (glifo, delta, mensagem, semente):
#   saída_bytecode == saída_reescrito  byte a byte
```
Divergências novateis devem ser documentadas em errata, nunca silenciosas.

### Passo 4 — descompilação assistida (opcional, com cautela)
Ferramentas como `decompyle3`/`uncompyle6` cobrem até CPython ~3.8; para 3.12 o suporte é
parcial. Servem como **rascunho** do Passo 1, nunca como fonte de verdade — o `dis` é a
referência normativa.

## 5. Onde a recuperação termina (lacunas conhecidas)

1. **`test_canonicizacao_reduz_rotacao_a_mesmo_phi`** não está em nenhum artefato. Tem que
   ser reescrito do zero — e, ironicamente, ele aponta para o defeito real que hoje está
   confirmado (rotação não é tolerada; ver `RECUPERACAO_DE_MATERIAIS_2026-10-12.md` §4.1).
2. **Comentários/docstrings otimizados** do bytecode original: perdidos. A documentação a
   partir daqui é a nova, gerada desta análise.
3. **`.pyc` de outra versão do CPython**: não processável por este script (magic não bate).

## 6. Recomendação de repositório a partir daqui

- Versionar **tanto** o `.py` reescrito (Passo 2) **quanto** o `.pyc` de referência, até a
  prova diferencial (Passo 3) passar limpa em toda a suíte.
- Congelar `evidencias/dis/*.dis.txt` como artefato assinado (a cadeia de custódia em
  `scripts/cadeia_custodia.py` já cobre esse formato).
- Enquanto só houver `.pyc`, o pacote é **executável mas não auditável linha a linha**;
  isso deve constar em qualquer alegação — é um dos bloqueadores de certificação
  (ver `CRITERIOS_FORMAIS_DE_CERTIFICACAO.md`, Gate 0).
