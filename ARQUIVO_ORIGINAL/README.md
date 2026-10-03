# ARQUIVO ORIGINAL — arquivos que existiam apenas localmente

**Branch:** `arquivo/original` · **Data:** 03/10/2026

Esta pasta guarda os **6 arquivos do projeto PIXEL que nunca entraram no histórico
dos branches `main`/`dev`** — existiam apenas no computador do autor. Foram movidos
para cá antes de limpar a máquina, para que **nada se perdesse**.

> **Este branch é só de arquivo.** Não é a linha de desenvolvimento. O projeto vive em
> `main` / `dev`; este conteúdo **não deve ser mesclado**.

## Conteúdo

| Arquivo | Tamanho | Situação |
|---|---|---|
| `Cifra.md` | 147.714 B | **Versão original**, anterior à deduplicação. A versão limpa (9.408 → 8.966 linhas, errata E9) está em `02_DESENVOLVIMENTO/_brutos/Cifra.md` |
| `pesquisa cifra/Alçapão/RIC_Resultados_Experimentais.md` | 7.479 B | Relatório de 20/09. **Contradito** pelo de 21/09. Números únicos **regenerados** em `03_PROVAS_e_RESULTADOS/RIC_Resultados_Regenerados.md` |
| `pesquisa cifra/Alçapão/RIC_Resultado_Imagens.md` | 4.383 B | Relatório de 20/09. **Contradito** (alegava rotação até 30° e σ=20; o de 21/09 mostra falha a 10° e σ≥15) |
| `pesquisa cifra/Alçapão/ric/run_image_test.py` | 4.966 B | Versão **original** com caminho hardcoded quebrado. A corrigida está no branch principal |
| `pesquisa cifra/proximos  passos 2.md` | 21.051 B | **Duplicado**: ~99% do conteúdo está no `proximos passos 3` (verificado por diff de linhas) |
| `pesquisa cifra/Metodologia Matemática.md` | 1 B | **Vazio** (1 byte) |

## Verificações feitas antes da remoção

1. Todos os 6 arquivos foram conferidos **byte a byte (SHA-256)** contra os backups em
   `E:\...\Imaginação\Cifra\` antes de apagar a máquina.
2. Conferência de conteúdo: os conceitos "exclusivos" de `proximos passos 2`
   (`BER(P) < BER(B_j)`, distorção visual, patente, estado da arte) **existem** no
   `proximos passos 3`.
3. Os números únicos dos dois relatórios RIC **reproduziram exatamente** com
   `python main.py -n 5 -q 8 --seed 42` — ver `RIC_Resultados_Regenerados.md`.

## Como recuperar

```powershell
git fetch origin
git checkout arquivo/original
# ou copiar um arquivo pontual:
git show arquivo/original:ARQUIVO_ORIGINAL/Cifra.md > Cifra.md
```
