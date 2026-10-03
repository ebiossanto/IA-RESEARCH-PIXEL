# Documento de Desenvolvimento — Projeto RIC
## Passos, Conclusões, Erros, Acertos e Mudanças de Direção

**Período:** 20–21 de setembro de 2026  
**Projeto:** RIC — Código de Incidência Relacional  
**Autor:** Euzebio (com assistência opencode)

---

## Sumário Executivo

Este documento registra o desenvolvimento do protótipo RIC, desde a concepção até os testes das Abordagens A e B. O objetivo era codificar informações em imagens através das **relações entre regiões**, testando robustez a transformações (rotação, ruído, escala).

**Resultado geral:** Pipeline funcional para identidade, ruído leve e upscale. Rotação permanece em aberto após duas abordagens testadas (ambas falharam).

---

## Fase 1: Concepção e Primeiros Testes (20/09/2026)

### Passos Dados

1. **Definição do conceito RIC:**
   - Imagem dividida em grid de patches
   - Features extraídas de cada patch
   - Grafo construído por similaridade cosseno (threshold τ)
   - Mensagem codificada como sequência de grafos-alvo

2. **Primeira implementação (`image_test.py`):**
   - Extração de patches de imagem
   - Features baseadas em quadrantes e bordas
   - Construção de grafo e distância de incidência d_I
   - Pipeline de codificação/decodificação

3. **Teste inicial com imagens reais:**
   - Gerar documentos com símbolos
   - Aplicar transformações
   - Medir taxa de decodificação

### Conclusões Iniciais

| Achado | Significado |
|--------|-------------|
| Features v1 produzem 1 grafo único | Discriminação insuficiente |
| Threshold 0.90 produz 24 grafos | Melhor, mas ainda pouco |
| Símbolos são distinguíveis (cos < 0.99) | Features individuais OK |

### Erros e Correções

| Erro | Causa | Correção |
|------|-------|----------|
| Broadcast error em `scale_image` | Shapes incompatíveis | Corrigido com reshape |
| IndexError em `apply_permutation_to_graph` | Vértices fora do range | Adicionar skip para out-of-range |
| `astype` em int | `np.random.randint` retorna int | Usar `str()` diretamente |

### Mudança de Direção #1

**Problema:** Alfabeto abstrato (enumeração de grafos) não corresponde a grafos produzíveis por imagens.

**Solução:** Criar alfabeto **alcançável** — amostrar arranjos aleatórios de símbolos e coletar grafos reais.

**Resultado:** 1244 grafos únicos de 3000 amostras (vs 1 grafo com features antigas).

---

## Fase 2: Features v3 e Pipeline Funcional (21/09/2026)

### Passos Dados

1. **Projeto de símbolos (v2):**
   - 8 símbolos visualmente distintos
   - Metades preenchidas, diagonais, cruz, moldura
   - Teste de discriminação: 27/28 pares distinguíveis

2. **Features v3 (`features_v3.py`):**
   - 14 features: quadrantes (4), bordas por direção (4), centro/borda (2), histograma (4)
   - Normalização L2
   - Discriminação: 27/28 pares OK

3. **Pipeline completo (`encoding_v3.py`):**
   - Construção de alfabeto alcançável
   - Seleção gulosa maximizando d_min
   - Codificação: mensagem → símbolos → arranjos → imagem
   - Decodificação: imagem → grafo → argmin d_I

4. **Teste de caracterização (`characterization.py`):**
   - Varredura de ruído, escala, rotação
   - Teste com q=2,4,8

### Acertos ✅

| Métrica | Resultado |
|---------|-----------|
| Identidade (q=4) | **1.000** |
| Ruído σ≤10 | **1.000** |
| Escala 1.2× | **0.990** |
| Grafos únicos | **1244** |
| d_min (q=4) | **5** |
| Discriminação features | **27/28** |

### Erros e Correções

| Erro | Causa | Correção |
|------|-------|----------|
| Alfabeto com d_min=1 | Seleção priorizava grafos raros | Filtrar por ≥10 arranjos |
| Encoding falhava para símbolos raros | Apenas 1 arranjo disponível | Rotação entre arranjos disponíveis |
| `frozenset` vs `list` | Tipos inconsistentes | Converter para frozenset |

### Conclusões da Fase 2

