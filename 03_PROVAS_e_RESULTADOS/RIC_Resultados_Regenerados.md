# RIC — Resultados Regenerados e Verificados

**Data:** 03 de outubro de 2026
**Responsável:** Euzebio Soares Dos Santos
**Status:** resultado **reproduzido a partir do código**, substituindo os relatórios apagados
**Comando de reprodução:** `python main.py -n 5 -q 8 --seed 42`

---

## 0. Por que este documento existe

Os relatórios `RIC_Resultados_Experimentais.md` (20/09) e `RIC_Resultado_Imagens.md`
(20/09) foram apagados na reorganização porque estavam **contraditos** pelo relatório
mais recente de 21/09 (`RIC_Relatorio_Codificacao_e_Continuidade.md`). Eles nunca
entraram no histórico do Git — só existiam no disco externo.

Eles continham, porém, alguns números que não estavam em mais nenhum lugar:

| Número perdido | Origem |
|---|---|
| 41,8 % (decodificação padrão) e 100 % (equivariante) | Experimento 7 |
| 51,4 % de sucesso com 3 erros | Experimento 4 |
| distância média 2,40 e mediana 2 | Experimento 2 |
| 8 e 15 classes de assinatura topológica | Experimento 1 |

**Solução:** em vez de restaurar relatórios contraditos, **regeneramos os números
diretamente do código** que está versionado no repositório. O que segue é o que o
código produz hoje, no ambiente e com o seed documentados.

> Este documento **substitui** os dois apagados. Eles continuam disponíveis apenas no
> disco externo `E:\...\Imaginação\Cifra\`, caso sejam necessários para auditoria.

---

## 1. Como reproduzir (passo a passo)

```powershell
cd 02_DESENVOLVIMENTO\C_Alcapao_RIC\ric
pip install -r requirements.txt      # numpy, Pillow, matplotlib (só p/ experimentos de imagem)
python run_tests.py                  # 26 testes do núcleo (~2 s)
python main.py -n 5 -q 8 --seed 42   # relatório completo (~0,3 s)
```

- **Ambiente usado:** Windows, Python 3.12, seed `42` (padrão do `main.py`).
- **Também roda em CI:** o GitHub Actions executa `run_tests.py` e
  `main.py -n 4 -q 6 --seed 1` a cada *push* em Ubuntu com Python 3.11 e 3.12.
- **Atenção ao seed:** os Experimentos 4 e 7 consomem o gerador aleatório de forma
  sequencial. Rodar *apenas* esses dois, sem os experimentos 1–3 antes, produz valores
  ligeiramente diferentes (ver §7). Para reproduzir os números exatos, use o comando
  acima, completo.

---

## 2. Enumeração de grafos (Experimento 1) — determinístico

| $n$ | Total de grafos $2^{n(n-1)/2}$ | Máx. arestas | Classes de assinatura $\Phi$ |
|---|---|---|---|
| 4 | 64 | 6 | **8** |
| 5 | 1024 | 10 | **15** |

Distribuição das 15 assinaturas em $n=5$:

| $(\beta_0,\beta_1)$ | grafos | | $(\beta_0,\beta_1)$ | grafos |
|---|---|---|---|---|
| (1,0) | 125 | | (2,3) | 5 |
| (1,1) | 222 | | (3,0) | 45 |
| (1,2) | 205 | | (3,1) | 10 |
| (1,3) | 120 | | (4,0) | 10 |
| (1,4) | 45 | | (5,0) | 1 |
| (1,5) | 10 | | (2,2) | 30 |
| (1,6) | 1 | | (2,1) | 85 |
| (2,0) | 110 | | | |

**Confirmação:** os valores `8` e `15` classes, e `64` / `1024` grafos, batem
exatamente com o relatório apagado.

---

## 3. Distância de incidência (Experimento 2)

### 3.1 Estatísticas globais — sobre **todos** os pares

Calculado exaustivamente (não amostrado):

| $n$ | Pares | min | max | média | mediana | desvio |
|---|---|---|---|---|---|---|
| 4 | 2.016 | 1 | 6 | **3,0476** | 3 | 1,1742 |
| 5 | 523.776 | 1 | 10 | **5,0049** | 5 | 1,5742 |

Distribuição em $n=5$ (simétrica):

```
1:  5120      4: 107520      7:  61440
2: 23040      5: 129024      8:  23040
3: 61440      6: 107520      9:   5120
                             10:   512
