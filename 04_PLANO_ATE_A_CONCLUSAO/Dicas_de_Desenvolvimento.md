# Dicas para Desenvolvimento de Mecanismo Original e Simples

**Baseado em:** toda a pesquisa existente na pasta Cifra.
**Objetivo:** transformar ideias esboçadas em protótipos funcionais com matemática limpa.

---

## Regra geral

Antes de escrever código ou prova, responda: **"Isso já existe na literatura ou é genuinamente novo?"** Se não tiver certeza, busque. Se for novo,写出 por quê em uma frase.

---

## 1. O que já está provado e pode ser reusado direto

| Resultado | Onde está | Como usar |
|---|---|---|
| Ação livre de $\mathbb{F}_2^r$ sobre glifos | `Espaço dos glifos pixel.md` | Qualquer codificação bit→glifo pode se basear nessa estrutura |
| Torsor: $\lvert\text{Orb}\rvert = 2^r$ | `Topologia e mensagem.md` §6 | Capacidade: $r$ bits por ocorrência do glifo |
| Preservação da homologia global $S_\theta(g_z) = S_\theta(g_0)$ | `Espaço dos glifos pixel.md` | O glifo portador não "quebra" visualmente |
| Intervalo local $[a_i, d_{i,z_i})$ | `Espaço dos glifos pixel.md` §4 | Decodificação por morte: bit = qual $d_i$ é observado |
| Bottleneck $\delta_i = \min\{d_1-d_0, (d_1-a)/2\}$ | `Espaço dos glifos pixel.md` §6 | Distância máxima entre símbolos |
| Robustez $2\varepsilon < \delta_{\min}$ | `Espaço dos glifos pixel.md` §7 | Ruído $\ell_\infty$ limitado garante decodificação correta |
| Correção da síndrome $Hu = b$ | `Cifra Alçapao pixel.md` §4–9 | Carga nas relações, não nos vértices |
| Uniformidade via $\ker H$ | `Cifra Alçapao pixel.md` §17 | $u = u_0 + v$, $v \leftarrow \ker H$ → uniforme na fibra |
| Operadores involutivos: XOR, troca de intensidade, permutação de pares | `Topologia e mensagem.md` §12 | Candidatos a "grupo de operações" |

---

## 2. O que está esboçado mas falta formalizar

### 2.1 Hipergrafo secreto completo
**Onde:** `Cifra Alçapao pixel.md` §6–7, 19–20

Está esboçado: $H \in \mathbb{F}_2^{q \times m}$ secreta, geração por PRF, regiões-isca.
**Falta:** implementação concreta + experimento de indistinguibilidade.
**Dica:** comece com $q=4$, $m=12$, $w=3$ (peso da linha). Teste se um adversário consegue distinguir suporte real de aleatório.

### 2.2 Alçapão algébrico $G_{\text{pub}} = PG_0S$
**Onde:** `Cifra Alçapao pixel.md` §5
**Falta:** escolha concreta de $G_0$ (código) e teste de decodificação.
**Dica:** use um código BCH curto ou um código convolucional simples. $S$ pode ser uma matriz de permutação com sinal (Hadamard).

### 2.3 Operadores topológicos com preservação de $\beta_0$ e $\beta_1$
**Onde:** `Topologia e mensagem.md` §12
**Falta:** classificação completa de quais operadores preservam quais invariantes.
**Dica:** para cada operador, compute $\Delta\beta_0$ e $\Delta\beta_1$ em glifos de teste. Registre numa tabela.

---

## 3. Cinco mecanismos simples para prototipar

### Mecanismo A: Codificação direta por persistência (já existe, implementar)

```
Entrada: bloco z ∈ F_2^r
Para cada i = 1..r:
    Se z_i = 0: centro = d_{i,0}
    Se z_i = 1: centro = d_{i,1}
    Anel = a_i (constante)
Saída: glifo com r janelas 3x3 modificadas
```

**O que.testar:** BER com ruído $\ell_\infty$ crescente. Comparar com $B_1$ (intensidade), $B_2$ (XOR simples).

**Originalidade:** baixa (já existe). Mas é o baseline necessário.

---

### Mecanismo B: Codificação por síndrome (novo: espalhar bits por relações)

```
Entrada: bloco z ∈ F_2^r, matriz H ∈ F_2^{q×m} (q < m)
1. c = G·z (expandir com redundância)
2. b = H·u = c (síndrome)
3. u = u₀ + v, v ← ker H (randomizar)
4. Cada u_i vira intervalo persistente local
```

**O que.testar:** (i) o adversário consegue recuperar $z$ sem $H$? (ii) quantas regiões ele precisa observar para ter vantagem > 0?

**Por que é potencialmente novo:** a literatura de esteganografia usa substituição direta (LSB, font perturbation). Espalhar por relações lineares de um hipergrafo secreto é diferente.

**Simplificação possível:** se $H$ for pública mas a ordem das colunas for secreta (permutação), o mecanismo fica mais simples e talvez suficiente.

---

### Mecanismo C: Dualidade vértice-aresta (novo: bits nas arestas do complexo)

