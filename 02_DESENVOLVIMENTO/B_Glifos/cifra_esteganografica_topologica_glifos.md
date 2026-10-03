# Cifra Esteganográfica Topológica em Glifos

## Formalização matemática por teoria de grafos, homologia persistente e informação estrutural ΔI

**Versão:** 0.1, documento de continuidade  
**Autor da ideia:** Euzebio Soares Dos Santos  
**Natureza do documento:** proposta matemática e plano de pesquisa, não especificação criptográfica pronta para produção

---

## Resumo

Este documento formaliza uma arquitetura para transmitir informação por pequenas modificações nos pixels de caracteres renderizados. Cada glifo é tratado simultaneamente como: (i) uma imagem discreta; (ii) um grafo de adjacência; (iii) um complexo celular ou simplicial filtrado; e (iv) um portador de informação estrutural. A carga útil é primeiro protegida por uma cifra autenticada convencional e, depois, codificada em uma sequência de variantes visuais de glifos. As variantes podem alterar intensidades, pixels redundantes ou propriedades topológicas multiescala, sob restrições de legibilidade, baixa distorção e recuperabilidade.

A contribuição proposta é uma família de códigos de glifos na qual cada símbolo oculto corresponde não apenas a pixels específicos, mas a uma **classe robusta de equivalência estrutural**. Define-se uma quantidade ΔI que mede a mudança de informação estrutural entre o glifo-base e a variante. ΔI não é apresentado como nova medida universal de informação. Ele é definido aqui como um funcional parametrizado, mensurável e testável, construído a partir de características gráficas, homológicas, persistentes e geométricas.

A segurança criptográfica deve vir de uma primitiva autenticada estabelecida. O canal de glifos fornece ocultação, redundância, seleção de suporte e, potencialmente, autenticação física ou visual. Ele não substitui a criptografia.

---

## 1. Motivação e delimitação

A hipótese central é que um caractere renderizado contém mais graus de liberdade do que os necessários para sua leitura. Certas modificações de intensidade, contorno ou ocupação de pixels podem permanecer visualmente discretas e ainda serem reconhecidas por um decodificador.

A literatura já contém codificação por perturbação de glifos. Em particular, **FontCode** altera glifos de forma discreta e reconhecível por máquina, incluindo recuperação a partir de gráficos vetoriais, imagens e material impresso, com correção de erros. Portanto, a simples ideia de esconder dados em variantes de fontes não deve ser reivindicada como inédita. [1, 2]

A possível contribuição desta proposta está na combinação formal de:

1. representação do glifo por grafos e complexos digitais;
2. homologia e homologia persistente como descritores ou alfabetos de codificação;
3. uma medida explícita de variação estrutural ΔI;
4. seleção de variantes sob otimização conjunta de discrição, robustez e capacidade;
5. encapsulamento obrigatório da mensagem por criptografia autenticada;
6. análise do canal sob transformações de rasterização, redimensionamento, compressão, impressão e captura.

### 1.1 O que o sistema pretende oferecer

- confidencialidade, se a carga útil for cifrada corretamente;
- integridade e autenticidade, se for usada cifra autenticada;
- ocultação da existência da carga útil em um portador tipográfico;
- recuperação robusta sob um conjunto especificado de transformações;
- possibilidade de vincular a carga a uma página, fonte, posição ou contexto por dados associados autenticados.

### 1.2 O que não está demonstrado

- indetectabilidade contra um esteganalista forte;
- robustez universal entre fontes, telas, impressoras e câmeras;
- segurança criptográfica baseada apenas em topologia;
- superioridade sobre técnicas existentes;
- originalidade científica, antes de busca bibliográfica e comparação experimental completas.

---

## 2. Objetos matemáticos básicos

### 2.1 Imagem de um glifo

Fixe uma grade finita

\[
\Omega=\{1,\ldots,m\}\times\{1,\ldots,n\}.
\]

Um glifo em escala de cinza é uma função

\[
g:\Omega\to[0,1],
\]

onde 0 representa fundo e 1 representa tinta máxima. Um glifo binário no limiar \(\tau\) é

\[
B_\tau(g)=\{p\in\Omega:g(p)\ge \tau\}.
\]

O glifo-base do caractere \(a\), na fonte \(F\), tamanho \(s\) e rasterizador \(R\), será denotado por

\[
g_{a,F,s,R}^{(0)}.
\]

Uma variante é \(g_{a}^{(u)}\), em que \(u\) pertence a um alfabeto finito \(\mathcal A_a\). O índice \(u=0\) pode representar a forma canônica.

### 2.2 Adjacência digital

Para pixels \(p=(i,j)\) e \(q=(k,\ell)\), definem-se:

- 4-adjacência: \(\|p-q\|_1=1\);
- 8-adjacência: \(\|p-q\|_\infty=1\) e \(p\ne q\).

A escolha de adjacência faz parte da especificação. Para evitar paradoxos de conectividade digital, pode-se usar 4-adjacência no primeiro plano e 8-adjacência no fundo, ou o par inverso.

### 2.3 Grafo do glifo

Para um limiar \(\tau\) e uma relação de adjacência \(\kappa\), define-se

\[
G_{\tau,\kappa}(g)=(V,E),
\]

com

\[
V=B_\tau(g),\qquad
E=\{\{p,q\}:p,q\in V,\ p\sim_\kappa q\}.
\]

