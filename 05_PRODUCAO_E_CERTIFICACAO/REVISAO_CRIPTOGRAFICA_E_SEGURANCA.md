# Revisão criptográfica e de segurança — codec de glifos (frente B)

**Versão:** 0.1 · **Data:** 2026-10-12 · **Classificação:** auditoria **interna**,
reproducível — **não** é revisão independente

> **Limites declarados deste documento.** Quem executa é o próprio desenvolvedor do
> repositório; o objeto analisado é um pacote que **só existe como `.pyc` recuperado**
> (fontes `.py` perdidos — ver `03_PROVAS_e_RESULTADOS/RECUPERACAO_DE_MATERIAIS_2026-10-12.md`);
> a chave de assinatura da cadeia de custódia é auto-emitida. Nada aqui substitui revisão
> criptográfica por terceiro (Gate 0 em `CRITERIOS_FORMAIS_DE_CERTIFICACAO.md`).

---

## 1. Arquitetura criptográfica efetiva

Fluxo extraído do próprio docstring do módulo `codec` (`evidencias/dis/codec.dis.txt`) e
confirmado pelas assinaturas observadas no bytecode:

```
codificar:
  mensagem ── CRC-32 ──────────────── detecção de corrupção residual (redundância barata)
          └─ HKDF-SHA256("PIXEL-v1/cifra") ─ chave de sessão
          └─ AES-256-GCM (nonce 12 B, AAD "PIXEL-v1") ─ confidencialidade + autenticidade
             stream = nonce(12) ‖ len_ct(2) ‖ ciphertext ‖ tag(16)
          └─ Reed-Solomon sobre GF(2^8) — paridade `nsimbolos_paridade=32`, `k_rs=32`
             ⇒ palavra (64,32), t = 16 erros de símbolo por bloco
          └─ mapeamento M-ário (M=4 ⇒ 2 bits/glifo) ─ constelação nominal
          └─ rasterização Bézier ⇒ página de glifos (PNG)

decodificar (espelho):
  página ─ segmentar ─ extrair φ ─ classificar (Mahalanobis) ─ símbolos
        ─ RS (corrige ≤ t) ─ bytes ─ AES-GCM (a TAG decide) ─ CRC ─ mensagem
```

| Primitiva | Implementação | Origem |
|---|---|---|
| KDF | HKDF-SHA256, salt/info fixos ("PIXEL-v1/cifra") | biblioteca `cryptography` (50.0.2) |
| AEAD | AES-256-GCM, nonce de 12 B, AAD fixa "PIXEL-v1" | biblioteca `cryptography` |
| FEC | Reed-Solomon sobre GF(256), (64,32), t=16 | **código próprio** (`gf256.py`, `reedsolomon.py`) |
| Primitivas de grupo/curva | nenhuma implementada | — |
| Aleatoriedade | `os.urandom` para nonce padrão (CSPRNG do SO) | stdlib |

**Observação importante (limitação auto-declarada):** o próprio docstring do módulo diz que
o codec "não é steganografia indistinguível, não garante robustez a impressão/JPEG
(caracterização apenas), não é 'nova cifra' criptográfica — a primitiva de confidencialidade
é AES-GCM padrão". Este documento **confirma** essas limitações por execução (§4–§6).

## 2. Modelo de ameaças (o que se defende / o que não se defende)

| Ameaça | Defesa | Estado |
|---|---|---|
| Leitura da mensagem sem chave | AES-256-GCM com chave derivada por HKDF | ✅ A-03 (chave errada nunca devolve mensagem) |
| Alteração da página (malição) | tag GCM + CRC-32 | ✅ A-04/A-05 |
| Corrupção acidental do canal | Reed-Solomon t=16 por bloco | ✅ A-12/A-13 (ver §4) |
| Colapso total do canal (lixo) | RS + tag → rejeição explícita | ✅ A-06 |
| **Observador que só vê a página** | — | ❌ **não defendido**: A-09 refuta indistinguibilidade (achado ALTO) |
| Rotação/skew da página | canonicização PCA + codebook | ❌ **C-03**: recusa do RS a partir de 1° (`ensaio_rotacao_glifos.py`) |
| Impressão/escaneamento real | — | ❌ apenas simulação (`impressao_*_sim`) |
| Canais laterais de tempo | — | ❌ não medido (§6) |
| Comprometimento da chave | rotação de chave | ❌ sem política definida |

## 3. Propriedades testadas (itens A-01 … A-13)