Em vez de colocar bits nos **vértices** (centros das janelas), colocar bits nas **arestas** (fronteiras entre janelas vizinhas).

```
Para cada aresta e = (i,j) entre duas janelas vizinhas:
    bit = f(g(p_i), g(p_j))  # função das intensidades
```

**Por que pode ser novo:** a maioria da TDA em pixels usa vértices. Usar arestas como portadoras de informação é pouco explorado.

**Matemática necessária:** complexo de flaga ou complexo de arestas. A persistência de arestas é diferente da de vértices.

**Risco:** pode ser difícil controlar visualmente.

---

### Mecanismo D: Cadeia de Markov sobre glifos (novo: dependência sequencial)

Em vez de tratar cada glifo independentemente, usar a **dependência entre glifos vizinhos**.

```
Para cada posição j no texto:
    glifo_j = f(mensagem_j, glifo_{j-1})
```

**Por que pode ser novo:** glifos adjacentes em texto real têm correlação natural. Se a codificação respeitar essa correlação, fica mais difícil detectar.

**Matemática necessária:** cadeia de Markov com estado secreto. A transição depende da chave.

**Risco:** precisa de sincronização perfeita entre remetente e receptor.

---

### Mecanismo E: Homologia persistente de dimensão 0 (novo: conectividade como bit)

Em vez de $H_1$ (ciclos), usar $H_0$ (componentes conexas).

```
Se z_i = 0: pixels formam 2 componentes
Se z_i = 1: pixels formam 1 componente (conectados)
```

**Por que pode ser novo:** quase toda TDA em esteganografia usa $H_1$. $H_0$ é mais simples de compute e mais robusto a ruído (conectividade é difícil de destruir).

**Matemática necessária:** filtração por subnível, contagem de componentes.

**Vantagem:** extração é trivial (contar componentes). Não precisa de algoritmo de persistência completo.

---

## 4. O que NÃO fazer

| Erro | Por quê |
|---|---|
| Dizer que "topologia = segurança" | Segurança vem do KEM + AEAD. Topologia é codificação. |
| Usar $\Delta I$ para significar duas coisas | Renomear: $I_{\text{str}}$ para o funcional de glifos. |
| Implementar sem baseline | Sempre comparar com: (i) intensidade, (ii) XOR, (iii) perturbação geométrica. |
| Publicar sem busca de anterioridade | FontCode, Soliton, Claycodes, Algebric Distortion já existem. |
| Usar "torsor" como argumento de segurança | Torsor é estrutura de codificação, não de dificuldade computacional. |

---

## 5. Sequência mínima de prototipagem

### Semana 1–2: Baseline
- Implementar Mecanismo A (codificação direta)
- Métricas: BER, bits/glifo, tempo de extração
- Comparar com $B_1$ (intensidade) e $B_2$ (XOR)

### Semana 3–4: Síndrome
- Implementar Mecanismo B com $q=4$, $m=12$
- Testar: adversário com $H$ pública vs. adversaries sem $H$
- Medir: quantas regiões o adversário identifica corretamente

### Semana 5–6: $H_0$ vs $H_1$
- Implementar Mecanismo E (conectividade)
- Comparar robustez com Mecanismo A ($H_1$)
- Resultado esperado: $H_0$ mais robusto, menos bits por glifo

### Semana 7–8: Documentar
- Escrever: "Qual mecanismo é mais simples e robusto?"
- Decidir: publicar como artigo ou como nota técnica

---

## 6. Perguntas que o mecanismo deve responder

Para cada ideia, responda antes de implementar:

1. **Originalidade:** isso já existe em FontCode/Soliton/Claycodes?
2. **Simplicidade:** quantas linhas de código? Precisa de biblioteca externa?
3. **Robustez:** sob que ruído funciona? sob que ruído quebra?
4. **Capacidade:** quantos bits por glifo/texto?
5. **Extração:** o algoritmo de extração é deterministicamente inverso da codificação?
6. **Invariantes:** o que preserva? o que altera? é visualmente detectável?

---

## 7. Referências obrigatórias antes de começar

- FontCode (Xiao et al., 2018) — perturbação de contorno vetorial
- Soliton (2021) — esteganografia robusta a transformações
- Claycodes — códigos de barras topológicos escaneáveis
- Hatcher, *Algebraic Topology* — cap. 2 (homologia simplicial/cubical)
- Edelsbrunner & Harer, *Computational Topology* — persistência
- Cohen-Steiner et al. (2007) — estabilidade de diagramas
- NIST SP 800-108 — derivação de chaves

---

## 8. Resumo executivo

O projeto já tem matemática sólida para:
- ação de grupo sobre glifos
- persistência local como codificação
- correção por síndrome

O que falta é:
- implementação concreta e comparativa
- teste adversarial simples
- busca de anterioridade

A direção mais promissora para originalidade com simplicidade é o **Mecanismo B** (síndrome) ou o **Mecanismo E** ($H_0$). Ambos são poucas linhas de código e têm matemática já pronta no projeto.

**Comece pelo mais simples.** Se $H_0$ (contar componentes conexas) funcionar para codificar um bit por janela, você tem algo original, simples e robusto. Se não funcionar, você aprendeu algo valioso.