Podem ser associados pesos:

\[
w_V(p)=g(p),\qquad
w_E(p,q)=\psi(g(p),g(q),\|p-q\|),
\]

onde \(\psi\) é fixada pelo protocolo.

Descritores gráficos possíveis:

\[
\nu(g)=|V|,\quad \epsilon(g)=|E|,\quad
c(g)=\text{número de componentes},
\]

\[
\bar d(g)=\frac{2|E|}{|V|},\quad
\lambda_2(g)=\text{segundo autovalor do Laplaciano},
\]

além de distribuição de graus, diâmetro, energia espectral e centralidades. Nem todos devem ser usados simultaneamente. A escolha precisa ser empiricamente justificada.

---

## 3. Complexos e homologia do glifo

### 3.1 Complexo cubical

Cada pixel ativo pode ser representado por um quadrado fechado unitário. Para \(S=B_\tau(g)\), define-se o complexo cubical

\[
K_\tau(g)=\bigcup_{(i,j)\in S}[i,i+1]\times[j,j+1],
\]

incluindo faces, arestas e vértices dos quadrados. A homologia com coeficientes em um corpo \(\mathbb F\), usualmente \(\mathbb F_2\), é

\[
H_k(K_\tau(g);\mathbb F)=\ker \partial_k/\operatorname{im}\partial_{k+1}.
\]

Os números de Betti são

\[
\beta_k(g;\tau)=\dim_{\mathbb F}H_k(K_\tau(g);\mathbb F).
\]

Em uma imagem plana:

- \(\beta_0\) conta componentes conexas;
- \(\beta_1\) conta buracos independentes.

A característica de Euler é

\[
\chi(g;\tau)=\beta_0(g;\tau)-\beta_1(g;\tau).
\]

Também pode ser calculada por contagem celular:

\[
\chi=N_0-N_1+N_2.
\]

### 3.2 Complexo de cliques do grafo

Outra opção é o complexo de cliques \(\mathrm{Cl}(G)\), no qual cada clique de \(r+1\) vértices determina um \(r\)-simplexo. Essa escolha não é automaticamente equivalente à homologia cubical. A literatura de topologia digital distingue diferentes teorias homológicas e relações de homotopia, razão pela qual a especificação deve fixar uma construção e não misturar invariantes sem prova. [3, 4]

### 3.3 Filtração por intensidade

Para \(t\in[0,1]\), use superníveis:

\[
K_t(g)=K(\{p:g(p)\ge t\}).
\]

Se \(t_1\ge t_2\), então

\[
K_{t_1}(g)\subseteq K_{t_2}(g).
\]

Essa família produz módulos de persistência

\[
H_k(K_{t_1})\to H_k(K_{t_2}).
\]

O diagrama de persistência em dimensão \(k\) é denotado por

\[
D_k(g)=\{(b_r,d_r)\}_r,
\]

onde cada par registra nascimento e morte de uma classe homológica.

Homologia persistente já foi formulada para imagens digitais semelhantes a grafos e aplicada ao processamento de imagens. [5]

### 3.4 Filtrações alternativas

Além da intensidade, podem ser usadas:

1. **distância ao contorno**: \(f(p)=\operatorname{dist}(p,\partial B)\);
2. **altura direcional**: \(f_v(p)=\langle p,v\rangle\);
3. **densidade local**: média de intensidade em uma vizinhança;
4. **distância ao esqueleto**;
5. **filtração bifiltrada**, por intensidade e distância, caso se aceite a complexidade da persistência multiparamétrica.

A filtração por intensidade é natural para modulação claro/escuro. A filtração por distância é mais adequada a mudanças de contorno. A filtração direcional captura onde as estruturas surgem no glifo.

---

## 4. Distâncias entre glifos

Nenhuma distância única mede simultaneamente percepção visual, estrutura e robustez. Propõe-se uma família de métricas.

### 4.1 Distorção de pixels

\[
d_p(g,h)=\left(\frac{1}{|\Omega|}\sum_{x\in\Omega}|g(x)-h(x)|^p\right)^{1/p},
\]

ou

\[
d_\infty(g,h)=\max_{x\in\Omega}|g(x)-h(x)|.
\]

### 4.2 Distância estrutural gráfica

Defina um vetor normalizado de características

\[
\phi_G(g)=(\tilde\nu,\tilde\epsilon,\tilde c,\tilde{\bar d},\tilde\lambda_2,\ldots).
\]

Então

\[
d_G(g,h)=\|\phi_G(g)-\phi_G(h)\|_{W_G},
\]

onde \(\|x\|_{W}=\sqrt{x^TWx}\), com \(W\succeq0\).

### 4.3 Distância homológica fixa

\[
d_H(g,h)=\sum_{k=0}^{1}\alpha_k
|\beta_k(g;\tau)-\beta_k(h;\tau)|.
\]

Essa distância é simples, mas pode ser frágil perto do limiar.

### 4.4 Distância persistente

Se \(d_B\) é a distância bottleneck entre diagramas:

\[
d_{PH}(g,h)=\sum_{k=0}^{1}\gamma_k d_B(D_k(g),D_k(h)).
\]

Para funções filtrantes adequadas, o teorema clássico de estabilidade fornece, sob as hipóteses usuais,

\[
d_B(D_k(g),D_k(h))\le \|g-h\|_\infty.
\]

