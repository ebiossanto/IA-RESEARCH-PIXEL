# Lacunas entre os documentos de produção e a verificação executada

**Autor:** agente de desenvolvimento · **Data:** 2026-10-12 · **Status:** análise
falsificável · **§4 preenchido pela execução final** da auditoria
(`evidencias/auditoria_codec_2026-10-12.json`, 13 itens, 657 s, exit 1)

> Objetivo: mapear, de forma auditável, o que os documentos de produção declaram **vs**
> o que os scripts de verificação conseguem provar hoje. Cada linha aponta o comando que
> a produz, para que possa ser repetida e refutada.

---

## 1. Método

A verificação é executável, não opinativa:

| Verificação | Comando | Evidência de saída |
|---|---|---|
| invariantes RIC | `python scripts/ric_verification.py --json` | `evidencias/ric_verification_latest.json` |
| propriedades de segurança do codec | `python scripts/auditoria_codec.py` | `evidencias/auditoria_codec_2026-10-12.json` |
| tolerância a rotação | `python scripts/ensaio_rotacao_glifos.py` | `evidencias/ensaio_rotacao_glifos_2026-10-12.json` |
| cadeia de custódia | `python scripts/cadeia_custodia.py verificar` | exit code + relatório |

Regra: **um documento só pode afirmar o que um destes comandos reproduz**. Onde o comando
não reproduz, o documento tem que abrir errata — e este arquivo lista esses pontos.

## 2. Matriz documento × verificação

| # | Afirmação típica nos documentos | Verificação correspondente | Estado |
|---|---|---|---|
| L-01 | invariantes de contagem/forma do RIC valem | `ric_verification.py` | ✅ reproduzido |
| L-02 | round-trip byte-exato do codec | suíte (`codec_rigor_2026-10-12.junit.xml`) | ✅ 23 passed |
| L-03 | correção de erros Reed-Solomon | `auditoria_codec.py` (A-06/A-12/A-13) | ✅ (ver §4) |
| L-04 | determinismo da codificação (mesma chave+msg+nonce ⇒ mesma página) | `auditoria_codec.py` (A-02) | ✅ PASS (SHA idêntico, nonce honrado) |
| L-05 | falha fechada sob chave errada/adulteração/truncamento | `auditoria_codec.py` (A-03/A-04/A-05) | ✅ (ver §4) |
| L-06 | **tolerância a rotação (canonicização)** | `ensaio_rotacao_glifos.py` | ❌ **REFUTADO** (ver §3) |
| L-07 | robustez a compressão (JPEG/PNG) | matriz de canais (`experimentos.py` + `matriz_canais_foco.py`) | ⚠️ só PNG sem perda passa; JPEG 75/90 ⇒ BER ~0,20 (ver §5) |
| L-08 | robustez a ruído | matriz de canais | ⚠️ só σ=0,01 passa; σ≥0,06 ⇒ `MemoryError` no decodificador (D-05) |
| L-09 | robustez a **impressão real** | — | ❌ só simulação; nenhum hardware no laudo |
| L-10 | fontes auditáveis linha a linha | — | ❌ só `.pyc` (ver §6) |

## 3. Achado crítico — tolerância a rotação é falsa (L-06)

`evidencias/ensaio_rotacao_glifos_2026-10-12.json` (saneamento **válido**):

- θ = 0 (segmentar → recompor, sem girar) ⇒ mensagem `PIXEL` correta, 0 erros RS.
- Rotação **global de 1°** da página ⇒ `Reed-Solomon rejeitou o bloco 0`.
- Rotação **por-glifo** a 1°, 2°, 5°, 10° ⇒ recusa do bloco em **todos** os casos.

Interpretação: a canonicização (PCA/centroide) **não** estabiliza o símbolo o suficiente
para que o classificador Mahalanobis caia no Voronoi correto após rotação. Uma vez que a
taxa de erro por símbolo supera a capacidade do RS (t = 16 por bloco de 32), o decodificador
recusa — corretamente, sem entregar lixo, mas recusa.

**Impacto em produção:** qualquer documento que afirme "robusto a rotação" ou "canonicização
remove rotação" está **errado** e precisa de errata. O defeito é de projeto, não de teste.

**Como falsear este achado:** corrigir o pipeline de canonicização/decodificação e re-rodar
`ensaio_rotacao_glifos.py`; se θ ≥ 1° passar a decodificar, o achado se auto-invalida.

## 4. Auditoria de segurança — resultado da execução final (L-03, L-04, L-05)

Execução de 12/10/2026, config padrão: **13 itens — 11 PASS, 0 FAIL, 2 REFUTADOS**,
657 s, exit 1. Evidência: `evidencias/auditoria_codec_2026-10-12.json` +
`03_PROVAS_e_RESULTADOS/execucoes/auditoria_codec_2026-10-12.log`.

