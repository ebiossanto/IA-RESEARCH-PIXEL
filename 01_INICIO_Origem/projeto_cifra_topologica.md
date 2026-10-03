# Cifra Esteganográfica de Modulação Geométrica Multinível em Vetores de Controle (Bézier)

## 1. Introdução Teórica e Inovação
A presente pesquisa propõe um método inédito de **Esteganografia Tipográfica Baseada em Invariância Topológica**. Ao contrário das técnicas tradicionais que realizam substituições binárias em metadados ou tabelas ocultas de arquivos de fontes, este modelo atua diretamente na **geometria analítica do glifo**, utilizando uma abordagem de **Modulação Paramétrica Multinível**. 

A informação secreta é fragmentada e injetada através de perturbações infinitesimais em três eixos ortogonais de controle do caractere:
1. **Ângulo de Inclinação da Haste:** Alterações microscópicas no vetor diretor vertical.
2. **Coordenadas Cartesianas de Nós de Controle Bézier:** Desvios controlados (Δ) nos pontos que definem as curvaturas internas e externas.
3. **Espessura da Linha (Stroke Width):** Modulação na densidade local de pixels da aresta do caractere.

Este método garante **Invariância Híbrida (Vetor → Pixel)**. Isso significa que, mesmo que o texto sofro o processo de rasterização (conversão de vetor para imagem de pixels através de um print de tela ou digitalização), as deformações topológicas permanecem matematicamente mensuráveis pelo algoritmo receptor, sobrevivendo a barreiras que destroem cifras puramente digitais.

---

## 2. Trabalhos Correlatos
A tabela abaixo diferencia a técnica proposta dos principais marcos da literatura científica atual:

| Critério | FontCode (Columbia Univ., 2018) | AutoStegaFont (2023) | Cifra Topológica Proposta |
| :--- | :--- | :--- | :--- |
| **Mecanismo Base** | Deformação contínua via *Codebook* pré-treinado. | Comando vetorial otimizado por renderização diferenciável. | Modulação paramétrica analítica direta em nós de Bézier. |
| **Capacidade** | Baixa (~1 bit por caractere). | Média (focada em resistência à impressão). | **Alta (Multinível - múltiplos bits por caractere).** |
| **Decodificação** | Exige Redes Neurais / Inteligência Artificial pesada. | Comparação direta de tensores de imagem. | **Determinística (Equações analíticas de geometria diferencial).** |
| **Dependência** | Necessita de biblioteca externa de fontes massiva. | Altamente dependente do ambiente de renderização. | **Autônoma (Baseada nas propriedades intrínsecas do glifo).** |

---

## 3. Simulação Matemática: Modulação da Letra "o"
A letra "o" idealizada é representada computacionalmente por uma curva de Bézier cúbica fechada, definida parametricamente por:

$$B(t) = (1-t)^3 P_0 + 3(1-t)^2 t P_1 + 3(1-t) t^2 P_2 + t^3 P_3, \quad t \in [0, 1]$$

Onde $P_0$ e $P_3$ são os pontos de ancoragem e $P_1$, $P_2$ são os **nós de controle** que ditam a curvatura do arco superior esquerdo do "o".

### Processo de Injeção de Dados (Codificação)
Deseja-se ocultar o bloco binário `1011` na curvatura do caractere. 
1. O algoritmo mapeia o vetor de bits para um multiplicador de perturbação discreto $lpha$.
2. Aplica-se um deslocamento infinitesimal $\Delta$ na coordenada do nó de controle $P_1(x, y)$:

$$P_1' = P_1 + \Delta \cdot lpha$$

Se as coordenadas originais de $P_1$ eram $(120.000, 450.000)$, após a modulação multinível elas passam a ser, por exemplo, $(120.004, 450.002)$. Visualmente, a mudança é invisível ao olho humano, mas computacionalmente detectável.

---

## 4. Formulação Analítica da Extração por Centroide Subpixel
Para mitigar os efeitos destrutivos do processo de rasterização e do *antialiasing* nas bordas dos caracteres, o algoritmo receptor descarta o rastreamento discreto de pixels e adota uma abordagem contínua baseada na **Teoria de Momentos Geométricos Bidimensionais**.