Isso explica tanto uma virtude quanto uma dificuldade: pequenas perturbações dão pequenas mudanças no diagrama, o que favorece robustez, mas reduz separabilidade. [6]

### 4.5 Distância perceptual

Uma distância perceptual \(d_P\) precisa ser calibrada por estudo humano ou por um modelo explicitamente escolhido. Para não confundir hipótese com resultado, define-se apenas:

\[
d_P(g,h)=1-S(g,h),
\]

onde \(S\in[0,1]\) é uma medida de similaridade validada para o experimento.

---

## 5. Informação estrutural e definição de ΔI

### 5.1 Princípio

O símbolo \(\Delta I\) será usado para a variação de um funcional de informação estrutural entre um glifo-base \(g_0\) e uma variante \(g\):

\[
\Delta I(g\mid g_0)=I_{\mathrm{str}}(g)-I_{\mathrm{str}}(g_0).
\]

Como diferentes estruturas podem aumentar ou diminuir, também se define a magnitude

\[
|\Delta I|_*(g,g_0)=d_{\mathrm{str}}(g,g_0).
\]

É essencial distinguir a variação assinada da distância não negativa.

### 5.2 Funcional estrutural proposto

Seja

\[
\Phi(g)=
\big(
\phi_G(g),
\phi_H(g),
\phi_{PH}(g),
\phi_{geom}(g)
\big)\in\mathbb R^d.
\]

Componentes possíveis:

- \(\phi_G\): características do grafo;
- \(\phi_H=(\beta_0,\beta_1,\chi)\);
- \(\phi_{PH}\): estatísticas dos diagramas, como persistência total;
- \(\phi_{geom}\): área, perímetro, centroide, espessura e momentos.

Uma definição operacional escalar é

\[
I_{\mathrm{str}}(g;\theta)=\theta^T\Phi(g),
\]

logo

\[
\Delta I_\theta(g\mid g_0)
=\theta^T[\Phi(g)-\Phi(g_0)].
\]

Para evitar cancelamento entre componentes, define-se

\[
|\Delta I|_{W}(g,g_0)
=\sqrt{(\Phi(g)-\Phi(g_0))^TW(\Phi(g)-\Phi(g_0))},
\]

com \(W\succeq0\).

### 5.3 Versão baseada em código estrutural

Uma alternativa conceitualmente mais forte usa comprimento de descrição:

\[
I_{\mathrm{MDL}}(g) = L(\Phi(g)) + L(g\mid\Phi(g)),
\]

onde \(L\) é o comprimento, em bits, de um código prefixo especificado. Então

\[
\Delta I_{\mathrm{MDL}}(g\mid g_0)
=I_{\mathrm{MDL}}(g)-I_{\mathrm{MDL}}(g_0).
\]

Essa versão só é reproduzível quando o código, a quantização e o modelo residual são totalmente especificados.

### 5.4 Versão persistente

Para o diagrama \(D_k(g)\), defina os comprimentos

\[
\ell_r=d_r-b_r
\]

e, se \(L_k=\sum_r\ell_r>0\), as probabilidades

\[
p_r=\ell_r/L_k.
\]

A entropia persistente é

\[
H_k^{\mathrm{pers}}(g)=-\sum_r p_r\log_2p_r.
\]

Um funcional possível é

\[
I_{\mathrm{str}}(g)
=\theta_G^T\phi_G(g)
+\sum_{k=0}^{1}
\left(a_k\beta_k+b_kH_k^{\mathrm{pers}}+c_kL_k\right).
\]

A escolha dos coeficientes não deve ser arbitrária. Ela poderá ser aprendida em um conjunto de treinamento e congelada antes do teste.

### 5.5 Interpretação correta

- \(\Delta I\) mede diferença estrutural segundo um modelo declarado.
- \(\Delta I\) não é, por si só, entropia de Shannon.
- \(\Delta I\) não prova segurança.
- Uma variante com \(\Delta I=0\) pode ainda diferir do glifo-base, porque um funcional escalar não é necessariamente injetivo.
- Para decodificação, o vetor \(\Phi\), uma classe ou um classificador pode ser mais informativo do que um único escalar.

---

## 6. Alfabeto estrutural de cada caractere

### 6.1 Conjunto admissível

Para cada caractere \(a\), define-se um conjunto de variantes candidatas \(\mathcal V_a\). Uma variante \(v\in\mathcal V_a\) é admissível se satisfaz:

\[
d_P(v,g_a^{(0)})\le \varepsilon_P,
\]

\[
\Pr[\mathrm{OCR}(T(v))=a]\ge 1-\varepsilon_{OCR},
\]

\[
\Pr[\mathrm{Dec}(T(v))=u(v)]\ge 1-\varepsilon_D,
\]

para uma distribuição declarada de transformações \(T\sim\mathcal T\).

O alfabeto estrutural é

\[
\mathcal C_a=\{C_{a,0},\ldots,C_{a,q_a-1}\},
\]

onde cada classe \(C_{a,j}\subseteq\mathcal V_a\) representa um símbolo \(j\).

### 6.2 Separação robusta

Escolha representantes ou classes de modo que

\[
\inf_{v\in C_{a,i},w\in C_{a,j}}d_{\mathrm{dec}}(v,w)\ge \delta_a,
\qquad i\ne j,
\]

e, simultaneamente,

\[
\sup_{v\in C_{a,j}}d_P(v,g_a^{(0)})\le\varepsilon_P.
\]

