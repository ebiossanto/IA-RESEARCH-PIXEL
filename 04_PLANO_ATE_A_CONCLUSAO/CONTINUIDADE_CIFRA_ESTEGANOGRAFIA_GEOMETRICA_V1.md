# DOCUMENTO DE CONTINUIDADE --- CIFRA/ESTEGANOGRAFIA GEOMÉTRICA MULTINÍVEL DE GLIFOS

## Versão 1.0 --- revisão crítica, formalização, testes e plano até conclusão

**Projeto:** modulação geométrica de glifos com curvas de Bézier\
**Objetivo:** desenvolver e validar um sistema de esteganografia
tipográfica robusto, simples, determinístico e, quando combinado com
criptografia autenticada, apto a transportar dados secretos sem alterar
o texto visível.\
**Status:** conceito promissor, mas ainda não demonstrado como sistema
robusto nem como nova cifra criptográfica.

------------------------------------------------------------------------

# 1. Ponto de partida

O material de origem propõe esconder informação diretamente na geometria
dos glifos, principalmente por:

1.  inclinação;
2.  coordenadas de pontos de controle Bézier;
3.  espessura/estrutura local do traço.

A hipótese é que múltiplas propriedades geométricas possam carregar
vários bits por caractere e que a informação possa sobreviver à
rasterização. O documento original também propõe usar momentos
geométricos e centroides para recuperar deslocamentos subpixel.

O conceito inicial é cientificamente interessante, mas algumas
afirmações precisam ser corrigidas antes de qualquer reivindicação de
novidade ou robustez.

------------------------------------------------------------------------

# 2. Veredito técnico inicial

## 2.1 O que permanece forte

A parte realmente promissora é:

> **codificação determinística em um espaço geométrico contínuo do
> glifo, seguida de quantização em um codebook robusto e decodificação
> por características geométricas normalizadas.**

Isso é mais preciso do que simplesmente dizer "mover pontos Bézier".

A arquitetura pode ser resumida como:

\[ m `\rightarrow `{=tex}E_K(m) `\rightarrow `{=tex}C
`\rightarrow `{=tex}`\theta `{=tex}`\rightarrow `{=tex}G\_`\theta`{=tex}
`\rightarrow `{=tex}R(G\_`\theta`{=tex})
`\rightarrow `{=tex}`\Phi`{=tex}(`\cdot`{=tex})
`\rightarrow `{=tex}`\hat `{=tex}m. \]

Onde:

-   (m): mensagem;
-   (E_K): cifragem/embaralhamento autenticado dependente da chave;
-   (C): sequência codificada com redundância;
-   (`\theta`{=tex}): vetor de parâmetros geométricos;
-   (G\_`\theta`{=tex}): glifo modificado;
-   (R): cadeia de renderização/transmissão;
-   (`\Phi`{=tex}): extrator de características;
-   (`\hat `{=tex}m): mensagem recuperada.

## 2.2 O que precisa ser abandonado ou reformulado

### A. "Invariância topológica"

Não é uma formulação adequada.

Uma pequena alteração de ponto de controle preserva, em alguns casos, a
topologia do glifo, mas isso não torna a informação codificada
"topologicamente invariante".

**Substituição recomendada:**

> **Robustez geométrica sob transformações de renderização e
> aquisição.**

Ou, de forma curta:

> **Invariância de características normalizadas sob o canal de
> aquisição.**

### B. "Imunidade à rasterização"

Também não pode ser afirmada.

Rasterização, antialiasing, escala, hinting, compressão, blur, rotação e
fotografia podem atenuar ou destruir sinais geométricos pequenos.

A formulação correta é:

> **o método busca uma representação geométrica cuja informação
> permaneça detectável após uma classe especificada de transformações de
> rasterização e aquisição.**

Isso transforma uma afirmação absoluta em uma hipótese experimental
testável.

### C. "Perturbação infinitesimal"

Não é desejável operacionalmente.

Se (`\Delta`{=tex}`\to0`{=tex}), o sinal tende a ficar indistinguível do
ruído do canal:

\[ `\operatorname{SNR}`{=tex}(`\Delta`{=tex})`\rightarrow0`{=tex}. \]

Portanto, a meta não deve ser uma perturbação infinitesimal, mas uma
perturbação:

\[
`\Delta`{=tex}*{`\min`{=tex}}`\leq `{=tex}`\Delta`{=tex}`\leq`{=tex}`\Delta`{=tex}*{`\max`{=tex}}
\]

que simultaneamente satisfaça:

1.  detectabilidade;
2.  imperceptibilidade;
3.  estabilidade tipográfica.

### D. "Três eixos ortogonais"

Ângulo, ponto de controle e espessura não são automaticamente três
coordenadas ortogonais independentes. Seus efeitos visuais podem ser
correlacionados.

O modelo deve tratar os parâmetros como um vetor:

\[ `\theta`{=tex}=(`\theta`{=tex}\_1,`\ldots`{=tex},`\theta`{=tex}\_d)
\]

e medir empiricamente a matriz de sensibilidade/correlação.

### E. "Cifra"

Esteganografia e criptografia devem ser separadas.

O mecanismo geométrico é um **canal de ocultação**.

A confidencialidade deve vir de uma cifra autenticada convencional:

\[ c=`\operatorname{AEAD}`{=tex}\_K(m,`\mathrm{AAD}`{=tex}). \]

