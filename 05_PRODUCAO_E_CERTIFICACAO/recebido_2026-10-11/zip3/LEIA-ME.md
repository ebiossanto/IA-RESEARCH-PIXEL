# PIXEL — Esteganografia em Glifos / Cifra Topológica

**Autor da ideia:** Euzebio Soares Dos Santos
**Organização desta pasta:** 03/10/2026
**Conteúdo:** 42 arquivos — 23 `.md` (incluindo este índice), 18 `.py`, 1 `.json`.
Organizado em 4 etapas: `01` início → `02` meio → `03` provas → `04` plano até a conclusão.

> Esta pasta é uma **cópia de trabalho organizada**. Os arquivos originais (antes da reorganização)
> continuam intactos em `C:\Users\Euzébio Soares\Desktop\Desktop\Imaginação\Cifra\`,
> `E:\Users\Euzebio\Desktop\projetos\Imaginação\Cifra\` e `C:\Users\Euzébio Soares\Downloads\Downloads\`.

---

## O que é o projeto

Introduzir uma mensagem dentro da própria mensagem usando **pixels dos caracteres** e outras
**características do texto** (geometria Bézier, inclinação da haste, espessura do traço,
grafos de adjacência, homologia persistente). A investigação se dividiu em **três frentes**:

| Frente | Nome | Ideia | Veredito atual |
|---|---|---|---|
| **A** | ΔH-KEM | KEM pós-quântico + transporte topológico de estado | **Refutada em parte** pela própria auditoria: a camada topológica *não* acrescenta confidencialidade além de KEM + AEAD + hash de transcrição. Vale como exercício de engenharia *stateful* |
| **B** | Glifos / Bézier | Modulação geométrica nos vetores de controle da fonte, extração por centroide subpixel | **Linha principal e mais promissora.** A ideia geral *não é nova* (FontCode, AutoStegaFont); a originalidade defendável está no codec geométrico determinístico + codebook otimizado |
| **C** | Alçapão / RIC | Síndromes persistentes e Código de Incidência Relacional em grafos extraídos de imagens | **Experimental.** Código funcional, mas a rotação ≥ 10° quebra a decodificação e a "equivariância de 100%" inicial foi contestada |

---

## Estrutura — início, meio e fim

```
PIXEL\
├── LEIA-ME.md                      ← este índice
│
├── 01_INICIO_Origem\               ← DE ONDE VEIO (4 arquivos)
├── 02_DESENVOLVIMENTO\             ← O QUE FOI CONSTRUÍDO (frentes A, B, C + material bruto)
├── 03_PROVAS_e_RESULTADOS\         ← O QUE ESTÁ PROVADO/TESTADO (3 arquivos)
└── 04_PLANO_ATE_A_CONCLUSAO\       ← O QUE FAZER ATÉ TERMINAR (4 arquivos)
```

### `01_INICIO_Origem\` — a semente e as primeiras versões

| Arquivo | O que é |
|---|---|
| `Idéia   Criptografia por Deformação Topológica Dinâmica.md` | O **estímulo original**: a ideia ingênua "espaço deformado + grão de areia". Tese que depois foi refutada |
| `Idéia   Criptografia por Deformação Topológica Dinâmica 2.md` | Primeira versão técnica (17 seções). Prova a Proposição 1 (deformação pública não agrega segurança). Termina **cortado no meio** |
| `cifre estudar projeto.md` | Conversa de origem da frente B (Google AI Studio): as 3 inovações e os 4 desafios apontados |
| `projeto_cifra_topologica.md` | Primeira proposta formal da frente B: 3 eixos de modulação + extração por centroide. **Superado** pelo documento V1 de 04 |

### `02_DESENVOLVIMENTO\A_DH-KEM\` — frente A (documentos correntes)

| Arquivo | Papel | Status |
|---|---|---|
| `DeltaH_KEM_continuacao_tecnica_v0.2.md` | Especificação formal principal (20/09/2026, 34 seções) | **Referência técnica**, com erratas E1/E2 da auditoria |
| `DeltaH_KEM_adendo_desenvolvimento_v0.3.md` | Decisões de engenharia: `sessionID`, nonce por `HKDF-Expand`, reserva transacional, testes | **Vigente** — em conflito, **substitui** a v0.2 |
| `DeltaH_KEM_arquivo_de_continuidade_e_desenvolvimento.md` | Índice conceitual e registro de decisões (v1.0) | **Vigente** — resumo executivo da frente A |

> ⚠️ A **fórmula de nonce correta** é a do adendo v0.3 §6 / arquivo v1.0 §14:
> `N_j = Expand(M_j, "DeltaH/nonce/v1" ‖ sessionID ‖ direction ‖ u32(epoch) ‖ u64(j) ‖ h_{j-1}, L_N)`.
> **Não** usar `Trunc_n(KDF(...))` (reprovado).

### `02_DESENVOLVIMENTO\B_Glifos\` — frente B (linha principal)

| Arquivo | Papel |
|---|---|
| `cifra_esteganografica_topologica_glifos.md` | **Documento-mãe**: problema, modelo de ameaça, pipeline KeyGen/Embed/Extract, trabalhos relacionados |
| `Espaço dos glifos pixel.md` | Formalismo: janelas 3×3, ação livre de F₂ʳ, 5 teoremas, critério de robustez `2ε < δ_min` |
| `Cifra Alçapao pixel.md` | Especificação do alçapão de suporte (sintaxe Π_TS: KeyGen/Embed/Extract) |
| `Recuperação Reversa.md` | Pipeline de decodificação + classe `TopologicalGlyphDecoder` em Python |
| `Trabalhos Relacionados e Originalidade.md` | Seção de trabalhos correlatos — **começa com "Completar com pesquisa profunda"** (pendente) |
| `prototipo_centroides_bezier.py` | Protótipo que gerou a evidência numérica do projeto (Δ do centroide para p = 0…8 px) |

### `02_DESENVOLVIMENTO\C_Alcapao_RIC\` — frente C

| Arquivo | Papel |
|---|---|
| `Ideia_ RIC, Código de Incidência Relacional.md` | Conceito: RIC, distância de incidência `d_I`, código corretor `t = ⌊(d_min−1)/2⌋` |
| `RIC_Documento_Desenvolvimento.md` | Diário de desenvolvimento (20–21/09): rotas A e B rejeitadas |
| `ric\` (17 arquivos `.py`) | Código Python: `graphs.py` (distância de incidência), `topology.py` (números de Betti), `alphabet.py`, `image_test.py`, `main.py`, testes de estabilidade/equivariância |

### `02_DESENVOLVIMENTO\_brutos\` — material de apoio (não é documento)

| Arquivo | O que é |
|---|---|
| `Cifra.md` (142 KB) | **Dump bruto** da conversa de engenharia da frente A: algoritmo completo, SQL, outbox, triggers. Duplicata de bloco removida (era o errata **E9**); ainda contém artefatos de interface (números de linha, rótulos `SQL`/`Plain Text`, LaTeX triplicado). Consultar **apenas** para o detalhe SQL/outbox |
| `Topologia e mensagem.md` | Transcrição bruta de conversa (5.695 linhas) sobre operadores de embedding |
| `cifra-al-ap-o-e-topologia-pixel.json` | Exportação da sessão de desenvolvimento (21–22/09/2026, 165 mensagens, 10 prompts) |

### `03_PROVAS_e_RESULTADOS\` — o que está assentado

| Arquivo | Papel |
|---|---|
| `Sintese_Rigorosa_e_Provas.md` | **Documento mais autoritativo.** Auditoria com rótulos `[DEF] [PROP] [COND] [HIP] [ENG] [ERRATA]`, separa as construções A/B/C, dá as provas e a errata **E1–E10**. É a referência para decidir o que pode ser alegado |
| `RIC_Relatorio_Codificacao_e_Continuidade.md` | **Resultado experimental vigente da frente C** (21/09): rotação ≥ 10° falha; abordagens A e B não funcionaram em imagens. Substitui os relatórios anteriores |
| `RIC_Resultados_Regenerados.md` | **Números da frente C regenerados do código** (03/10): enumeração, distância, alfabeto `d_min=5`, canal (51,4% a 3 erros), equivariância (41,8% vs 100%), estabilidade por 5 seeds e **errata R1**. Substitui os dois relatórios apagados |

### `04_PLANO_ATE_A_CONCLUSAO\` — o caminho até o fim

| Arquivo | Papel |
|---|---|
| `CONTINUIDADE_CIFRA_ESTEGANOGRAFIA_GEOMETRICA_V1.md` | **O norte do projeto.** Revisão crítica, nova formulação matemática, 10 fases, 5 experimentos, 5 provas, 5 ataques, critérios S1–S8, checklist de 31 itens, "Registro de decisão V1" |
| `Dicas_de_Desenvolvimento.md` | Roteiro prático: 5 mecanismos (A–E) para prototipar, cronograma de 8 semanas, o que **não** fazer |
| `proximos_passos_v3_novidade_e_patente.md` | **Versão corrente** dos próximos passos: demonstração de novidade, características F1–F10, matriz de anterioridade, WIPO/EPO |
| `proximos_passos_v1_FaseA_e_encoders.md` | Versão anterior (superada), mantida por conter **código único**: `TopologicalGlyphEncoder` e `TopologicalGlyphDisperser` |

---

## Ordem de leitura recomendada

1. **`03_PROVAS_e_RESULTADOS\Sintese_Rigorosa_e_Provas.md`** — primeiro, para saber o que é fato, o que é hipótese e o que foi refutado.
2. **`04_PLANO_ATE_A_CONCLUSAO\CONTINUIDADE_..._V1.md`** — o plano vigente até a conclusão.
3. **`02_DESENVOLVIMENTO\B_Glifos\cifra_esteganografica_topologica_glifos.md`** + `Espaço dos glifos pixel.md` — a linha principal.
4. **`04_PLANO_ATE_A_CONCLUSAO\proximos_passos_v3_novidade_e_patente.md`** — o que fazer a seguir.
5. Só então as frentes A (`A_DH-KEM\`) e C (`C_Alcapao_RIC\`), se necessário.

---

## O que foi apagado nesta reorganização (5 arquivos)

Todos foram verificados **byte a byte (SHA-256)** contra os backups antes da remoção.

| Arquivo apagado | Motivo |
|---|---|
| `Metodologia Matemática.md` | Vazio — 1 byte (`"d"`) |
| `proximos  passos 2.md` | Duplicado: ~99% do conteúdo está no `proximos passos 3` |
| `cifre estudar projeto.pdf` | Duplicata do `.md` (95% dos 6-gramas idênticos) |
| `RIC_Resultados_Experimentais.md` | Superado e **contradito** pelo relatório de 21/09 ("100% de equivariância" não se confirma em imagens) |
| `RIC_Resultado_Imagens.md` | Superado pelo relatório de 21/09 |

**Correções aplicadas:** `Cifra.md` deduplicado (9.408 → 8.966 linhas, errata E9) e
`ric\run_image_test.py` com caminho antigo hardcoded corrigido para usar o diretório do próprio script.

**Recuperação (03/10):** os números únicos dos dois relatórios RIC apagados foram
**regenerados a partir do código** e estão em
`03_PROVAS_e_RESULTADOS\RIC_Resultados_Regenerados.md` — todos reproduziram
exatamente (51,4% a 3 erros; 41,8% vs 100% na equivariância), com **errata R1**
sobre a média da distância. Nada depende mais do disco externo.

**Limpeza da pasta de origem (03/10):** os mesmos 4 `.md` e o `__pycache__` também
foram removidos de `...\Desktop\Imaginação\Cifra\pesquisa cifra\`; a verificação
SHA-256 confirmou backup idêntico no disco `E:\` antes da remoção.

---

## Como executar o código

```powershell
# Requisitos: Python 3.12 + numpy + Pillow (+ matplotlib para gráficos)
cd "PIXEL\02_DESENVOLVIMENTO\C_Alcapao_RIC\ric"
python main.py -n 5 -q 8 --seed 42      # experimento abstrato (grafos) — verificado OK
python run_image_test.py                # experimento com imagens (lento: 100 trials)