1. **Pipeline funciona** para identidade, ruído leve, upscale
2. **Rotação é o problema principal** — features não são invariantes
3. **Downscale falha** — perda de resolução destrói patches
4. **Ruído σ≥15 falha** — flutuações alteram cosseno além do threshold

### Mudança de Direção #2

**Problema:** Rotação ≥10° degrada drasticamente (de 1.0 para <0.45).

**Hipótese:** Features (quadrantes, bordas H/V) não são invariantes a rotação.

**Plano:** Testar duas abordagens:
- A: Features invariantes (histograma radial)
- B: Decodificação equivariante (voto majoritário)

---

## Fase 3: Abordagem A — Features Invariantes (21/09/2026)

### Passos Dados

1. **Implementação (`invariant_features.py`):**
   - Histograma radial: 8 anéis × 4 bins = 32 features
   - Momentos angulares: FFT magnitude (4 features)
   - Total: 36 features invariantes

2. **Teste de invariância:**
   - Mesmo símbolo em vários ângulos (0°–180°)
   - Medir cosseno entre features

3. **Teste de discriminação:**
   - 8 símbolos originais
   - Pares com cosseno > 0.95

4. **Teste de símbolos novos:**
   - Símbolos que não são rotações uns dos outros
   - Círculo, listras, checkerboard, X, cruz

### Resultados

**Invariância (SUCESSO):**

| Ângulo | Features v3 | Features Invariantes |
|--------|-------------|---------------------|
| 45° | 0.946 | **0.989** |
| 90° | 0.793 | **1.000** |
| 180° | 0.586 | **1.000** |

**Discriminação (FALHA):**

| Métrica | Features v3 | Features Invariantes | Símbolos Novos |
|---------|-------------|---------------------|----------------|
| Pares distinguíveis | 27/28 | 18/28 | 18/28 |
| Grafos únicos (100) | 92 | **1** | 20 |

### Erros e Lições

| Erro | Causa | Lição |
|------|-------|-------|
| Símbolos 0-3 idênticos | São rotações uns dos outros | Features invariantes não distinguem rotações |
| Só 1 grafo único | Features perdem informação posicional | Invariância total ≠ discriminação |
| Símbolos novos ainda fracos | Listras H/V idênticas sob radial | Formas precisam ser fundamentalmente diferentes |

### Conclusão Abordagem A ✗

**Rejeitada.** Features invariantes são **demais** invariantes — perdem a capacidade de discriminar símbolos que diferem apenas por orientação.

**Trade-off fundamental descoberto:**
```
Invariância a rotação ←——conflito——→ Discriminação de símbolos
         (quando símbolos diferem por orientação)
```

### Mudança de Direção #3

**Decisão:** Abandonar features invariantes puras. Testar Abordagem B (equivariante) que mantém features v3.

---

## Fase 4: Abordagem B — Decodificação Equivariante (21/09/2026)

### Passos Dados

1. **Implementação (`equivariant_test.py`):**
   - `decode_equivariant()`: testa 4 rotações (0°, 90°, 180°, 270°)
   - Extrai grafo de cada rotação
   - Decodifica cada uma
   - Voto majoritário

2. **Comparação com decodificação padrão:**
   - Mesmos 100 trials
   - Mesmas transformações

### Resultados

| Transformação | Standard | Equivariante | Δ |
|---------------|----------|--------------|---|
| Identidade | **1.000** | 0.743 | -0.257 ✗ |
| Rotação 15° | 0.577 | 0.323 | -0.253 ✗ |
| Rotação 90° | 0.277 | 0.277 | +0.000 |
| Rotação 180° | 0.743 | 0.743 | +0.000 |
| Ruído σ=10 | **1.000** | 0.743 | -0.257 ✗ |
| **Média geral** | **0.517** | 0.419 | **-0.098** ✗ |

### Erro e Causa Raiz

**Erro:** Decodificação equivariante **piorou** todos os resultados.

**Causa raiz identificada:**

Quando rotacionamos a imagem 90°:
1. Patch canto-superior-esquerdo (vértice 0) → canto-superior-direito
2. Grid é permutado: `(r,c) → (c, grid_rows-1-r)`
3. Grafo extraído tem vértices em **ordem diferente**
4. Comparamos com grafos do alfabeto que assumem **ordem original**
5. Resultado: 3 de 4 rotações dão grafos incorretos → voto majoritário falha

