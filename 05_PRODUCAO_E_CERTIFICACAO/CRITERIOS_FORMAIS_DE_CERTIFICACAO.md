# PIXEL — Critérios formais para eventual certificação de terceira parte

**Versão:** 0.1 · **Data:** 2026-10-12 · **Status:** proposta de critérios, **nenhuma
certificação obtida**

> Este documento define *o que teria que ser verdade, e como seria verificado*, antes de
> qualquer alegação de certificação. Ele existe para impedir que "está testado" seja
> confundido com "está certificado". Nenhum item abaixo está cumprido por escrito sem a
> evidência correspondente na última coluna.

---

## 1. Por que não existe "certificação de esteganografia"

Não há esquema de certificação setorial para produtos esteganográficos. Um rótulo
"certificado PIXEL" só pode vir de um de quatro caminhos reais, cada um com requisitos
próprios:

| # | Caminho | Referência normativa | O que valida | Serve para o PIXEL? |
|---|---|---|---|---|
| 1 | Avaliação de segurança de produto (Common Criteria) | ISO/IEC 15408 + ISO/IEC 15446 (guia) e esquema nacional correspondente | afirmações de segurança de ALVO DE AVALIAÇÃO contra um **PPO** (perfil-proteção desejado) | ✅ caminho principal, se houver PPO escrito |
| 2 | Validação de módulo criptográfico | FIPS 140-3 / NIST CMVP (EUA) ou equivalente nacional | apenas o **módulo criptográfico** (aqui: uso de AES-GCM/HKDF da biblioteca `cryptography`) | ⚠️ parcial: valida a dependência, não o codec de glifos |
| 3 | Acreditação de laboratório de ensaio | ISO/IEC 17025 (e ISO/IEC 17065 para o corpo de certificação) | competência do laboratório que **emite** os resultados | 🔶 pré-requisito para acreditá-los |
| 4 | Engenharia/qualidade de software | ISO/IEC 12207 (ciclo de vida), ISO/IEC 25010 (qualidade), ISO/IEC 29119 (testes) | processo e qualidade, **não** segurança | 🔶 apoio, não substitui 1–3 |

**Regra de alegação:** enquanto o caminho 1 (ou 2) não for concluído por organismo
independente, a expressão "certificado" **não pode** aparecer em nenhum artefato do
produto. O que se pode dizer hoje: *"evidência técnica interna reproduzível, não
auditada"*.

---

## 2. Pré-condições bloqueadoras (Gate 0)

Nada avança sem isto. Hoje: **❌ não cumprido**.

| ID | Critério | Como verificar (falseável) | Estado |
|---|---|---|---|
| G-0.1 | Fonte legível do código em análise, versionada | `git ls-files` lista todos os `.py` executados | ❌ codec existe só como `.pyc` recuperado |
| G-0.2 | Suíte de testes reproduzível por terceiro em máquina limpa | clone novo + comando único → 100% verde | 🔶 parcial (funciona, mas por bytecode) |
| G-0.3 | Corpus de imagens fixado **antes** dos ensaios | hash do corpus assinado e datado antes da execução | ❌ inexistente |
| G-0.4 | Cadeia de custódia das evidências operante | `cadeia_custodia.py verificar --tudo` → exit 0 | ✅ implementado em 2026-10-12 |
| G-0.5 | Revisão criptográfica independente contratada | relatório de terceiro com nome/escopo/data | ❌ não contratada |
| G-0.6 | Nenhuma alegação de segurança no material público | varredura de termos proibidos (`seguro`, `inviolável`, `certificado`) | ❌ (depende do material publicado) |

---

## 3. Critérios por área, com método de verificação

### 3.1 Correção funcional (codec glifos/Bézier)

| ID | Critério | Limiar de aceitação | Método | Estado |
|---|---|---|---|---|
| C-1 | Ida e volta exata | 100% das mensagens em 3 tamanhos × 5 seeds | `pytest tests/…` + `auditoria_codec.py A-01` | ✅ interno |
| C-2 | Determinismo especificado | ou byte-idêntico com nonce fixo, **ou** especificação explícita de nonce aleatório | `auditoria_codec.py A-02` | ✅ interno (12/10: SHA idêntico; **API honra nonce explícito**) |
| C-3 | Falha fechada | chave errada, truncamento, lixo e adulteração **nunca** retornam mensagem falsa | `A-03`–`A-06` | ✅ interno |
| C-4 | Correção de erros | RS corrige ≤ t e **rejeita** > t sem sucesso falso | `A-12`, `A-13` | ✅ interno |
| C-5 | Algebra | GF(256) exaustivo 256×256 | `A-11` | ✅ interno |