Há uma tensão fundamental: aumentar \(\delta_a\) facilita decodificação, mas pode aumentar detectabilidade.

### 6.3 Classes por assinatura topológica

Uma possibilidade é

\[
C_{a,j}=\{g:Q(\Phi(g))=j\},
\]

onde \(Q\) é uma quantização robusta.

Exemplo binário abstrato:

\[
Q(g)=
\begin{cases}
0,&s(g)<\eta,\\
1,&s(g)>\eta+\mu,
\end{cases}
\]

com faixa morta \([\eta,\eta+\mu]\) para evitar variantes ambíguas. O escore \(s\) pode combinar persistência total, posição de nascimento de uma classe e características do grafo.

### 6.4 Por que não codificar apenas em β₀ e β₁

Os pares \((\beta_0,\beta_1)\) têm baixa cardinalidade em muitos glifos e mudanças nesses valores podem exigir defeitos perceptíveis. Sua função mais plausível pode ser:

- restrição de preservação, mantendo a legibilidade;
- bit raro e robusto em glifos específicos;
- componente de uma assinatura multiescala;
- controle de integridade estrutural.

A parte de maior capacidade provavelmente virá de características persistentes e geométricas, não apenas dos números de Betti fixos.

---

## 7. Operadores de perturbação

Defina operadores locais \(P_r\) sobre glifos:

\[
P_r:\mathcal G_a\to\mathcal G_a.
\]

Famílias:

1. **intensidade:** \(g(p)\leftarrow g(p)+\delta\) em regiões selecionadas;
2. **ocupação:** adição ou remoção de pixels de baixa saliência;
3. **contorno:** deslocamento subpixel de segmentos;
4. **espessura:** dilatação ou erosão local restrita;
5. **ponte:** inserção ou enfraquecimento de uma conexão local;
6. **cavidade:** criação de uma depressão de intensidade que surge apenas em certos limiares.

Uma composição é

\[
g^{(z)}=P_1^{z_1}\circ\cdots\circ P_r^{z_r}(g^{(0)}),
\qquad z_i\in\{0,1\}.
\]

Nem toda composição é admissível. Defina

\[
\mathcal Z_a=
\{z:\text{as restrições perceptuais e de robustez são satisfeitas}\}.
\]

A chave não deve ser usada para inventar variantes sem teste. Ela pode selecionar e permutar elementos de uma biblioteca previamente validada.

---

## 8. Arquitetura criptográfica

### 8.1 Princípio de composição

A mensagem \(M\) não é mapeada diretamente para glifos. Primeiro se produz uma carga cifrada e autenticada:

\[
(C,\mathrm{tag})=\mathrm{AEAD.Enc}_{K_E}(N,M,A),
\]

onde:

- \(K_E\) é a chave de criptografia;
- \(N\) é um nonce que não pode ser reutilizado sob a mesma chave quando a primitiva assim exige;
- \(A\) são dados associados, por exemplo versão, identificador do documento, fonte, dimensões e política de rasterização.

O padrão NIST SP 800-38D especifica GCM como modo de criptografia autenticada com dados associados. [7]

A cadeia de bits protegida pode ser

\[
X=\operatorname{encode}(N\Vert C\Vert\mathrm{tag}\Vert\mathrm{metadata}).
\]

Depois aplica-se um código corretor de erros:

\[
Y=\mathrm{ECC.Enc}(X).
\]

Por fim, um interleaver e um mapeador distribuem os símbolos entre posições elegíveis.

### 8.2 Separação de chaves

Se uma chave mestra \(K\) for usada, derive subchaves com uma KDF:

\[
K_E=\mathrm{KDF}(K,\texttt{"encryption"},\mathrm{ctx}),
\]

\[
K_S=\mathrm{KDF}(K,\texttt{"glyph-selection"},\mathrm{ctx}),
\]

\[
K_P=\mathrm{KDF}(K,\texttt{"position-permutation"},\mathrm{ctx}).
\]

- \(K_E\): cifra autenticada;
- \(K_S\): escolha permitida de variantes;
- \(K_P\): permutação das posições e símbolos.

A separação reduz acoplamentos indesejados entre funções diferentes.

### 8.3 Mapeamento para glifos

Se a posição \(i\) contém o caractere \(a_i\), com alfabeto de tamanho \(q_{a_i}\), mapeie blocos de informação para

\[
u_i\in\{0,\ldots,q_{a_i}-1\}.
\]

A variante transmitida é

\[
\tilde g_i=\mathrm{Select}(a_i,u_i,K_S,i,\mathrm{ctx}).
\]

A posição física pode ser dada por uma permutação pseudoaleatória

\[
\pi=\mathrm{Perm}(K_P,\mathrm{ctx}).
\]

### 8.4 Decodificação

A imagem recebida passa por segmentação e normalização. Para cada glifo:

\[
\hat u_i=\arg\min_j d_{\mathrm{dec}}(\hat g_i,C_{a_i,j}),
\]

ou por um classificador calibrado que retorne probabilidades.

Depois:

\[
\hat Y=\mathrm{Demap}(\hat u_1,\ldots,\hat u_N),
\]

\[
\hat X=\mathrm{ECC.Dec}(\hat Y),
\]

\[
\hat M=\mathrm{AEAD.Dec}_{K_E}(N,C,A,\mathrm{tag}).
\]