O sistema completo pode então ser chamado de:

> **sistema criptográfico-esteganográfico**

e não de "nova cifra" até existir uma construção criptográfica própria
com prova de segurança.

------------------------------------------------------------------------

# 3. O que a literatura já estabeleceu

A hipótese de que alterações geométricas de glifos podem transportar
informação através de documentos digitais, imagens e impressão já foi
demonstrada pelo **FontCode**. O trabalho modifica glifos, utiliza um
codebook e possui decodificação de imagens e material impresso; também
utiliza correção de erros. Portanto, essas propriedades não podem ser
apresentadas isoladamente como inéditas.

O próprio FontCode afirma que trabalha com perturbações de largura,
altura e curvas dos glifos e que recupera informação de imagens e
impressões. citeturn0search0turn0search3

Também existe o **AutoStegaFont**, que sintetiza fontes vetoriais e
utiliza rasterização diferenciável para ligar o domínio vetorial ao
domínio de imagem, com robustez demonstrada para screenshots de baixa
resolução, impressão e fotografia. citeturn0search11

Além disso, trabalhos posteriores estudaram watermarking de fontes com
modificação de centroides e robustez contra impressão, fotografia e
digitalização. citeturn0search4

Logo:

\[
`\boxed{\text{a ideia geral de esteganografia por perturbação de glifos não é nova.}}`{=tex}
\]

Mas isso **não elimina** a possibilidade de contribuição original.

------------------------------------------------------------------------

# 4. Onde procurar a originalidade real

A originalidade deverá ser demonstrada por uma combinação concreta, não
por uma única operação.

A hipótese de contribuição é:

## 4.1 Codec geométrico analítico de baixa complexidade

Em vez de depender de uma rede neural para gerar/reconhecer os glifos,
construir:

\[ `\theta `{=tex}= f_K(b) \]

por regras matemáticas determinísticas.

O receptor utiliza:

\[ `\hat `{=tex}b = Q_K(`\Phi`{=tex}(G)). \]

A contribuição seria demonstrar que um codec puramente geométrico
consegue atingir uma determinada taxa de erro sob uma classe de canais,
com custo computacional muito menor.

## 4.2 Codebook multidimensional

Cada símbolo secreto não precisa corresponder a uma única perturbação.

Podemos construir:

\[ `\mathcal `{=tex}C= {c_0,c_1,`\ldots`{=tex},c\_{M-1}}, `\qquad`{=tex}
c_i`\in`{=tex}`\mathbb `{=tex}R\^d. \]

Por exemplo:

\[
c_i=(`\Delta `{=tex}x,`\Delta `{=tex}y,`\Delta `{=tex}w,`\Delta`{=tex}`\alpha`{=tex}).
\]

Então cada glifo carrega:

\[ `\log`{=tex}\_2 M \]

bits antes da codificação de canal.

## 4.3 Distância geométrica como critério de projeto

O codebook deve maximizar:

\[ d\_{`\min`{=tex}} = `\min`{=tex}\_{i`\ne `{=tex}j}d(c_i,c_j) \]

sujeito a:

\[
D\_{`\mathrm{vis}`{=tex}}(c_i,c_0)`\leq `{=tex}`\tau`{=tex}\_{`\mathrm{vis}`{=tex}}
\]

e

\[
D\_{`\mathrm{shape}`{=tex}}(c_i,c_0)`\leq`{=tex}`\tau`{=tex}\_{`\mathrm{shape}`{=tex}}.
\]

Isso transforma a criação do código em um problema matemático de
**packing em espaço de características**.

Esta é uma direção particularmente promissora.

------------------------------------------------------------------------

# 5. Nova formulação matemática

## 5.1 Espaço geométrico do glifo

Para cada caractere (g), defina um vetor de características:

\[ `\Phi`{=tex}(g)=
(`\phi`{=tex}\_1(g),`\phi`{=tex}\_2(g),`\ldots`{=tex},`\phi`{=tex}\_d(g)).
\]

Exemplos:

-   centroide;
-   momentos centrais;
-   largura normalizada;
-   altura normalizada;
-   espessura local;
-   curvatura média;
-   curvatura máxima;
-   posições relativas de pontos característicos;
-   assinaturas de distância ao esqueleto;
-   Fourier descriptors do contorno.

O ponto importante é:

> **não depender diretamente de coordenadas absolutas.**

------------------------------------------------------------------------

# 6. Normalização geométrica

Antes de extrair a mensagem, o receptor deve remover transformações que
não carregam informação.

Defina uma transformação de normalização:

\[ N:`\mathcal `{=tex}I`\rightarrow`{=tex}`\mathcal `{=tex}I' \]

que estime:

-   translação;
-   escala;
-   rotação;
-   eventualmente cisalhamento moderado.

Depois:

\[ `\Phi`{=tex}\_N(g)=`\Phi`{=tex}(N(g)). \]

Assim, uma transformação física aproximada

\[ g' = A g+t \]

pode ser reduzida a uma forma canônica.

Isso é essencial para resistência a:

-   zoom;
-   resolução;
-   posição;
-   pequena rotação;
-   fotografia.

------------------------------------------------------------------------

# 7. Modelo correto do canal

O canal não deve ser tratado como simples rasterização.

Defina:

\[ Y = R\_{`\omega`{=tex}}(G\_`\theta`{=tex}) \]

onde (`\omega`{=tex}) representa condições desconhecidas.

Uma decomposição útil é:

\[ R\_`\omega `{=tex}= R\_{`\mathrm{font}`{=tex}} `\circ`{=tex}
R\_{`\mathrm{raster}`{=tex}} `\circ`{=tex} R\_{`\mathrm{blur}`{=tex}}
`\circ`{=tex} R\_{`\mathrm{scale}`{=tex}} `\circ`{=tex}
R\_{`\mathrm{camera}`{=tex}} `\circ`{=tex}
R\_{`\mathrm{compression}`{=tex}} `\circ`{=tex}
R\_{`\mathrm{noise}`{=tex}}. \]

O objetivo passa a ser encontrar um codebook que mantenha:

\[ P(`\hat `{=tex}b=b)`\geq 1`{=tex}-`\varepsilon`{=tex} \]

para uma classe definida de (`\omega`{=tex}).

Isso é uma especificação verificável.

------------------------------------------------------------------------

# 8. Teste matemático já realizado

Foi feita uma simulação numérica de um glifo aproximadamente circular
construído por segmentos Bézier cúbicos, com perturbação de um ponto de
controle e rasterização por supersampling.

Para uma imagem de 200×200 pixels, observou-se que pequenas perturbações
produzem deslocamentos mensuráveis do centroide, mas muito menores que a
perturbação geométrica original.

Exemplo da simulação:

    Perturbação do controle   deslocamento aproximado do centroide
  ------------------------- --------------------------------------
                     0,5 px                               0,013 px
                       1 px                               0,019 px
                       2 px                               0,042 px
                       4 px                               0,089 px
                       8 px                               0,188 px

O resultado é importante:

\[
`\boxed{\text{o centroide pode carregar sinal subpixel, mas o sinal não é automaticamente robusto.}}`{=tex}
\]

O experimento também mostrou que blur gaussiano moderado não destruiu
imediatamente essa tendência.

Isso, porém, é apenas um **teste sintético**, não uma validação de fonte
real, câmera, impressão ou ambiente operacional.

------------------------------------------------------------------------

# 9. Consequência fundamental do teste

A proposta original dizia, em essência:

\[ `\Delta`{=tex}`\approx0`{=tex}
`\quad`{=tex}`\Rightarrow`{=tex}`\quad`{=tex}
`\text{invisível e recuperável}`{=tex}. \]

O teste indica que isso precisa ser substituído por:

\[ `\boxed{
\Delta^*
=
\arg\max_{\Delta}
\left[
\text{robustez}
-
\lambda\,\text{visibilidade}
\right].
}`{=tex} \]

Portanto, o problema central é um problema de otimização.

------------------------------------------------------------------------

# 10. O problema central de otimização

Para cada símbolo (s), procurar:

\[ `\theta`{=tex}*s = `\arg`{=tex}`\max`{=tex}*{`\theta`{=tex}}
J(`\theta`{=tex}) \]

com

\[ J(`\theta`{=tex}) =
`\underbrace{R(\theta)}`{=tex}\_{`\text{robustez}`{=tex}} -
`\lambda`{=tex}*1
`\underbrace{V(\theta)}`{=tex}*{`\text{visibilidade}`{=tex}} -
`\lambda`{=tex}*2
`\underbrace{C(\theta)}`{=tex}*{`\text{custo/complexidade}`{=tex}}. \]

Uma formulação mais rigorosa é:

\[ `\max`{=tex}*{`\mathcal `{=tex}C}
d*{`\min`{=tex}}(`\mathcal `{=tex}C) \]

sujeito a

\[ D\_{`\mathrm{perceptual}`{=tex}}(c_i,c_0)`\leq`{=tex}`\tau`{=tex}, \]

\[ D\_{`\mathrm{valid}`{=tex}}(c_i,c_0)`\leq`{=tex}`\tau`{=tex}\_g. \]

Este passa a ser o núcleo matemático do projeto.

------------------------------------------------------------------------

# 11. Codebook multidimensional

Uma construção inicial deve usar poucos símbolos.

Por exemplo:

\[ M=4,;8,;16. \]

Para (M=16), cada glifo carrega potencialmente:

\[ `\log`{=tex}\_2(16)=4`\text{ bits}`{=tex}. \]

Mas essa capacidade só vale se os 16 estados forem separáveis após o
canal.

Portanto:

\[ `\boxed{
\text{capacidade efetiva}
<
\text{capacidade geométrica nominal}.
}`{=tex} \]

A capacidade efetiva deverá ser medida experimentalmente.

------------------------------------------------------------------------

# 12. Estratégia recomendada: começar com 4 estados

Não começar com 16 estados.

Primeiro construir:

\[ `\mathcal `{=tex}C_4={c_0,c_1,c_2,c_3}. \]

Cada estado carrega 2 bits.

O motivo é matemático:

\[ d\_{`\min`{=tex}}(`\mathcal `{=tex}C_4) \]

é mais fácil de maximizar e validar.

Depois:

\[ 4`\rightarrow8`{=tex}`\rightarrow16`{=tex}`\rightarrow32`{=tex}. \]

A cada aumento, medir:

-   BER;
-   taxa útil;
-   visibilidade;
-   robustez;
-   tempo de decodificação.

------------------------------------------------------------------------

# 13. Decodificação por distância

Após extrair:

\[ z=`\Phi`{=tex}\_N(g) \]

o receptor calcula:

\[ `\hat `{=tex}s = `\arg`{=tex}`\min`{=tex}\_s d_W(z,c_s) \]

onde

\[ d_W(z,c_s) = `\sqrt{(z-c_s)^T W(z-c_s)}`{=tex} \]

e (W) é uma matriz de pesos.

Isso permite dar maior peso às características mais estáveis.

------------------------------------------------------------------------

# 14. Mahalanobis: evolução importante

Se o ruído tiver covariância:

\[ `\Sigma`{=tex} \]

podemos usar:

\[ d_M(z,c_s) = `\sqrt{(z-c_s)^T\Sigma^{-1}(z-c_s)}`{=tex}. \]

Isso é superior a usar distância euclidiana quando:

-   algumas características são muito mais ruidosas;
-   características são correlacionadas;
-   diferentes canais deformam o glifo de maneira desigual.

Esta é uma das melhorias matemáticas mais importantes propostas para a
continuidade.

------------------------------------------------------------------------

# 15. Centroide: uso correto

O centroide continua sendo uma boa característica, mas não deve ser a
única.

Para uma imagem (I(x,y)), usar:

\[ M\_{00}=`\sum`{=tex}\_{x,y}I(x,y) \]

e

\[ `\bar `{=tex}x= `\frac{\sum xI(x,y)}{M_{00}}`{=tex}, `\qquad`{=tex}
`\bar `{=tex}y= `\frac{\sum yI(x,y)}{M_{00}}`{=tex}. \]

A ideia de utilizar intensidade de pixels para obter localização
subpixel é válida sob hipóteses adequadas.

Mas não é correto afirmar que o centroide é invariável ao antialiasing
em geral.

Ele só apresenta comportamento previsível quando:

1.  a janela contém a mesma massa relevante;
2.  a PSF é conhecida ou aproximadamente simétrica;
3.  não há clipping significativo;
4.  a transformação geométrica é controlada.

Logo:

\[ `\boxed{
\text{centroide = característica robusta potencial, não invariância universal.}
}`{=tex} \]

------------------------------------------------------------------------

# 16. Melhor arquitetura de características

A primeira versão do sistema deve utilizar:

\[ `\Phi`{=tex}(g)= \[ x_c,, y_c,, `\mu`{=tex}*{20},, `\mu`{=tex}*{02},,
`\mu`{=tex}\_{11},, w,, h\]. \]

Onde:

\[ `\mu`{=tex}\_{pq} = `\sum`{=tex} (x-`\bar `{=tex}x)\^p
(y-`\bar `{=tex}y)\^q I(x,y). \]

Depois normalizar por escala.

Isso fornece informação de posição e forma.

------------------------------------------------------------------------

# 17. Características diferenciais de maior interesse

Uma evolução posterior é utilizar curvatura.

Para uma curva paramétrica:

\[ r(t)=(x(t),y(t)), \]

a curvatura é:

\[ `\kappa`{=tex}(t)= `\frac{|x'(t)y''(t)-y'(t)x''(t)|}`{=tex}
{(x'(t)^2+y'(t)^2)\^{3/2}}. \]

Isso permite codificar informação local sem depender diretamente da
posição absoluta.

Porém, curvatura estimada de uma imagem ruidosa é instável.

Portanto:

\[ `\boxed{\text{curvatura deve ser fase 2, não fase 1.}}`{=tex} \]

------------------------------------------------------------------------

# 18. Protocolo de sincronização

O sistema precisa resolver um problema ignorado pela versão inicial:
saber quais glifos carregam dados e em que ordem.

Proposta:

\[ `\text{HEADER}`{=tex} `\Vert`{=tex} `\text{PAYLOAD}`{=tex}
`\Vert`{=tex} `\text{CRC/AUTH}`{=tex} `\Vert`{=tex} `\text{TAIL}`{=tex}.
\]

Mas o cabeçalho não deve depender de posições absolutas.

Uma alternativa melhor é:

-   utilizar apenas determinados caracteres;
-   derivar a seleção por PRF;
-   utilizar marcações estruturais;
-   inserir um pequeno preâmbulo robusto.

------------------------------------------------------------------------

# 19. Seleção secreta dos glifos

Com uma chave (K), definir:

\[ i_j=`\operatorname{PRF}`{=tex}\_K(j)`\bmod `{=tex}N. \]

Assim, apenas determinados caracteres do texto são portadores.

Isso tem duas vantagens:

1.  reduz a exposição estatística;
2.  permite que a seleção pareça não determinística.

A mensagem continua sendo criptografada separadamente.

------------------------------------------------------------------------

# 20. Criptografia correta

O pipeline recomendado é:

\[ m `\xrightarrow{\mathrm{AEAD}_K}`{=tex} c
`\xrightarrow{\mathrm{ECC}}`{=tex} c'
`\xrightarrow{\mathrm{Embed}}`{=tex} G. \]

Na extração:

\[ G' `\xrightarrow{\mathrm{Decode}}`{=tex} `\hat `{=tex}c'
`\xrightarrow{\mathrm{ECC}^{-1}}`{=tex} `\hat `{=tex}c
`\xrightarrow{\mathrm{AEAD}^{-1}}`{=tex} `\hat `{=tex}m. \]

Assim, o sistema ganha:

-   confidencialidade;
-   integridade;
-   autenticação;
-   tolerância a erros do canal.

Não é necessário inventar uma cifra criptográfica para validar a ideia
geométrica.

------------------------------------------------------------------------

# 21. Correção de erros

O canal é ruidoso.

Logo, não devemos exigir:

\[ P_e=0. \]

Devemos projetar:

\[ P_e \< p\_{`\max`{=tex}}. \]

Uma primeira versão pode usar códigos de bloco simples.

Depois testar:

-   BCH;
-   Reed--Solomon;
-   LDPC;
-   códigos concatenados.

O FontCode já demonstra a importância de redundância/correção de erros
em glyph steganography. citeturn0search0turn0search3

Portanto, a contribuição não pode ser simplesmente "usar Reed--Solomon".

------------------------------------------------------------------------

# 22. O verdadeiro problema de capacidade

Se houver (N) glifos portadores e (M) estados:

\[ C\_{`\mathrm{nominal}`{=tex}} = N`\log`{=tex}\_2M. \]

Mas com erro:

\[ C\_{`\mathrm{efetiva}`{=tex}} \< N`\log`{=tex}\_2M. \]

Uma estimativa experimental pode usar a matriz de confusão dos símbolos.

Se:

\[ P(`\hat `{=tex}s\|s) \]

for a matriz de canal, a capacidade do código geométrico poderá ser
estudada como capacidade de canal discreto.

Isso cria uma ponte interessante entre:

-   geometria;
-   teoria da informação;
-   tipografia;
-   esteganografia.

------------------------------------------------------------------------

# 23. Nova contribuição teórica potencial

Modelar o sistema como um **canal geométrico discreto**:

\[ S`\rightarrow `{=tex}Y \]

onde:

\[ S`\in`{=tex}{0,`\ldots`{=tex},M-1} \]

é o símbolo geométrico e (Y) é o vetor de características após o canal.

A pesquisa pode procurar:

\[ C= `\max`{=tex}\_{P(S)} I(S;Y). \]

Essa formulação é muito mais forte cientificamente do que apenas dizer
"4 bits por letra".

------------------------------------------------------------------------

# 24. Critério de robustez

Para cada transformação (`\omega`{=tex}), medir:

\[ BER(`\omega`{=tex}) = `\frac{\#\text{bits incorretos}}`{=tex}
{#`\text{bits enviados}`{=tex}}. \]

Também:

\[ SER(`\omega`{=tex}) = `\frac{\#\text{símbolos incorretos}}`{=tex}
{#`\text{símbolos enviados}`{=tex}}. \]

E:

\[ FER(`\omega`{=tex}) = `\frac{\#\text{frames incorretos}}`{=tex}
{#`\text{frames enviados}`{=tex}}. \]

------------------------------------------------------------------------

# 25. Matriz de testes obrigatória

## Digital

1.  PNG sem compressão;
2.  JPEG qualidade 100;
3.  JPEG 90;
4.  JPEG 75;
5.  JPEG 50;
6.  escala 0,5×;
7.  escala 1×;
8.  escala 2×;
9.  blur;
10. ruído;
11. rotação;
12. recorte.

## Documento

13. PDF;
14. conversão PDF → imagem;
15. screenshot.

## Físico

16. impressão laser;
17. impressão jato de tinta;
18. fotografia;
19. scanner;
20. fotografia inclinada.

## Tipográfico

21. tamanhos de fonte;
22. diferentes fontes;
23. caracteres diferentes;
24. bold;
25. italic.

------------------------------------------------------------------------

# 26. Experimentos que precisam ser realizados

## Experimento A --- capacidade

Determinar:

\[ M\_{`\max`{=tex}} \]

para cada tamanho de glifo.

## Experimento B --- robustez

Determinar:

\[ BER(`\omega`{=tex}) \]

para cada transformação.

## Experimento C --- imperceptibilidade

Comparar:

\[ D\_{`\mathrm{perceptual}`{=tex}}. \]

Idealmente combinar:

-   avaliação humana;
-   métricas tipográficas;
-   distância de imagem.

## Experimento D --- comparação

Comparar a mesma tarefa contra:

-   baseline sem codificação;
-   codebook simples;
-   método geométrico proposto;
-   métodos publicados quando uma implementação reproduzível estiver
    disponível.

------------------------------------------------------------------------

# 27. Provas matemáticas necessárias

A pesquisa não precisa de uma "prova de segurança criptográfica" para
provar que o codec geométrico funciona.

As provas devem ser separadas.

## Prova 1 --- estabilidade da normalização

Demonstrar que pequenas transformações de escala/rotação produzem erro
limitado em (`\Phi`{=tex}\_N).

Forma desejada:

\[ \| `\Phi`{=tex}\_N(T(g))-`\Phi`{=tex}\_N(g)\| `\leq`{=tex} L\|T-I\|.
\]

## Prova 2 --- separação do codebook

Demonstrar:

\[ d\_{`\min`{=tex}}\>2`\eta`{=tex} \]

quando o erro de extração é limitado por:

\[ \|`\epsilon`{=tex}\|`\leq`{=tex}`\eta`{=tex}. \]

Então a decisão pelo vizinho mais próximo é correta.

## Prova 3 --- estabilidade do decoder

Se:

\[ \|`\hat `{=tex}z-z\|`\leq`{=tex}`\eta`{=tex} \]

e

\[ 2`\eta`{=tex}\<d\_{`\min`{=tex}}, \]

então:

\[ `\hat `{=tex}s=s. \]

Esta é uma prova simples e extremamente útil.

## Prova 4 --- capacidade

Determinar empiricamente ou teoricamente:

\[ I(S;Y). \]

## Prova 5 --- segurança esteganográfica

Não basta a robustez.

É necessário estudar se um detector consegue distinguir:

\[ H_0:`\text{glifo original}`{=tex} \]

de

\[ H_1:`\text{glifo codificado}`{=tex}. \]

------------------------------------------------------------------------

# 28. Modelo de segurança esteganográfica

Um atacante pode conhecer:

-   fonte;
-   algoritmo;
-   formato;
-   método de extração.

A chave deve continuar secreta.

Modelo:

\[ `\operatorname{Adv}`{=tex}\_{`\mathrm{stego}`{=tex}} =
`\left`{=tex}\| P\[D(G_0)=1\] - P\[D(G_K)=1\] `\right`{=tex}\|. \]

Quanto menor, melhor.

Esse teste deve ser separado da capacidade de decodificação.

------------------------------------------------------------------------

# 29. Ataques que precisam ser estudados

### Ataque 1 --- comparação com fonte original

O adversário possui o documento original.

Então pode calcular:

\[ `\Delta `{=tex}G=G_K-G_0. \]

Isso é um ataque forte.

### Ataque 2 --- detector estatístico

Sem original, o atacante pode procurar anomalias:

-   centroides;
-   espessura;
-   curvatura;
-   distribuição de largura.

### Ataque 3 --- re-renderização

Converter:

\[ PDF`\rightarrow `{=tex}TXT`\rightarrow `{=tex}PDF. \]

### Ataque 4 --- troca de fonte

Testar se o canal destrói completamente o payload.

### Ataque 5 --- OCR

Verificar se a mensagem permanece invisível semanticamente.

------------------------------------------------------------------------

# 30. Melhor decisão arquitetural

A versão 1 deve ser:

\[ `\boxed{
\text{4 estados}
+
\text{2–4 características}
+
\text{normalização}
+
\text{distância Mahalanobis}
+
\text{ECC}
+
\text{AEAD}
}`{=tex} \]

Não começar com:

-   IA;
-   dezenas de parâmetros;
-   16/32 estados;
-   curvatura de alta ordem;
-   impressão;
-   múltiplas fontes.

Primeiro provar o núcleo.

------------------------------------------------------------------------

# 31. Protótipo mínimo

Pipeline:

``` text
Mensagem
   ↓
AEAD
   ↓
Codificador de erro
   ↓
mapeamento de 2 bits → estado 0..3
   ↓
codebook geométrico
   ↓
modificação Bézier
   ↓
renderização
   ↓
imagem
   ↓
segmentação do glifo
   ↓
normalização
   ↓
extração de características
   ↓
distância Mahalanobis
   ↓
estado 0..3
   ↓
ECC
   ↓
AEAD
   ↓
Mensagem
```

------------------------------------------------------------------------

# 32. Regra de simplicidade

Uma regra deve governar o projeto:

> **cada componente só permanece se resolver um problema mensurável.**

Se duas características carregam essencialmente a mesma informação,
remover uma.

Se uma etapa não melhora BER, capacidade ou segurança, removê-la.

Isso impede que o projeto vire um sistema excessivamente complexo.

------------------------------------------------------------------------

# 33. O que NÃO deve ser alegado

Até haver experimentos:

-   não dizer "imune à rasterização";
-   não dizer "indetectável";
-   não dizer "inédito";
-   não dizer "criptograficamente seguro";
-   não dizer "4 bits por caractere" como capacidade garantida;
-   não dizer "subpixel sempre recuperável";
-   não dizer que o método é topologicamente invariante.

------------------------------------------------------------------------

# 34. O que pode ser alegado depois dos testes

Se os experimentos confirmarem:

> "O método apresentou recuperação de X% sob as condições Y."

E:

> "O codec determinístico atingiu Z bits úteis por glifo no conjunto
> experimental."

E:

> "A decodificação não utiliza modelo neural."

Essas são afirmações verificáveis.

------------------------------------------------------------------------

# 35. Critério de sucesso do projeto

O projeto será considerado tecnicamente concluído se demonstrar:

### S1 --- Codificação

Mensagem arbitrária convertida em sequência geométrica.

### S2 --- Decodificação

Recuperação automática.

### S3 --- Robustez

Taxa de erro aceitável sob um conjunto declarado de canais.

### S4 --- Imperceptibilidade

Perturbação visual abaixo de um limiar definido.

### S5 --- Segurança

Payload cifrado e autenticado.

### S6 --- Reprodutibilidade

Outro pesquisador consegue executar o sistema.

### S7 --- Comparação

Resultados comparados com pelo menos um baseline forte.

### S8 --- Originalidade

A contribuição é delimitada em relação à literatura existente.

------------------------------------------------------------------------

# 36. Hipótese de contribuição original mais defensável

Neste estágio, a melhor hipótese não é:

> "inventamos esteganografia geométrica de fontes."

Isso já existe.

A hipótese mais defensável é:

> **um codec esteganográfico tipográfico determinístico baseado em um
> codebook geométrico multidimensional otimizado por separação no espaço
> de características, com normalização analítica e decodificação não
> neural, cuja taxa de erro, capacidade e robustez sejam caracterizadas
> como um canal de comunicação geométrico.**

Esta formulação contém uma contribuição potencialmente publicável se os
experimentos demonstrarem vantagem ou uma propriedade nova.

------------------------------------------------------------------------

# 37. Linha de pesquisa matemática mais original

A direção mais interessante é tratar o problema como:

\[ `\boxed{
\text{Packing geométrico}
+
\text{canal ruidoso}
+
\text{restrição perceptual}.
}`{=tex} \]

Formalmente:

\[ `\max`{=tex}*{`\mathcal `{=tex}C} `\quad`{=tex}
d*{`\min`{=tex}}(`\mathcal `{=tex}C) \]

sujeito a:

\[ D\_{`\mathrm{perceptual}`{=tex}}(c_i,c_0)`\leq`{=tex}`\tau`{=tex} \]

e

\[
P_e(`\mathcal `{=tex}C,`\mathcal `{=tex}R)`\leq`{=tex}`\epsilon`{=tex}.
\]

Isso transforma o projeto em um problema matemático de
otimização/comunicação, em vez de uma coleção de truques tipográficos.

------------------------------------------------------------------------

# 38. Questões ainda abertas

1.  Qual é (M\_{`\max`{=tex}}) para cada tamanho de fonte?
2.  Qual é o (`\Delta`{=tex}\_{`\min`{=tex}}) detectável?
3.  Qual é o (`\Delta`{=tex}\_{`\max`{=tex}}) perceptualmente aceitável?
4.  Qual é a distância ótima entre estados?
5.  Quais características são mais estáveis?
6.  A normalização consegue eliminar escala/rotação sem remover o sinal?
7.  Qual é a capacidade efetiva em bits/glifo?
8.  Qual é o BER após JPEG?
9.  Qual é o BER após impressão?
10. Qual é o BER após fotografia?
11. Qual é o ganho do ECC?
12. O decoder geométrico supera uma baseline simples?
13. O método permanece seguro contra análise estatística?
14. Qual é o ganho de complexidade sobre métodos baseados em IA?
15. Existe realmente uma contribuição nova após comparação bibliográfica
    completa?

------------------------------------------------------------------------

# 39. Sequência recomendada de desenvolvimento

## Fase 1 --- prova de conceito

-   uma fonte;
-   um caractere;
-   quatro estados;
-   duas características;
-   PNG;
-   decoder determinístico.

**Objetivo:** BER próximo de zero em canal controlado.

## Fase 2 --- canal digital

Adicionar:

-   escala;
-   rotação;
-   blur;
-   JPEG;
-   ruído.

## Fase 3 --- codebook ótimo

Resolver:

\[ `\max `{=tex}d\_{`\min`{=tex}}. \]

## Fase 4 --- ECC

Medir ganho de recuperação.

## Fase 5 --- múltiplos glifos

Construir framing e sincronização.

## Fase 6 --- AEAD

Separar confidencialidade da esteganografia.

## Fase 7 --- fontes múltiplas

Testar generalização.

## Fase 8 --- impressão/fotografia

Somente depois do canal digital estar dominado.

## Fase 9 --- análise de segurança

Testar detectabilidade estatística.

## Fase 10 --- comparação científica

Comparar com literatura e estabelecer contribuição.

------------------------------------------------------------------------

# 40. Primeiro experimento obrigatório

Construir um conjunto:

\[ `\mathcal `{=tex}C_4 \]

com quatro estados:

\[ 00,;01,;10,;11. \]

Usar duas características:

\[ `\Phi`{=tex}=(`\bar `{=tex}x,`\bar `{=tex}y) \]

como versão inicial.

Depois:

1.  gerar 10.000 glifos;
2.  aplicar estados aleatórios;
3.  rasterizar;
4.  aplicar transformações;
5.  extrair (`\Phi`{=tex});
6.  estimar (`\Sigma`{=tex});
7.  classificar por Mahalanobis;
8.  produzir matriz de confusão;
9.  calcular BER/SER;
10. repetir com diferentes amplitudes.

------------------------------------------------------------------------

# 41. Segundo experimento

Comparar três decoders:

### D1 --- distância euclidiana

\[ d_2(z,c) \]

### D2 --- distância Mahalanobis

\[ d_M(z,c) \]

### D3 --- classificador linear simples

Somente como baseline.

Se D2 não melhorar D1, remover Mahalanobis da versão mínima.

------------------------------------------------------------------------

# 42. Terceiro experimento

Testar número de estados:

\[ M`\in`{=tex}{2,4,8,16,32}. \]

Construir curva:

\[ `\text{BER}`{=tex}`\times`{=tex}`\text{bits/glifo}`{=tex}. \]

O ponto ótimo não é necessariamente (M=32).

------------------------------------------------------------------------

# 43. Quarto experimento

Construir:

\[ R(`\Delta`{=tex}) \]

e

\[ V(`\Delta`{=tex}). \]

Então procurar a região:

\[ R(`\Delta`{=tex})`\geq `{=tex}R\_{`\min`{=tex}} \]

e

\[ V(`\Delta`{=tex})`\leq `{=tex}V\_{`\max`{=tex}}. \]

Essa região é o **intervalo operacional seguro**.

------------------------------------------------------------------------

# 44. Quinto experimento --- impressão

Somente depois:

\[ `\text{PDF}`{=tex} `\rightarrow`{=tex} `\text{impressão}`{=tex}
`\rightarrow`{=tex} `\text{fotografia}`{=tex} `\rightarrow`{=tex}
`\text{segmentação}`{=tex} `\rightarrow`{=tex}
`\text{normalização}`{=tex} `\rightarrow`{=tex} `\text{decoder}`{=tex}.
\]

Medir separadamente cada etapa.

Não esconder falhas acumuladas.

------------------------------------------------------------------------

# 45. Resultado esperado da pesquisa

Existem três resultados cientificamente válidos:

### Resultado A --- sucesso

Codec simples, robusto e competitivo.

### Resultado B --- sucesso parcial

Funciona bem digitalmente, mas não sobrevive à impressão.

Isso ainda pode gerar contribuição em esteganografia digital.

### Resultado C --- impossibilidade prática

A capacidade adicional não compensa a perda de
robustez/perceptibilidade.

Nesse caso, o resultado negativo também é útil: ele identifica um limite
de capacidade geométrica.

------------------------------------------------------------------------

# 46. Conclusão da revisão

O projeto **não está pronto para ser chamado de nova cifra**.

Por outro lado:

\[ `\boxed{
\text{o núcleo de pesquisa é suficientemente interessante para continuar.}
}`{=tex} \]

O maior potencial está na reformulação matemática:

\[ `\boxed{
\text{glifo}
\rightarrow
\text{espaço de características}
\rightarrow
\text{codebook}
\rightarrow
\text{canal geométrico}
\rightarrow
\text{decodificação}.
}`{=tex} \]

A ideia deixa de depender da promessa de "microdeformações invisíveis" e
passa a ser um problema mensurável de:

\[ `\boxed{
\text{packing}
+
\text{percepção}
+
\text{ruído}
+
\text{teoria da informação}.
}`{=tex} \]

Esse é o caminho que recomendo para levar o trabalho até uma conclusão
rigorosa.

------------------------------------------------------------------------

# 47. Próximo passo concreto

O próximo trabalho não deve ser escrever mais teoria.

Deve ser:

> **construir o protótipo 4-estados e medir experimentalmente o limite
> de separação do codebook.**

A sequência imediata é:

\[ `\boxed{
\mathcal C_4
\rightarrow
\Phi
\rightarrow
\Sigma
\rightarrow
d_M
\rightarrow
BER
\rightarrow
d_{\min}
}`{=tex} \]

Depois:

\[ 4`\rightarrow8`{=tex}`\rightarrow16`{=tex}. \]

Somente após essa etapa devemos investir em impressão, fotografia e
análise criptográfica.

------------------------------------------------------------------------

# 48. Checklist de conclusão

-   [ ] Modelo matemático formal
-   [ ] Codebook 4 estados
-   [ ] Decoder determinístico
-   [ ] Normalização
-   [ ] Matriz de confusão
-   [ ] BER
-   [ ] SER
-   [ ] FER
-   [ ] (d\_{`\min`{=tex}})
-   [ ] análise de (`\Sigma`{=tex})
-   [ ] comparação Euclidiana/Mahalanobis
-   [ ] 8 estados
-   [ ] 16 estados
-   [ ] ECC
-   [ ] framing
-   [ ] seleção por chave
-   [ ] AEAD
-   [ ] testes JPEG
-   [ ] testes de escala
-   [ ] testes de rotação
-   [ ] testes de blur
-   [ ] testes de ruído
-   [ ] testes de impressão
-   [ ] testes de fotografia
-   [ ] teste perceptual
-   [ ] ataque estatístico
-   [ ] comparação bibliográfica
-   [ ] demonstração de originalidade
-   [ ] reprodução independente
-   [ ] artigo técnico

------------------------------------------------------------------------

# 49. Registro de decisão

**Decisão arquitetural V1:**

> Não tentar criar uma nova cifra criptográfica neste estágio. Criar
> primeiro um **codec esteganográfico geométrico determinístico**,
> avaliá-lo como canal de comunicação e acoplar criptografia autenticada
> apenas como camada de segurança.

**Decisão matemática V1:**

> Tratar os estados dos glifos como pontos em um espaço de
> características e maximizar sua separação sob uma restrição
> perceptual.

**Decisão experimental V1:**

> Quatro estados, duas características, um glifo, uma fonte, canal
> digital controlado.

**Decisão de nomenclatura:**

> Evitar "topológica", "imune", "infinitesimal" e "inédita" até haver
> demonstração formal.

------------------------------------------------------------------------

# 50. Tese central para a continuidade

A pergunta científica principal passa a ser:

\[ `\boxed{
\text{Qual é a maior quantidade de informação que pode ser codificada na geometria de um glifo,}
}`{=tex} \]

\[ `\boxed{
\text{sob uma restrição de imperceptibilidade e uma classe definida de transformações do canal,}
}`{=tex} \]

\[ `\boxed{
\text{utilizando decodificação geométrica determinística?}
}`{=tex} \]

Essa pergunta é suficientemente precisa para orientar toda a próxima
fase do projeto.