> "Interno" = executado pelo próprio mantenedor. Para virar critério de certificação, o
> mesmo script tem que rodar **por terceiro**, em ambiente por ele controlado, com o
> resultado assinado.

### 3.2 Robustez de canal (imagem, ruído, rotação, compressão, impressão)

Corpus pré-registrado, seed fixa, número mínimo de ensaios e limiares declarados **antes**
da execução:

| ID | Canal | Ensaio mínimo | Limiar de aceitação | Estado |
|---|---|---|---|---|
| R-1 | PNG sem perda | 10 mensagens × 3 tamanhos | BER = 0, mensagem correta 100% | ✅ já observado |
| R-2 | JPEG q=100 / 90 / 75 / 50 | idem | q≥90: 100%; q=75: ≥95%; q=50: **reportar**, não esconder | ⚠️ parcial (5/14 canais OK) |
| R-3 | Ruido gaussiano σ=0,01/0,03/0,06 | idem | σ=0,01: ≥99%; σ=0,03: ≥90%; σ=0,06: documentar queda | ⚠️ σ=0,01 OK; 0,03 falha; 0,06 `MemoryError` |
| R-4 | Sal e pimenta 1% / 2% | idem | ≥95% | ❌ lança exceção hoje |
| R-5 | Rotação 1°/5°/10°/15° | idem | ≥95% após canonicização | ❌ **C-03: falha já a 1°** (saneamento θ=0 válido; `ensaio_rotacao_glifos.py`) |
| R-6 | Escala 0,5×/2× | idem | ≥95% | ⚠️ 2× OK, 0,5× falha |
| R-7 | Recorte 90% | idem | ≥90% com perda de glifos tratada | ❌ |
| R-8 | **Impressão + escaneamento reais** | ≥30 páginas, 2 impressoras laser, 1 jato de tinta, 2 scanners, 2 resoluções | ≥95% | ❌ só existe **simulação** |
| R-9 | Codificação canônica de página | página nunca deve exceder X px de largura | regra de dimensionamento (linha única de 38.932 px é inaceitável para ensaio) | ❌ |

R-8 é o item que nenhum simulador substitui: por isso a alegação "robusto a impressão"
está **fora do escopo** até haver hardware no laudo.

### 3.3 Criptografia

| ID | Critério | Limiar | Método | Estado |
|---|---|---|---|---|
| K-1 | Primitivas de terceiro | AEAD/KDF de biblioteca reconhecida (`cryptography`), sem cripto própria | revisão de código | ✅ (a menos que se use GF/RS *como* primitiva de segredo — não usa) |
| K-2 | Separação de domínios de chave | enc ≠ mac, determinística | `A-07` | ✅ interno |
| K-3 | Política de nonce | sem reuso; documentada; testada | `A-08` | ⚠️ parcial (12/10: API **honra** nonce explícito — A-02/A-08 PASS — mas nada impede o chamador de reusar um nonce) |
| K-4 | Chaves | geração criptográfica, armazenamento fora do repositório, rotação definida | inspeção de artefatos | 🔶 para evidência: chave privada fora do repo; **produto**: sem gestão de chaves definida |
| K-5 | Revisão independente | relatório de terceiro com achados e reteste | contrato externo | ❌ |
| K-6 | Testes de canal lateral | timing sobre decodificação com entradas adversariais | harness estatístico | ❌ |

### 3.4 Evidência e cadeia de custódia

| ID | Critério | Método | Estado |
|---|---|---|---|
| E-1 | Hash SHA-256 de todo artefato | `cadeia_custodia.py manifesto` | ✅ |
| E-2 | Encadeamento entre manifestos | `prev_hash` + verificação `--tudo` | ✅ |
| E-3 | Assinatura digital | Ed25519, chave privada fora do repo | ✅ |
| E-4 | **Independência da assinatura** | assinatura de terceiro/autoridade externa + carimbo de tempo | ❌ (auto-assinada) |
| E-5 | Armazenamento imutável | cópia em WORM/serviço externo com data | ❌ |
| E-6 | Testes de falsificação da cadeia | `pytest tests/test_cadeia_custodia.py` (9 testes) | ✅ |