cd "..\..\B_Glifos"
python prototipo_centroides_bezier.py   # evidência numérica do centroide subpixel
```

Os imports são absolutos: os scripts precisam ser executados **com o cwd dentro de `ric\`**.
Os relatórios citam caminhos antigos (`C:\Users\Euzebio\Desktop\Imaginação\...`) — o local atual é `PIXEL\02_DESENVOLVIMENTO\C_Alcapao_RIC\ric`.

---

## Estado do trabalho e próximo passo concreto

**Provado / assentado** (ver `Sintese_Rigorosa_e_Provas.md`): construções formais da frente B
(ação livre de F₂ʳ, torsor, bottleneck exata, robustez `2ε < δ_min`), correção de ida e volta da
frente A, errata E1–E10. **A construção B (glifos) é o que vale seguir;** a C (alçapão/RIC) é
hipótese ainda em teste e a A ficou apenas como exercício de engenharia.

**Não demonstrado** (não alegar): indistinguibilidade esteganográfica, robustez a JPEG/impressão,
post-compromise secrecy, novidade patenteável.

**Próximo passo concreto** (item 47 do documento V1): construir o **protótipo de 4 estados**,
medir o limite de separação do codebook e rodar o Experimento A (capacidade) — sem escrever
mais teoria antes de ter esse número. Depois: preencher `Trabalhos Relacionados e Originalidade.md`
com a busca de anterioridade real (FontCode, AutoStegaFont, Soliton, Claycodes, Algebric Distortion).

**Nada em produção sem auditoria.**