Se a autenticação falhar, a saída deve ser rejeitada, não parcialmente aceita.

### 8.5 Pseudocódigo de alto nível

```text
ENCODE(M, texto, contexto, K):
    K_E, K_S, K_P <- KDF_separada(K, contexto)
    N <- reservar_nonce_unico(K_E)
    A <- serializar(contexto, fonte, versao, layout)
    C, tag <- AEAD_Enc(K_E, N, M, A)
    X <- enquadrar(N, C, tag, metadados)
    Y <- ECC_Enc(X)
    posicoes <- selecionar_e_permutar(texto, K_P, contexto)
    simbolos <- modular(Y, bases q_a das posicoes)
    para cada (posicao i, simbolo u_i):
        variante <- selecionar_classe_validada(a_i, u_i, K_S)
        substituir glifo na posicao i
    retornar documento_codificado
```

```text
DECODE(documento, contexto, K):
    K_E, K_S, K_P <- KDF_separada(K, contexto)
    segmentar e normalizar glifos
    reconstruir posicoes com K_P
    para cada posicao elegivel:
        extrair assinatura Phi
        classificar classe estrutural
    Y_hat <- demodular simbolos
    X_hat <- ECC_Dec(Y_hat)
    extrair N, C, tag e metadados
    M_hat <- AEAD_Dec(K_E, N, C, A, tag)
    se autenticacao falhar: rejeitar
    retornar M_hat
```

---

## 9. Modelo de canal

A transmissão não é simplesmente \(g\mapsto g\). Modele:

\[
Y=T_\omega(g)+\xi,
\]

onde \(T_\omega\) combina transformações e \(\xi\) representa ruído.

Transformações relevantes:

- rasterização em outra resolução;
- antialiasing e hinting;
- reamostragem;
- compressão;
- conversão de cor;
- captura por câmera;
- perspectiva e desfoque;
- impressão e digitalização;
- OCR seguido de re-renderização;
- substituição da fonte.

A distribuição \(\mathcal T\) deve ser parte do experimento. Não existe robustez sem a definição do canal.

### 9.1 Canal discreto induzido

Depois da classificação, obtém-se um canal entre símbolos:

\[
P_a(\hat u\mid u)=
\Pr[\mathrm{Dec}(T(g_a^{(u)}))=\hat u].
\]

A matriz de confusão \(P_a\) permite estimar a informação mútua

\[
I(U;\hat U)=
\sum_{u,\hat u}p(u)P_a(\hat u\mid u)
\log_2\frac{P_a(\hat u\mid u)}{
\sum_vp(v)P_a(\hat u\mid v)}.
\]

A capacidade do canal por ocorrência do caractere é

\[
C_a=\max_{p(u)}I(U;\hat U).
\]

Isso fornece uma noção rigorosa de capacidade, separada de ΔI.

### 9.2 Taxa efetiva

Se um documento contém \(N_a\) ocorrências elegíveis do caractere \(a\), uma aproximação superior ideal é

\[
B_{\max}=\sum_aN_a\log_2q_a.
\]

Após enquadramento, autenticação e ECC, a taxa útil é menor. Empiricamente:

\[
R_{\mathrm{útil}}=
\frac{|M|}{N_{\mathrm{glifos}}}.
\]

Devem ser reportadas também taxa de erro de símbolo, taxa de falha por documento e taxa de rejeição de autenticação.

---

## 10. Proposições matemáticas iniciais

### Proposição 1. Invariância dentro de uma classe de isomorfismo

Se os complexos filtrados associados a dois glifos \(g\) e \(h\) são isomorfos em cada nível, com isomorfismos que comutam com as inclusões, então seus módulos de persistência são isomorfos e seus diagramas de persistência coincidem.

**Justificativa.** A homologia é funtorial. Isomorfismos compatíveis entre os complexos filtrados induzem isomorfismos compatíveis entre os grupos de homologia. Logo, os módulos de persistência são equivalentes e têm os mesmos invariantes intervalares quando a decomposição aplicável está definida.

**Uso.** Variantes que precisam representar símbolos diferentes não podem pertencer à mesma classe sob todos os descritores usados pelo decodificador.

### Proposição 2. Limite de robustez por margem

Suponha classes \(C_0,\ldots,C_{q-1}\) em um espaço métrico \((\mathcal X,d)\), com

\[
\delta=\min_{i\ne j}d(C_i,C_j)>0.
\]

Se o glifo transmitido \(g\in C_i\) sofre perturbação para \(y\) com

\[
d(y,g)<\delta/2,
\]

e o decodificador escolhe a classe mais próxima, então a classe correta é a única mais próxima, desde que a distância de \(g\) à própria classe seja zero.

**Demonstração.** Para qualquer \(j\ne i\), pela desigualdade triangular,

\[
d(y,C_j)\ge d(C_i,C_j)-d(y,C_i)>\delta-\delta/2=\delta/2.
\]

Como \(d(y,C_i)\le d(y,g)<\delta/2\), a classe \(i\) é estritamente mais próxima.

### Proposição 3. Estabilidade persistente como limite de separação

Sob as hipóteses do teorema de estabilidade dos diagramas, se

\[
\|g-h\|_\infty\le\varepsilon,
\]

então

\[
d_B(D_k(g),D_k(h))\le\varepsilon.
\]

Portanto, uma codificação baseada exclusivamente em diagramas de persistência não pode exigir separação bottleneck maior que a perturbação máxima permitida entre glifos. [6]