**Exemplo:**
```
Grid original:          Após rotação 90°:
[0][1][2]               [3][0]
[3][4][5]               [4][1]
                        [5][2]
```
Vértice 0 agora está na posição 1, vértice 1 na posição 4, etc.

### Lições

1. **Rotação permuta vértices** — não apenas features
2. **Voto majoritário sem compensação** incorpora erros
3. **Solução necessária:** isomorfismo de grafos ou permutação do alfabeto

### Conclusão Abordagem B ✗

**Rejeitada.** Decodificação equivariante sem compensação de permutação de vértices piora os resultados.

### Mudança de Direção #4

**Decisão:** Ambas as abordagens A e B falharam. Registrar lições e identificar novas opções.

---

## Fase 5: Documentação e Novas Opções (21/09/2026)

### Passos Dados

1. **Atualizar `RIC_Relatorio_Codificacao_e_Continuidade.md`:**
   - Adicionar seção de Abordagens A e B
   - Registrar falhas e lições
   - Identificar novas opções

2. **Criar este documento:**
   - Registrar todos os passos
   - Documentar erros e acertos
   - Rastrear mudanças de direção

### Novas Opções Identificadas (não testadas)

| Opção | Descrição | Complexidade |
|-------|-----------|--------------|
| 1. Símbolos não-rotacionais | Formas fundamentalmente diferentes + features invariantes | Baixa |
| 2. Isomorfismo de grafos | Canonicalizar grafo sob permutação de vértices | Alta |
| 3. Invariantes do grafo | Codificar apenas componentes/ciclos/grau | Média |
| 4. Âncoras de orientação | Marcadores fixos para determinar rotação | Baixa |

---

## Resumo de Mudanças de Direção

| # | Momento | Problema | Decisão |
|---|---------|----------|---------|
| 1 | Fase 1 | Alfabeto abstrato ≠ grafos reais | Criar alfabeto alcançável |
| 2 | Fase 2 | Rotação degrada decodificação | Testar abordagens A e B |
| 3 | Fase 3 | Features invariantes perdem discriminação | Rejeitar A, testar B |
| 4 | Fase 4 | Equivariante piora resultados | Rejeitar B, identificar novas opções |

---

## Métricas Finais do Protótipo

### O que FUNCIONA ✅

| Transformação | Taxa | Confiança |
|---------------|------|-----------|
| Identidade | 1.000 | Alta (100 trials) |
| Ruído σ=5 | 1.000 | Alta |
| Ruído σ=10 | 1.000 | Alta |
| Escala 1.0× | 1.000 | Alta |
| Escala 1.2× | 0.990 | Alta |

### O que FALHA ❌

| Transformação | Taxa | Status |
|---------------|------|--------|
| Rotação ≥10° | <0.45 | **Em aberto** |
| Ruído σ≥15 | <0.40 | Em aberto |
| Escala <1.0× | <0.40 | Em aberto |

### Abordagens Testadas

| Abordagem | Resultado | Status |
|-----------|-----------|--------|
| A: Features invariantes | Discriminação cai para 18/28 | ✗ Rejeitada |
| B: Decodificação equivariante | Piora de 0.517 para 0.419 | ✗ Rejeitada |

---

## Próximos Passos Recomendados

1. **Testar Opção 1** (símbolos não-rotacionais): menor esforço, pode resolver rotação
2. **Testar Opção 4** (âncoras): simples, efetivo para rotações múltiplas de 90°
3. **Investigar Opção 2** (isomorfismo): solução completa, mas complexa
4. **Aceitar limitação:** RIC funciona para aplicações sem rotação significativa

---

## Arquivos Criados/Modificados

| Arquivo | Fase | Status |
|---------|------|--------|
| `image_test.py` | 1 | Base |
| `features_v3.py` | 2 | **Principal** |
| `encoding_v3.py` | 2 | **Principal** |
| `characterization.py` | 2 | Testes |
| `invariant_features.py` | 3 | Abordagem A (rejeitada) |
| `equivariant_test.py` | 4 | Abordagem B (rejeitada) |
| `RIC_Relatorio_...md` | 5 | Documento atualizado |
| `RIC_Documento_Desenvolvimento.md` | 5 | Este documento |

---

*Documento criado em 21/09/2026.*