### 3.5 Governança de alegação

| ID | Critério | Método | Estado |
|---|---|---|---|
| L-1 | Matriz "pode alegar / não pode alegar" versionada | documento revisado por terceiro | 🔶 existe em rascunho |
| L-2 | Rastreabilidade exigência → evidência | Seção 4 abaixo | ✅ neste documento |
| L-3 | Erratas publicadas quando um número escrito é refutado | `verifica_teoria_estrutural.py` (exit 1 = errata aberta) | ✅ 3 erratas abertas |

---

## 4. Matriz de rastreabilidade (exigência → evidência)

| Exigência | Evidência no repositório | Comando de verificação | Cobertura |
|---|---|---|---|
| Código de glifos existe e roda | `codec_glifos/*.pyc`, `evidencias/dis/*.txt` | `recupera_codec_pyc.py --check` | fonte legível ❌ |
| Suíte verde | `execucoes/codec_recuperado_*`, `codec_rigor_*` | `pytest …` (±`PIXEL_RIGOR=1`) | ✅ |
| Propriedades de segurança | `evidencias/auditoria_codec_2026-10-12.json` | `auditoria_codec.py` | interno |
| Canais de imagem | `evidencias/experimentos_2026-10-12.json` | `experimentos.py` | 14 canais, **5 corretos / 9 falham** |
| Canais focados + equivalência da rotação | `evidencias/matriz_canais_foco_2026-10-12.json` | `matriz_canais_foco.py` | 8 canais, **1 correto** (PNG); exit 0 (controle verde) |
| Integridade das evidências | `evidencias/cadeia/manifesto_*.json` | `cadeia_custodia.py verificar --tudo` | ✅ |
| Revisão independente | — | — | ❌ |
| Ensaios com hardware | — | — | ❌ |
| Corpus pré-registrado | — | — | ❌ |

---

## 5. Sequência proposta até uma certificação real

1. **Gate 0** — reescrever fontes legíveis do codec (hoje é `.pyc`), fixar corpus com hash
   assinado, fechar erratas.
2. **Fase 1 — revisão interna com terceiro**: contratar revisor criptográfico; entregável =
   relatório com achados, classificação e reteste. Critério de saída: zero achado crítico
   aberto.
3. **Fase 2 — ensaios acreditados**: laboratório ISO/IEC 17025 executa R-1…R-9 sobre o
   corpus pré-registrado, com laudo assinado.
4. **Fase 3 — avaliação de produto**: escrever PPO/PTE (ISO/IEC 15408), submeter a corpo
   de certificação. Critério de saída: relatório de avaliação + certificado emitidos.
5. **Contínuo**: qualquer mudança no codec invalida as fases 2–3 (reteste obrigatório).

---

## 6. O que pode ser alegado **hoje**

* Pode: "a suíte do codec (23 testes, incluindo harness exaustivo) passa neste ambiente;
  evidência assinada e encadeada."
* Pode: "as invariantes enumerativas do RIC foram reproduzidas localmente."
* Pode: "a cadeia de custódia detecta adulteração — provado por 9 testes (5 falsificações + encadeamento + 2 regressões)."
* Pode: "a auditoria interna A-01…A-13 foi executada (11 PASS, 0 FAIL) e dois itens foram
  **refutados** (indistinguibilidade A-09, fail-fast de capacidade A-10)" — ou seja, pode
  alegar **transparência sobre falhas**, com o JSON ao lado.

* Não pode: "certificado", "seguro", "invisível", "robusto a impressão",
  "resistente a ataques", "auditado".
* Não pode (refutado por execução em 12/10): **"robusto a rotação"** (falha já a 1°,
  saneamento θ=0 válido), **"indistinguível de texto normal"** (A-09: massa de tinta
  disjunta), **"robusto a JPEG/ruído além do caso trivial"** (só PNG e σ=0,01 passam),
  **"não há estouro de memória"** (D-05: 11,3 GiB).

Esta seção é a **única** autorizada para texto voltado a terceiros até a Fase 3.