**Interpretação.** Para obter classes detectáveis, a assinatura deve usar intervalos, direções ou combinações de características com margem suficiente, sem exceder o orçamento perceptual.

### Proposição 4. Limite de cardinalidade por empacotamento

Se todas as variantes de um caractere estão em uma bola perceptual \(B(g_0,\varepsilon_P)\) e qualquer par de classes deve ter distância de decodificação pelo menos \(\delta\), então o número de classes é limitado pelo número de empacotamento

\[
q_a\le \mathcal P(B(g_0,\varepsilon_P),d_{\mathrm{dec}},\delta).
\]

Isso não dá um valor numérico sem especificar o espaço e a métrica, mas formaliza a relação entre discrição e capacidade.

### Proposição 5. Composição de confidencialidade e ocultação

Se a carga é produzida por um esquema AEAD seguro e o mapeamento para glifos não revela a chave nem altera a carga antes da verificação, a confidencialidade não deve depender do segredo do método de glifos. A camada visual pode falhar como esteganografia sem, por isso, revelar diretamente a mensagem em claro.

**Observação.** Esta é uma meta de projeto, não uma prova completa do sistema composto. Uma prova criptográfica exigirá jogos de segurança, hipóteses explícitas e análise de vazamentos como tamanho, posições e reutilização de nonce.

---

## 11. Definições de segurança

### 11.1 Correção

Para mensagem \(M\), contexto \(A\), chave \(K\) e canal \(T\sim\mathcal T\):

\[
\Pr[\mathrm{Decode}_K(T(\mathrm{Encode}_K(M)))=M]
\ge1-\varepsilon_{corr}.
\]

### 11.2 Indistinguibilidade esteganográfica

Considere dois experimentos:

- \(H_0\): documento com glifos naturais ou canônicos;
- \(H_1\): documento contendo carga codificada.

Para um detector \(\mathcal D\), a vantagem é

\[
\operatorname{Adv}_{steg}(\mathcal D)=
\left|
\Pr[\mathcal D(X_1)=1]-
\Pr[\mathcal D(X_0)=1]
\right|.
\]

A meta é tornar essa vantagem pequena para uma classe declarada de detectores e uma distribuição realista de documentos. Não se deve prometer indetectabilidade universal.

### 11.3 Confidencialidade e integridade

Devem ser herdadas do esquema AEAD sob uso correto, incluindo gerenciamento de nonce e chaves. A topologia não substitui essas garantias.

### 11.4 Resistência à remoção

Defina o custo mínimo de remoção como

\[
C_{rem}(x)=
\inf_T\{d_P(T(x),x):
\mathrm{Decode}(T(x))=\bot\}.
\]

Alta resistência à remoção pode entrar em conflito com baixa visibilidade. O sistema pode escolher ser frágil, para autenticação, ou robusto, para transmissão.

### 11.5 Ataques considerados

- detecção estatística de intensidade e contorno;
- comparação com a fonte original;
- normalização/re-renderização;
- OCR e recomposição do texto;
- compressão e redimensionamento;
- recorte, inserção e remoção de caracteres;
- substituição ou embaralhamento de glifos;
- estimativa das classes por aprendizado;
- ataque de texto conhecido, com pares canônico/codificado;
- reutilização indevida de nonce;
- adulteração da carga para provocar falha de autenticação.

---

## 12. Formulação como problema de otimização

Para cada caractere \(a\), procure variantes \(v_{a,0},\ldots,v_{a,q-1}\) que maximizem

\[
J=
\lambda_R R
+\lambda_M M
-\lambda_P P
-\lambda_S S
-\lambda_C C_{comp},
\]

onde:

- \(R\): robustez média sob \(\mathcal T\);
- \(M\): margem mínima entre classes;
- \(P\): distorção perceptual;
- \(S\): detectabilidade esteganalítica;
- \(C_{comp}\): custo computacional.

Uma forma concreta:

\[
\max_{\{v_j\}}
\quad
\lambda_1\min_{i\ne j}d_{\mathrm{dec}}(v_i,v_j)
-\lambda_2\max_j d_P(v_j,g_0)
-\lambda_3\widehat{\operatorname{Adv}}_{steg}
\]

sujeito a

\[
\widehat{\Pr}[\mathrm{OCR}(T(v_j))=a]\ge1-\varepsilon_{OCR},
\]

\[
\widehat{\Pr}[\mathrm{Dec}(T(v_j))=j]\ge1-\varepsilon_D.
\]

Os chapéus indicam estimativas em amostras. O conjunto de teste deve ser separado do treinamento.

---

## 13. Três modos concretos

### 13.1 Modo I: intensidade persistente

Crie pequenas regiões de intensidade que aparecem e desaparecem em limiares controlados. O símbolo é definido por intervalos persistentes selecionados.

**Vantagem:** compatível com escala de cinza.  
**Risco:** normalização de contraste pode destruir o sinal.

### 13.2 Modo II: contorno homológico restrito

Faça alterações de contorno que preservem \((\beta_0,\beta_1)\) globalmente, mas modifiquem assinaturas direcionais ou locais.

**Vantagem:** evita defeitos topológicos grosseiros.  
**Risco:** re-renderização da fonte remove as modificações.

### 13.3 Modo III: evento topológico controlado