### 4.1 O Modelo do Operador de Rasterização
Seja $f(x, y) \in \{0, 1\}$ a função indicadora do glifo ideal no domínio contínuo $\mathbb{R}^2$ ($1$ para o interior da linha, $0$ para o fundo). O processo de rasterização com *antialiasing* aplicado pelo sistema operacional pode ser modelado pela convolução de $f(x,y)$ com um núcleo de espalhamento pontual (PSF) gaussiano $G_\sigma(x, y)$, seguido por uma amostragem na grade discreta de pixels $\mathbb{Z}^2$:

$$I(x, y) = \left( f * G_\sigma ight)(x, y) = \iint_{\mathbb{R}^2} f(	au_x, 	au_y) \cdot rac{1}{2\pi\sigma^2} e^{-rac{(x-	au_x)^2 + (y-	au_y)^2}{2\sigma^2}} d	au_x d	au_y$$

Onde $I(x, y) \in [0, 1]$ representa a intensidade normalizada de cinza do pixel na coordenada discreta $(x, y)$. Esse borramento destrói a transição abrupta da borda, mas preserva a assinatura energética da perturbação geométrica.

### 4.2 Isolamento de Regiões de Interesse (ROI)
O receptor executa uma segmentação morfológica preliminar para delimitar uma Janela de Interpolação compacta $W \subset \mathbb{Z}^2$ centrada na vizinhança nominal onde o nó de controle perturbado $P_1'$ exerce sua máxima influência topológica (suportes compactos da função spline).

### 4.3 Equações dos Momentos Geométricos e do Centroide Subpixel
O momento geométrico de ordem estatística $(p + q)$ de uma imagem de intensidade discreta $I(x, y)$ dentro da janela $W$ é definido por:

$$M_{pq} = \sum_{x \in W} \sum_{y \in W} x^p \cdot y^q \cdot I(x, y)$$

Para estimar a posição deslocada do contorno com precisão infinitesimal de subpixel, calculamos o momento de ordem zero $M_{00}$ (massa total de energia da borda suavizada) e os momentos de primeira ordem $M_{10}$ e $M_{01}$:

*   **Massa de Energia Local ($M_{00}$):**
    $$M_{00} = \sum_{x \in W} \sum_{y \in W} I(x, y)$$

*   **Centro de Massa Coordenado ($ar{x}, ar{y}$):**
    $$ar{x} = rac{M_{10}}{M_{00}} = rac{\sum_{x} \sum_{y} x \cdot I(x, y)}{\sum_{x} \sum_{y} I(x, y)}$$
    $$ar{y} = rac{M_{01}}{M_{00}} = rac{\sum_{x} \sum_{y} y \cdot I(x, y)}{\sum_{x} \sum_{y} I(x, y)}$$

### 4.4 Extração Determinística da Mensagem Oculta
Pelo teorema da linearidade do centroide sob operadores de convolução simétricos, o centro de massa subpixel calculado $(ar{x}, ar{y})$ mapeia-se de forma bijetora ao ponto de controle modificado $P_1'(x', y')$, descontado o vetor de translação sistemática do layout da página $\mathbf{T}$:

$$egin{pmatrix} ar{x} \ ar{y} \end{pmatrix} = P_1' + \mathbf{T} = P_1 + (\Delta \cdot lpha) + \mathbf{T}$$

Isolando o vetor de perturbação original através da diferença em relação ao glifo canônico de referência (âncora métrica do alfabeto da fonte):

$$\Delta \cdot lpha = egin{pmatrix} ar{x} \ ar{y} \end{pmatrix} - P_1 - \mathbf{T}$$

O multiplicador discreto $lpha$ é extraído aplicando um quantizador de distância euclidiana mínima em relação ao espaço de estados de codificação $\mathcal{A}$:

$$lpha = rg\min_{a \in \mathcal{A}} \left\| \left( egin{pmatrix} ar{x} \ ar{y} \end{pmatrix} - P_1 - \mathbf{T} ight) - \Delta \cdot a ight\|_2$$

Uma vez obtido $lpha$, realiza-se a conversão inversa para o arranjo binário original (`1011`), decodificando o fluxo com total imunidade ao borramento do *antialiasing*.