Cada item é uma **afirmação falsificável** com método explícito; o script
`scripts/auditoria_codec.py` tenta derrubá-la e grava veredito + detalhe em
`evidencias/auditoria_codec_<data>.json`. Exit code ≠ 0 se houver FAIL, REFUTADO,
NAO_EXECUTADO ou achado de severidade ALTO.

| ID | Afirmação | Método |
|---|---|---|
| A-01 | `decodificar(codificar(m, chave), chave)` devolve `m` exatamente | 3 mensagens de tamanhos distintos, nonce fixo |
| A-02 | mesma chave + mesma mensagem + mesmo nonce ⇒ mesmos bytes de página | comparação byte a byte de duas codificações |
| A-03 | com chave errada o codec nunca entrega mensagem errada em silêncio | dois métodos de classificação + exceção |
| A-04 | página truncada é rejeitada (falha fechada) | corta 40% da largura e decodifica |
| A-05 | adulteração local não produz mensagem falsa | inverte faixa de 8 linhas |
| A-06 | imagem aleatória nunca decodifica como mensagem válida | 400×400 de ruído uniforme (seed fixa) |
| A-07 | HKDF separa domínios (enc ≠ mac) e é determinística | deriva duas vezes com a mesma mestra |
| A-08 | reuso de nonce não faz duas mensagens colidirem | codifica "AAA"/"BBB" com o mesmo nonce |
| A-09 | página codificada não é separável da controle por estatística trivial | massa de tinta em 4 pares msg/controle |
| A-10 | mensagem acima da capacidade falha **antes** de rasterizar | 20.000 B com guarda de 50 rasterizações |
| A-11 | GF(256): `a·inv(a)=1` e soma = XOR para todo par | varredura exaustiva 256×256 |
| A-12 | RS corrige `t=16` erros em (64,32) | 200 palavras com 16 erros injetados |
| A-13 | acima de t, RS não devolve palavra errada em silêncio | 50 palavras com 17 erros |

## 4. Resultados

> **A tabela abaixo é gerada a partir de `evidencias/auditoria_codec_2026-10-12.json`.**
> Enquanto o JSON não existir, considere os itens como **não verificados por esta execução**
> (a versão anterior a 12/10 já rodou A-01…A-11; o JSON definitivo é o da execução final).

Execução de 2026-10-12 (config padrão do `codec.Config`): **13 itens — 11 PASS, 0 FAIL,
2 REFUTADOS**; tempo total 657 s; exit code 1 (há achado ALTO + itens REFUTADOS).

| ID | Veredito | Detalhe observado |
|---|---|---|
| A-01 | **PASS** | 3/3 mensagens (`P`, `PIXEL`, 56 B) retornam idênticas |
| A-02 | **PASS** | SHA-256 das duas páginas idênticos; nonce honrado (`nonces_iguais=True`) |
| A-03 | **PASS** | chave errada rejeitada em **ambos** os métodos (Mahalanobis e euclidiano) |
| A-04 | **PASS** | `ok=False`, diagnóstico `sobra de 3 glifos (alinhamento M-ário)` — rejeição estruturada |
| A-05 | **PASS**\* | nenhuma mensagem falsa — porém a rejeição veio como **`MemoryError`** (ver §5, D-05) |
| A-06 | **PASS** | ruído uniforme 400×400 → `ok=False` |
| A-07 | **PASS** | `enc ≠ mac` e derivação estável entre chamadas |
| A-08 | **PASS** | API honrou o nonce explícito; páginas de "AAA" e "BBB" distintas |
| A-09 | **REFUTADO** | massa de tinta **disjunta**: 441.276 (mensagem) vs 415.143 (controle) → achado **ALTO** |
| A-10 | **REFUTADO** | 51 rasterizações antes do corte (limite 50) → não há fail-fast → achado **BAIXO** |
| A-11 | **PASS** | GF(256) exaustivo 256×256: 0 falhas (0,02 s) |
| A-12 | **PASS** | RS (64,32), t=16: 0 falhas em 200 palavras com 16 erros |
| A-13 | **PASS** | 17 erros: **50/50 rejeitados, 0 falsos positivos** |

\* A-05 satisfaz a afirmação ("nunca entrega mensagem falsa") mas por exceção crua
(`MemoryError`) em vez de rejeição estruturada — classificado como defeito D-05 na §5.

**Como falsear:** `03_PROVAS_e_RESULTADOS/execucoes/auditoria_codec_2026-10-12.log` +
`.venv\Scripts\python.exe scripts\auditoria_codec.py` — **executado duas vezes** em 12/10
(657 s e 586 s) com os **mesmos 13 vereditos** e os mesmos achados; A-11/A-12/A-13 usam
seed fixa `20261011`.