Insira uma ponte ou microcavidade que cause evento detectável em uma faixa de limiares, mas não no limiar principal de leitura.

Exemplo conceitual:

- símbolo 0: nenhuma classe \(H_1\) com persistência acima de \(\rho\);
- símbolo 1: uma classe \(H_1\) com persistência em \([\rho_1,\rho_2]\).

**Vantagem:** interpretação topológica clara.  
**Risco:** capacidade baixa e possível detectabilidade.

Uma implementação híbrida pode selecionar o modo conforme o caractere e o canal esperado.

---

## 14. Experimentos necessários

### 14.1 Conjunto de dados

Construir um corpus que varie:

- famílias tipográficas;
- tamanhos e resoluções;
- caracteres e frequências;
- idiomas;
- rasterizadores;
- dispositivos de exibição e captura;
- impressoras, papéis e scanners, se o canal físico for estudado.

Dividir por famílias de fonte e dispositivos, não apenas aleatoriamente por imagem, para testar generalização.

### 14.2 Pipeline reproduzível

1. renderizar glifos-base;
2. gerar candidatos por operadores \(P_r\);
3. descartar candidatos fora do orçamento visual;
4. calcular grafos, complexos e assinaturas \(\Phi\);
5. simular transformações do canal;
6. estimar matrizes de confusão;
7. selecionar classes com margem;
8. treinar somente parâmetros permitidos;
9. congelar o sistema;
10. avaliar em conjunto de teste isolado;
11. executar estudo humano de legibilidade e detecção;
12. comparar com baselines.

### 14.3 Métricas mínimas

- taxa de erro por símbolo;
- taxa de erro por bit;
- falha de documento;
- taxa útil em bits por glifo;
- acurácia de OCR;
- distância perceptual;
- vantagem de detectores;
- distância bottleneck intra e interclasse;
- distribuição de \(|\Delta I|_W\);
- tempo e memória;
- desempenho por caráter, fonte, tamanho e transformação.

### 14.4 Ablações

Comparar:

1. pixels sem topologia;
2. características gráficas;
3. Betti/Euler;
4. homologia persistente;
5. grafo + persistência;
6. conjunto completo com ΔI;
7. seleção com e sem chave;
8. diferentes códigos corretores;
9. treinamento em uma fonte e teste em outra.

### 14.5 Baselines

- modulação simples de intensidade;
- remoção/adição de pixels;
- variantes geométricas sem descritor topológico;
- método inspirado em perturbação de glifos como FontCode, respeitando implementação e licenças disponíveis. [1, 2]

---

## 15. Critérios de validação ou refutação

A hipótese principal será apoiada se existir uma faixa operacional com:

1. taxa útil positiva e reproduzível;
2. erro controlável sob o canal declarado;
3. legibilidade não inferior ao limite predefinido;
4. baixa detectabilidade contra detectores treinados;
5. ganho mensurável de descritores topológicos sobre baselines;
6. autenticação criptográfica correta após decodificação.

Ela será enfraquecida ou refutada, no regime testado, se:

- a topologia não acrescentar capacidade ou robustez;
- toda separação decodificável for facilmente detectável;
- OCR/re-renderização destruir invariavelmente o canal;
- a capacidade líquida após ECC e metadados for desprezível;
- ΔI não apresentar associação reprodutível com erro, robustez ou detectabilidade.

---

## 16. Questões teóricas em aberto

1. Qual é o número máximo de classes robustas dentro de uma bola perceptual?
2. Quais filtrações maximizam separabilidade sob orçamento \(L_\infty\)?
3. Existe uma escolha de \(\Phi\) aproximadamente suficiente para o canal?
4. Como estimar a capacidade quando cada caractere tem alfabeto e ruído diferentes?
5. É possível construir códigos com preservação obrigatória de \(\beta_0\) e \(\beta_1\), usando apenas eventos persistentes locais?
6. Quais transformações preservam a assinatura e quais a apagam?
7. Pode-se obter limite inferior para detecção em função da margem entre classes?
8. Como escolher \(W\) e \(\theta\) sem sobreajuste?
9. ΔI prevê robustez além de métricas de pixels e geometria?
10. Há uma formulação minimax entre codificador e esteganalista?

---

## 17. Plano de implementação

### Fase A: prova de conceito digital

- glifos em escala de cinza com tamanho fixo;
- uma fonte e um rasterizador;
- canal: ruído, JPEG/PNG, redimensionamento e contraste;
- 10 a 20 caracteres elegíveis;
- alfabetos binários;
- complexo cubical e persistência em dimensões 0 e 1;
- AEAD e ECC por bibliotecas consolidadas;
- relatório reproduzível.

### Fase B: generalização

- várias fontes e tamanhos;
- classificação probabilística;
- seleção de posições dependente da confiabilidade;
- interleaving;
- análise esteganalítica;
- estudos de ablação.

### Fase C: canal físico

- impressão, câmera e scanner;
- correção geométrica;
- calibração de dispositivo;
- avaliação cega;
- comparação com perturbações tipográficas existentes.

### Fase D: formalização criptográfica

- especificar sintaxe do esquema;
- definir jogos de correção, confidencialidade, integridade e ocultação;
- demonstrar redução da segurança da carga ao AEAD, sob hipóteses explícitas;
- documentar vazamentos inevitáveis;
- auditoria independente antes de qualquer uso sensível.

---

## 18. Estrutura sugerida para artigo científico