```

### 3.2 O que o `main.py` reporta (amostra de 20 grafos)

```
Min: 1   Max: 5   Mean: 2.40   Median: 2
```

> **Errata R1 — escopos misturados.** O relatório apagado dizia
> *"$d_I$ varia de 1 a 10; Média: 2,40; Mediana: 2"*. O intervalo 1–10 é **global**,
> mas a média 2,40 vem de uma **amostra de 20 grafos** (`sample_size=20`). A média
> global correta é **5,00**. Os dois números são verdadeiros, mas em escopos
> diferentes; o original os apresentava como se fossem do mesmo cálculo.
> Para qualquer uso rigoroso, cite a §3.1.

---

## 4. Busca de alfabeto (Experimento 3) — determinístico

Parâmetros: $n=5$, $q=8$, busca gulosa.

```
Result: d_min=5, t=2, bits/symbol=3.00, time=0.03s
```

| Métrica | Valor |
|---|---|
| $d_{\min}$ | **5** |
| capacidade de correção $t=\lfloor(d_{\min}-1)/2\rfloor$ | **2** |
| bits por símbolo $\lfloor\log_2 q\rfloor$ | **3,00** |

Assinaturas dos símbolos:

| Símbolo | arestas | $(\beta_0,\beta_1)$ |
|---|---|---|
| $K_0$ | 10 (completo) | (1, 6) |
| $K_1$ | 0 (vazio) | (5, 0) |
| $K_2 \dots K_6$ | 5 | (1, 1) |
| $K_7$ | 5 | (2, 2) |

Matriz de distância (idêntica à do relatório apagado):

```
      0  10   5   5   5   5   5   5
     10   0   5   5   5   5   5   5
      5   5   0   6   6   6   6   6
      5   5   6   0   6   6   6   6
      5   5   6   6   0   6   6   6
      5   5   6   6   6   0   6   6
      5   5   6   6   6   6   0   6
      5   5   6   6   6   6   6   0