| Afirmação (linha da §2) | Itens | Veredito | Detalhe |
|---|---|---|---|
| L-03 correção RS | A-11, A-12, A-13 | ✅ PASS | GF(256) 256×256 sem falhas; t=16 corrigido em 200/200; 17 erros ⇒ 50/50 rejeitados, 0 falsos positivos |
| L-04 determinismo | A-02 | ✅ PASS | SHA-256 das duas páginas idênticos; a API honra nonce explícito |
| L-05 falha fechada | A-03, A-04, A-05 | ✅ PASS\* | chave errada rejeitada nos 2 classificadores; truncamento ⇒ `sobra de 3 glifos`; adulteração ⇒ nenhuma mensagem falsa — **\*mas** por `MemoryError` crua (defeito D-05) |
| (não listada) indistinguibilidade | A-09 | ❌ **REFUTADO** (ALTO) | massa de tinta disjunta: 441.276 vs 415.143 |
| (não listada) fail-fast de capacidade | A-10 | ❌ **REFUTADO** (BAIXO) | 51 rasterizações antes do corte do harness |

Resumo honesto: **L-03/L-04/L-05 reproduzem**; mas a auditoria expôs duas propriedades que
os documentos **não** declaram como falhas e agora estão registradas como REFUTADAS
(indistinguibilidade, fail-fast). Detalhamento e severidade em
`REVISAO_CRIPTOGRAFICA_E_SEGURANCA.md` §4–§5. Este item é gerado por execução: rerun de
`scripts/auditoria_codec.py` deve reproduzir os vereditos (A-11/A-12/A-13 com seed fixa).

## 5. Canais parciais (L-07, L-08)

Duas execuções complementares:

**Matriz histórica** (`evidencias/experimentos_2026-10-12.json`): 14 canais, **5 corretos**
(`png_sem_perda`, `jpeg_100`, `escala_2x`, `blur_2.5`, `ruido_sigma0.01`), 9 rejeitados.
Rejeições concentram-se em: rotação (confirmado como defeito real, §3); ruído σ alto;
compressão agressiva (JPEG 50/75/90 ⇒ BER ~0,20, acima da capacidade do RS t=16);
**impressão** — apenas simulada; nenhum ensaio com impressora/scanner físico existe.

**Matriz focada de 12/10** (`scripts/matriz_canais_foco.py` →
`evidencias/matriz_canais_foco_2026-10-12.json`, exit 0, controle PNG verde):
8 canais, **1 correto**, 7 em falha/erro — com a equivalência da rotação corrigida
provada contra a original (delta ≤ 1/255 a 1°, 5° e 30°; a 10°/15° há desvio ~0,7 e
**esses ângulos não são usados** na matriz). Achados adicionais desta execução:

| Canal | Resultado |
|---|---|
| `png_sem_perda` | ✅ correto (controle do harness) |
| `jpeg_75` | ❌ RS rejeita o bloco 0 |
| `rotacao_1grau` | ❌ revalidação rejeita (erros > t) |
| `rotacao_5graus` | ❌ `MemoryError` 1,01 GiB **no canal** (mesma classe C-01) |
| `ruido_sigma0.06` | ❌ `MemoryError` 11,3 GiB **no decodificador** (D-05) |
| `sal_e_pimenta_2%` | ❌ `ValueError: glifo sem tinta (M00 ≈ 0)` (D-06) |
| `impressao_laser_sim(_robusta)` | ❌ `MemoryError` 34,5 MiB / 1,25 GiB (D-05) |

Enquanto L-09 não tiver ensaio com hardware, "pronto para impressão" é alegação não
sustentada — e **robustez a JPEG/ruído também não é sustentada**: só o canal sem perda
passa nesta matriz.

## 6. Bloqueadores de certificação decorrentes (L-10)

Recuperar `.pyc` não é o mesmo que ter fonte auditável. A cadeia de custódia
(`scripts/cadeia_custodia.py`) preserva a integridade do artefato, mas **não** transforma
bytecode em fonte. Enquanto o pacote `codec_glifos` for só `.pyc`, ele entra no Gate 0 como
bloqueador (ver `CRITERIOS_FORMAIS_DE_CERTIFICACAO.md`).

## 7. Próximos passos ordenados por custo/benefício

1. **Corrigir rotação (L-06)** — maior déficit funcional; desbloqueia R-5 e parte de R-8.
2. ~~Rodar `auditoria_codec.py` e publicar o JSON~~ — **concluído 12/10** (§4; 11 PASS,
   2 REFUTADOS, exit 1). O que restou: decidir a alegação de indistinguibilidade (A-09).
3. **Ensaio de impressão real (L-09)** — sem ele, nenhum documento de produção pode citar
   impressão como canal validado.
4. **Reconstruir fonte `.py` (L-10)** — método em
   `RECUPERACAO_E_RECONSTRUCAO_DAS_FONTES_PERDIDAS.md`.

Itens detalhados, com critério de aceitação por pendência, em
`PLANO_DE_PENDENCIAS.md` (P-01 … P-14).