1. Introdução e motivação
2. Estado da arte
3. Modelo de glifo digital
4. Grafos e complexos filtrados
5. Informação estrutural ΔI
6. Código topológico de glifos
7. Arquitetura criptográfica
8. Modelo de canal
9. Limites e proposições
10. Algoritmos
11. Experimentos
12. Segurança e esteganálise
13. Resultados e ablações
14. Limitações
15. Conclusão

Uma reivindicação prudente seria: **um framework de codificação estrutural de glifos que usa descritores gráficos e homológicos multiescala, com uma função ΔI explicitamente mensurável e uma camada criptográfica autenticada**. A redação não deve afirmar uma nova cifra até que existam uma especificação completa, provas adequadas e criptoanálise externa.

---

## 19. Avaliação de originalidade, com honestidade

### Elementos já conhecidos

- esteganografia em fontes ou glifos;
- pequenas perturbações tipográficas;
- correção de erros para recuperação de mensagens;
- uso de grafos em imagens digitais;
- homologia persistente em imagens;
- criptografia seguida de incorporação esteganográfica.

### Combinação potencialmente investigável

Pode haver espaço de contribuição na definição conjunta de:

\[
\text{classe de glifo}
\longleftrightarrow
(\text{grafo},\text{persistência},\Delta I)
\]

com otimização e avaliação de capacidade, robustez e detectabilidade. Contudo, “combinação não encontrada nesta busca inicial” não significa novidade. Será necessária revisão sistemática de literatura e busca de patentes.

### Núcleo científico testável

A pergunta mais forte não é “podemos esconder bits em letras?”, pois isso já tem antecedentes. A pergunta é:

> Assinaturas estruturais derivadas de grafos e homologia persistente permitem construir alfabetos de variantes de glifos com melhor compromisso entre robustez, baixa distorção e detectabilidade do que métodos puramente locais de pixels ou geometria?

Essa pergunta é falsificável, comparável e adequada a um estudo experimental.

---

## 20. Convenções para continuidade

Para evitar ambiguidades futuras, usar:

- \(g_0\): glifo-base;
- \(g\): variante;
- \(G_{\tau,\kappa}(g)\): grafo de adjacência;
- \(K_t(g)\): complexo filtrado;
- \(D_k(g)\): diagrama de persistência;
- \(\Phi(g)\): vetor estrutural;
- \(I_{str}(g)\): funcional escalar estrutural;
- \(\Delta I(g\mid g_0)\): variação assinada;
- \(|\Delta I|_W(g,g_0)\): magnitude estrutural;
- \(d_P\): distorção perceptual;
- \(d_{dec}\): distância usada na decodificação;
- \(\mathcal T\): modelo de canal;
- \(C_a\): capacidade do canal para o caractere \(a\).

Toda nova afirmação deve ser marcada como uma destas categorias:

- **Definição**;
- **Proposição demonstrada**;
- **Hipótese**;
- **Resultado experimental**;
- **Conjectura**;
- **Decisão de engenharia**.

---

## 21. Referências iniciais

[1] Xiao, C.; Zhang, C.; Zheng, C. *FontCode: Embedding Information in Text Documents using Glyph Perturbation*. ACM Transactions on Graphics / SIGGRAPH. Página do projeto: https://www.cs.columbia.edu/cg/fontcode/

[2] Xiao, C.; Zhang, C.; Zheng, C. *FontCode: Embedding Information in Text Documents using Glyph Perturbation*. arXiv:1707.09418. https://arxiv.org/abs/1707.09418

[3] Lee, D.-W. *On the digital homology groups of digital images*. arXiv:1109.3850. https://arxiv.org/abs/1109.3850

[4] Staecker, P. C. *Digital homotopy relations and digital homology theories*. arXiv:2106.01171. https://arxiv.org/abs/2106.01171

[5] Ege, O.; Karaca, I. *Persistent homology of graph-like digital images*. Annali di Matematica Pura ed Applicata. DOI: 10.1007/s10231-020-00962-x. https://link.springer.com/article/10.1007/s10231-020-00962-x

[6] Cohen-Steiner, D.; Edelsbrunner, H.; Harer, J. *Stability of Persistence Diagrams*. Discrete & Computational Geometry. DOI: 10.1007/s00454-006-1276-5.

[7] NIST. *SP 800-38D: Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC*. https://csrc.nist.gov/pubs/sp/800/38/d/final

---

## 22. Conclusão

A proposta pode ser formalizada como um **canal esteganográfico de glifos com codificação estrutural**, protegido por uma camada criptográfica autenticada. O glifo é modelado por uma imagem, um grafo e um complexo filtrado. A mensagem cifrada determina classes de variantes, e a recuperação usa atributos gráficos, homológicos e persistentes.

A definição de ΔI torna a noção de “mudança estrutural” mensurável, mas seu valor científico dependerá de demonstrar que ela prevê ou melhora robustez, capacidade ou detectabilidade em relação a baselines simples. O ponto potencialmente novo não é esconder informação em letras, mas testar se classes topológicas multiescala fornecem um alfabeto de codificação mais robusto e controlável.

O próximo marco técnico deve ser uma prova de conceito mínima, com especificação fixa de fonte, tamanho, operadores, filtração, vetor \(\Phi\), canal e métricas. Só depois de resultados reproduzíveis será apropriado formular reivindicações mais fortes de novidade ou segurança.