> **Nota de execução (transparência):** **dois** processos legados em background (versões
> antigas do script, lançados antes das correções) sobrescreveram o `.log` no mesmo
> caminho — o segundo deles depois do selo final. A cadeia pegou: `verificar --tudo` foi
> para exit 1 apontando o arquivo alterado, e `git checkout --` restaurou os bytes exatos
> do commit (árvore limpa, exit 0 de novo). O JSON nunca foi afetado (só é escrito no fim
> da execução, e os jobs legados morreram antes). **Isto é a cadeia de custódia sendo
> falseada e passando**: alteração não autorizada de evidência assinada foi detectada em
> minutos e revertida com prova. Lição registrada: caminhos de log devem ser únicos por
> execução (`--data`/carimbo), não reutilizados.

## 5. Achados e severidade

| Sev | Item | Achado | Consequência prática |
|---|---|---|---|
| **ALTO** | A-09 | uma estatística ingênua (soma de tinta) **separa** página esteganográfica de página de controle | **não afirmar indistinguibilidade**; qualquer análise que só olhe massa de tinta acha a mensagem |
| **BAIXO** | A-10 | não há checagem de capacidade antes da rasterização: `codificar(20.000 B)` começou a rasterizar ~160 mil glifos até o harness cortar | CPU/memória lineares no tamanho da mensagem (DoS se a mensagem vier de usuário sem limite) |
| **ALTO** | C-03 | rotação ≥ 1° derruba o bloco RS (saneamento θ=0 válido) | robustez a rotação **não pode ser alegada**; ver `evidencias/ensaio_rotacao_glifos_2026-10-12.json` |
| MÉDIO | D-05 | `ruido_sigma0.06` **e o item A-05** fazem o decodificador alocar 11,3 GiB (caixa 38932×38932) → `MemoryError` | segmentação produz uma região gigante e a canonicização rotaciona a página inteira; rejeição por exceção crua em vez de estruturada |
| MÉDIO | D-06 | `sal_e_pimenta_2%` lança `ValueError: glifo sem tinta (M00 ≈ 0)` | exceção não tratada no fluxo de decodificação (deveria virar rejeição estruturada) |
| MÉDIO | D-07 | `impressao_laser_sim` é **não determinístico**: 3 execuções idênticas ⇒ 3 resultados distintos (`n_glifos` = 6, = 7, e `MemoryError`) | evidências desse canal não se reproduzem; a matriz histórica (512 glifos) também não bate com a focada |
| INFO | — | docstring do próprio módulo já desmonta as alegações de indistinguibilidade/robustez | alinhamento entre código e documentação ✓ |

## 6. O que **não** foi testado (escopo aberto)

1. **Canais laterais de tempo** (medir `decodificar` com entradas adversariais).
2. **Steganalanálise estatística ampla** (chi-quadrado, RS Analysis, análise de passos,
   SVM sobre textura) — A-09 só cobre a estatística mais grosseira.
3. **PSNR/SSIM/capacidade perceptiva** das páginas.
4. **Impressão real** (impressora + scanner físicos): hoje existe apenas simulação.
5. **Comportamento sob chave comprometida** (forward secrecy) — inexistente por design.
6. **Revisão humana do bytecode** item a item (o `dis` está em `evidencias/dis/` para isso).

## 7. Dependências de terceiro (o que esta auditoria não pode dar)

| Dependência | Por quê | Situação |
|---|---|---|
| Revisão criptográfica independente | quem executa é o mantenedor | ❌ não contratada |
| Chave/assinatura por autoridade externa | chave da cadeia de custódia é auto-emitida | ❌ |
| Laboratório acreditado (ISO/IEC 17025) para os canais | ensaio de impressão exige hardware e laudo externo | ❌ |
| Fonte legível `.py` | auditoria linha a linha exige fonte | ❌ (só `.pyc`) |

## 8. Recomendações (ordenadas por impacto)

1. **Corrigir rotação (C-03)** — é a alegação mais citada e a mais frágil.
2. **Tratar exceções de decodificação** (D-05, D-06) como rejeição estruturada, com corte
   de memória prévio na segmentação (limitar a maior caixa a, ex., 4× o tamanho de página).
3. **Fechar A-09** com decisão explícita: ou remover a alegação de indistinguibilidade de
   todo o material público, ou redesenhar a modulação (p. ex. igualar a massa de tinta por
   construção) e reexecutar A-09.
4. **Tornar os canais `impressao_*` determinísticos** (seed explícita) para evidência
   reproduzível.
5. Contratar revisão independente (Gate 0) **antes** de qualquer texto externo.