```

Com $q=4$ (mesmo $n=5$): $d_{\min}=5$ também.

---

## 5. Simulação de canal (Experimento 4) — 1000 tentativas por nível

$q=8$, $d_{\min}=5$, $t=2$:

| Erros | Sucesso | BER médio | Corrigível | Status |
|---|---|---|---|---|
| 0 | 1,000 | 0,000 | 1,000 | ✅ OK |
| 1 | 1,000 | 0,000 | 1,000 | ✅ OK |
| 2 | 1,000 | 0,000 | 1,000 | ✅ OK (limite teórico) |
| 3 | **0,514** | 0,847 | 0,234 | ⚠️ marginal |
| 4 | **0,054** | 1,683 | 0,331 | ❌ falha |
| 5 | 0,000 | 1,745 | 0,404 | ❌ falha |
| 6 | 0,000 | 1,727 | 0,511 | ❌ falha |
| 7 | 0,000 | 1,639 | 0,358 | ❌ falha |

**Leitura:** a garantia teórica é **exata** — até $t=2$ erros o sucesso é 100 %; a 3
erros a taxa cai para ~51 % e acima disso colapsa. Os números `51,4 %` e `5,4 %` do
relatório apagado reproduzem **exatamente**.

---

## 6. Separação topológica e equivariância (Experimentos 5 e 6)

**Distância topológica entre símbolos do alfabeto** ($d_{\topo} =$ diferença de Betti +
bottleneck):

- maior: $d_{\topo}(K_0, K_1) = 10{,}13$ (completo × vazio)
- menor: $d_{\topo} \approx 0{,}59$ entre os símbolos $K_2 \dots K_6$ (mesma assinatura)
- símbolos com $(\beta_0,\beta_1)$ diferentes estão sempre $\ge 2{,}58$ entre si

**Ação de grupo:**

| Grupo | $|G|$ | Órbitas fechadas | Assinaturas invariantes | Órbita-estabilizador |
|---|---|---|---|---|
| $C_5$ (cíclico) | 5 | ✅ sim | ✅ todos | ✅ `holds=True` para os 8 símbolos |
| $D_5$ (diedral) | 10 | ✅ sim | ✅ todos | ✅ `holds=True` |

Verificação explícita ($C_5$): $K_0, K_1 \Rightarrow |\mathrm{Orb}|=1, |\mathrm{Stab}|=5$;
$K_2 \dots K_7 \Rightarrow |\mathrm{Orb}|=5, |\mathrm{Stab}|=1$; produto $= 5 = |G|$ em
todos os casos.

---

## 7. Decodificação equivariante (Experimento 7)

Saída do comando canônico:

```
Standard decoding success: 0.418
Equivariant decoding success: 1.000
Improvement: 0.582
```

### Estabilidade (1000 tentativas, 5 seeds)

| seed | sucesso @3 erros | decod. padrão | decod. equivariante |
|---|---|---|---|
| 42 | 0,514 | 0,431 | 1,000 |
| 1 | 0,467 | 0,392 | 1,000 |
| 7 | 0,476 | 0,439 | 1,000 |
| 123 | 0,477 | 0,421 | 1,000 |
| 2026 | 0,495 | 0,425 | 1,000 |
| **média** | **0,486** | **0,422** | **1,000** |

O valor **41,8 %** do relatório apagado está na média (42,2 %) e é reproduzido
exatamente pelo comando canônico. O **100 % equivariante é estável em todos os
seeds testados.**

---

## 8. O que estes resultados **NÃO** provam

Leia junto com `Sintese_Rigorosa_e_Provas.md` (erratas E1–E10). Em particular:

1. **São um modelo abstrato.** Tudo aqui é a ação de grupos em grafos sobre
   $n$ vértices rotulados — **não** é rotação de imagem, escala, JPEG ou impressão.
2. **A decodificação equivariante aqui é sobre o grupo $C_n/D_n$ agindo nos vértices do
   grafo.** O experimento com **imagens reais** deu o resultado **contrário**: a
   abordagem equivariante *piorou* (0,419 vs 0,517) — ver
   `RIC_Relatorio_Codificacao_e_Continuidade.md` §5.2. Não confunda os dois.
3. **Nada de indistinguibilidade, robustez a canal perceptual ou novidade patenteável**
   é alegado aqui.
4. **Segurança vem de KEM + AEAD.** A topologia é camada de codificação, não de
   criptografia.
5. **Nada em produção sem auditoria.**

---

## 9. Conferência com o relatório apagado

| Item | Apagado (20/09) | Regenerado (03/10) | Status |
|---|---|---|---|
| Grafos $n=4$ / classes | 64 / 8 | 64 / 8 | ✅ idêntico |
| Grafos $n=5$ / classes | 1024 / 15 | 1024 / 15 | ✅ idêntico |
| $d_{\min}$ ($n=5, q=8$) | 5 | 5 | ✅ idêntico |
| $t$ / bits por símbolo | 2 / 3,00 | 2 / 3,00 | ✅ idêntico |
| Matriz de distância | 8×8 | 8×8 | ✅ idêntica |
| Sucesso @3 erros | 51,4 % | 51,4 % | ✅ idêntico |
| Sucesso @4 erros | 5,4 % | 5,4 % | ✅ idêntico |
| Decod. padrão / equivariante | 41,8 % / 100 % | 41,8 % / 100 % | ✅ idêntico |
| Intervalo de $d_I$ | 1 a 10 | 1 a 10 (global) | ✅ idêntico |
| **Média de $d_I$** | **2,40** | **5,00 (global) / 2,40 (amostra)** | ⚠️ **Errata R1** |
| "invariante a rotações até 30°" | alegado | — | ❌ **contradito** por 21/09 (§4.2) |
| "robustez perfeita a σ=20" | alegado | — | ❌ **contradito** por 21/09 (§4.2) |
| "100 % de equivariância em imagens" | alegado | — | ❌ **contradito** por 21/09 (§5.2) |

**Conclusão:** todos os números **matemáticos** reproduzem. Todas as alegações
**esteganográficas com imagens** do relatório apagado estão contraditas — por isso o
relatório de 21/09 é o documento vigente para essa frente.

---

## 10. Arquivos relacionados

| Arquivo | Papel |
|---|---|
| `../03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md` | documento autoritativo (erratas E1–E10) |
| `../03_PROVAS_e_RESULTADOS/RIC_Relatorio_Codificacao_e_Continuidade.md` | frente de imagens — vigente (21/09) |
| `../02_DESENVOLVIMENTO/C_Alcapao_RIC/ric/run_tests.py` | 26 testes de regressão/propriedade |
| `../02_DESENVOLVIMENTO/C_Alcapao_RIC/ric/main.py` | gerador deste relatório |
| `../LEIA-ME.md` | índice geral e próximos passos |
