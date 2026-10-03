criar algo mais específico e provavelmente mais útil: **um código visual relacional que não precise recuperar a geometria original para recuperar a informação**.

## **Ideia: RIC, Código de Incidência Relacional**

O problema real não seria:

> “Como esconder bits nos pixels?”

Seria:

> **Como armazenar informação nas relações entre objetos, de forma que a informação sobreviva quando posições, tamanhos e formas mudarem?**

Isso ataca exatamente uma dificuldade real. Trabalhos atuais de watermarking ainda precisam resolver explicitamente sincronização após crop, rotação e outras transformações geométricas. O Geometric Image Synchronization with Deep Watermarking, por exemplo, descreve justamente a estimação e inversão dessas transformações como problema de sincronização. [\[arxiv.org\]](https://arxiv.org/pdf/2509.15208), [\[arxiv.org\]](https://arxiv.org/html/2509.15208)

Minha sugestão é tentar **não inverter a transformação**.

---

# **1\. A mudança conceitual**

No KHGC tínhamos:

mensagem→complexo→H1.\\text{mensagem} \\rightarrow \\text{complexo} \\rightarrow H\_1.mensagem→complexo→H1​.

Eu proporia agora:

mensagem→relac¸o˜es→nervo→classe homoloˊgica\\boxed{ \\text{mensagem} \\rightarrow \\text{relações} \\rightarrow \\text{nervo} \\rightarrow \\text{classe homológica} }mensagem→relac¸​o˜es→nervo→classe homoloˊgica​

Pixels deixam de ser os símbolos.

Os símbolos passam a ser **relações detectáveis entre regiões**.

---

# **2\. Unidade fundamental**

Considere regiões:

U1,U2,…,Un.U\_1,U\_2,\\ldots,U\_n.U1​,U2​,…,Un​.

### **Definição dos integrantes**

* UiU\_iUi​ \= i-ésima região visual;  
* nnn \= quantidade de regiões.

Defina uma relação binária:

R(Ui,Uj)∈{0,1}.R(U\_i,U\_j)\\in\\{0,1\\}.R(Ui​,Uj​)∈{0,1}.

onde:

* RRR \= relação estrutural escolhida;  
* R(Ui,Uj)=1R(U\_i,U\_j)=1R(Ui​,Uj​)=1 \= as regiões satisfazem a relação;  
* R(Ui,Uj)=0R(U\_i,U\_j)=0R(Ui​,Uj​)=0 \= não satisfazem.

O detalhe inovador seria escolher RRR de maneira que sobreviva às transformações que nos interessam.

---

# **3\. Exemplo**

Imagine cinco marcas discretas espalhadas entre diferentes letras.

Não codificamos:

> marca 3 \= bit 1\.

Codificamos:

U1∼U2,U2∼U3,U3∼U4,U4∼U1.U\_1\\sim U\_2,\\quad U\_2\\sim U\_3,\\quad U\_3\\sim U\_4,\\quad U\_4\\sim U\_1.U1​∼U2​,U2​∼U3​,U3​∼U4​,U4​∼U1​.

Isso gera estruturalmente:

C4.C\_4.C4​.

### **Definição dos integrantes**

* ∼\\sim∼ \= relação detectável entre duas regiões;  
* C4C\_4C4​ \= ciclo combinatório com quatro vértices.

Se não houver diagonais preenchendo o ciclo, obtemos:

β1=1.\\beta\_1=1.β1​=1.

O símbolo é o **ciclo relacional**, não a posição das quatro marcas.

---

# **4\. O passo mais interessante**

Não deveríamos codificar os bits diretamente nos números de Betti:

0→β1=0,1→β1=1.0\\rightarrow\\beta\_1=0, \\qquad 1\\rightarrow\\beta\_1=1.0→β1​=0,1→β1​=1.

Isso desperdiçaria quase toda a estrutura.

Em vez disso, criamos um alfabeto:

A={\[K0\],\[K1\],…,\[Kq−1\]}.\\mathcal A= \\{\[K\_0\],\[K\_1\],\\ldots,\[K\_{q-1}\]\\}.A={\[K0​\],\[K1​\],…,\[Kq−1​\]}.

### **Definição dos integrantes**

* A\\mathcal AA \= alfabeto topológico;  
* KiK\_iKi​ \= complexo associado ao símbolo iii;  
* \[Ki\]\[K\_i\]\[Ki​\] \= classe estrutural usada como símbolo;  
* qqq \= quantidade de símbolos disponíveis.

Então:

Encode⁡:{0,…,q−1}→A.\\operatorname{Encode}: \\{0,\\ldots,q-1\\} \\rightarrow\\mathcal A.Encode:{0,…,q−1}→A.

Por exemplo, se conseguirmos construir 16 classes robustamente distinguíveis:

q=16,q=16,q=16,

cada símbolo transportaria

log⁡216=4\\log\_2 16=4log2​16=4

bits.

Isso é apenas capacidade nominal. Ainda precisaríamos descontar redundância, sincronização e ECC.

---

# **5\. A ideia que considero mais promissora**

Eu introduziria algo que poderíamos chamar provisoriamente de:

## **Distância de Incidência**

Considere dois símbolos topológicos KaK\_aKa​ e KbK\_bKb​.

Defina:

dI(Ka,Kb)=min⁡{∣Ea△Eb∣}.d\_I(K\_a,K\_b) \= \\min \\left\\{ |E\_a\\triangle E\_b| \\right\\}.dI​(Ka​,Kb​)=min{∣Ea​△Eb​∣}.

### **Definição dos integrantes**

* dId\_IdI​ \= distância de incidência;  
* EaE\_aEa​ \= conjunto de relações/arestas que define KaK\_aKa​;  
* EbE\_bEb​ \= conjunto equivalente para KbK\_bKb​;  
* △\\triangle△ \= diferença simétrica;  
* ∣Ea△Eb∣|E\_a\\triangle E\_b|∣Ea​△Eb​∣ \= número de relações que precisam mudar para transformar um padrão no outro.

Isso permite construir um **código corretor topológico**.

Escolhemos símbolos satisfazendo:

dI(Ka,Kb)≥dmin⁡.d\_I(K\_a,K\_b)\\ge d\_{\\min}.dI​(Ka​,Kb​)≥dmin​.

### **Definição dos integrantes**

* dmin⁡d\_{\\min}dmin​ \= distância mínima entre quaisquer dois símbolos válidos.

Agora surge algo funcional.

Se algumas relações forem detectadas incorretamente, ainda podemos escolher:

K^=argmin⁡Ki∈A  dI(Kobs,Ki).\\widehat K \= \\underset{K\_i\\in\\mathcal A}{\\operatorname{argmin}} \\; d\_I(K\_{\\mathrm{obs}},K\_i).K=Ki​∈Aargmin​dI​(Kobs​,Ki​).

### **Definição dos integrantes**

* KobsK\_{\\mathrm{obs}}Kobs​ \= complexo observado;  
* K^\\widehat KK \= símbolo decodificado;  
* argmin⁡\\operatorname{argmin}argmin \= símbolo válido mais próximo.

Ou seja, não usamos topologia apenas para “esconder”.

Usamos relações para **corrigir deformação estrutural**.

---

# **6\. Uma propriedade demonstrável**

Se os símbolos satisfazem:

dI(Ka,Kb)≥dmin⁡d\_I(K\_a,K\_b)\\ge d\_{\\min}dI​(Ka​,Kb​)≥dmin​

para a≠ba\\neq ba=b, então erros em até

t=⌊dmin⁡−12⌋t= \\left\\lfloor \\frac{d\_{\\min}-1}{2} \\right\\rfloort=⌊2dmin​−1​⌋

relações podem ser corrigidos por decodificação de distância mínima.

### **Definição dos integrantes**

* ttt \= número garantido de erros relacionais corrigíveis;  
* dmin⁡d\_{\\min}dmin​ \= distância mínima do código;  
* ⌊x⌋\\lfloor x\\rfloor⌊x⌋ \= maior inteiro não superior a xxx.

### **Prova**

Suponha que KaK\_aKa​ seja transmitido e recebamos KobsK\_{\\mathrm{obs}}Kobs​ com no máximo ttt erros:

dI(Ka,Kobs)≤t.d\_I(K\_a,K\_{\\mathrm{obs}})\\le t.dI​(Ka​,Kobs​)≤t.

Se algum outro código KbK\_bKb​ também estivesse a distância ≤t\\le t≤t, pela desigualdade triangular teríamos:

dI(Ka,Kb)≤dI(Ka,Kobs)+dI(Kobs,Kb)≤2t.d\_I(K\_a,K\_b) \\le d\_I(K\_a,K\_{\\mathrm{obs}}) \+ d\_I(K\_{\\mathrm{obs}},K\_b) \\le2t.dI​(Ka​,Kb​)≤dI​(Ka​,Kobs​)+dI​(Kobs​,Kb​)≤2t.

Mas:

2t\<dmin⁡.2t\<d\_{\\min}.2t\<dmin​.

Contradição.

Portanto KaK\_aKa​ é o único símbolo válido mais próximo.

□\\boxed{\\square}□​

Essa parte é teoria clássica de códigos transportada para nosso espaço relacional. A contribuição não estaria no argumento da distância em si, mas em encontrar uma família física de relações/topologias apropriada.

---

# **7\. Onde entra a topologia de verdade**

Apenas distância de arestas ainda nos deixaria perto de códigos em grafos.

Precisamos acrescentar uma segunda camada:

Φ(K)=(β0,β1,D0,D1,…).\\Phi(K)= \\left( \\beta\_0, \\beta\_1, D\_0, D\_1,\\ldots \\right).Φ(K)=(β0​,β1​,D0​,D1​,…).

### **Definição dos integrantes**

* Φ(K)\\Phi(K)Φ(K) \= assinatura topológica;  
* βk\\beta\_kβk​ \= k-ésimo número de Betti;  
* DkD\_kDk​ \= diagrama de persistência em dimensão kkk.

Podemos exigir simultaneamente:

dI(Ka,Kb)≥dmin⁡d\_I(K\_a,K\_b)\\ge d\_{\\min}dI​(Ka​,Kb​)≥dmin​

e

dB(D(Ka),D(Kb))≥δ.d\_B(D(K\_a),D(K\_b))\\ge\\delta.dB​(D(Ka​),D(Kb​))≥δ.

### **Definição dos integrantes**

* dBd\_BdB​ \= distância bottleneck;  
* D(K)D(K)D(K) \= diagrama de persistência;  
* δ\\deltaδ \= separação topológica mínima entre símbolos.

Isso produz um **alfabeto com distância combinatória e topológica**.

Essa direção se apoia em matemática real de persistência. Resultados sobre nervos persistentes relacionam a homologia persistente do espaço e a de seus nervos em condições apropriadas, inclusive com resultados quantitativos para generalizações de boas coberturas. [\[donsheehy.net\]](https://donsheehy.net/research/cavanna17persistent_fwcg.pdf), [\[arxiv.org\]](https://arxiv.org/pdf/1807.07920)

---

# **8\. Por que acho isso melhor que nossa direção anterior**

No KHGC havia uma dúvida perigosa:

“isso na˜o eˊ simplesmente syndrome coding escrito como homologia?”\\text{“isso não é simplesmente syndrome coding escrito como homologia?”}“isso na˜o eˊ simplesmente syndrome coding escrito como homologia?”

Aqui a pergunta muda.

Não estamos tentando competir com STC na minimização de alterações.

Estamos tentando construir:

um canal de comunicac¸a˜o cujo alfabeto seja formado porclasses relacionais/topoloˊgicas robustas\\boxed{ \\text{um canal de comunicação cujo alfabeto seja formado por} \\atop \\text{classes relacionais/topológicas robustas} }classes relacionais/topoloˊgicas robustasum canal de comunicac¸​a˜o cujo alfabeto seja formado por​​

Isso me parece uma pergunta científica bem mais interessante.

---

# **9\. Transformação desejada**

Queremos encontrar uma família T\\mathcal TT tal que:

Φ(T(X))=Φ(X)\\Phi(T(X))=\\Phi(X)Φ(T(X))=Φ(X)

ou aproximadamente:

dΦ(Φ(T(X)),Φ(X))≤ε.d\_\\Phi\\bigl(\\Phi(T(X)),\\Phi(X)\\bigr)\\le\\varepsilon.dΦ​(Φ(T(X)),Φ(X))≤ε.

### **Definição dos integrantes**

* T\\mathcal TT \= família de transformações admissíveis;  
* XXX \= objeto original;  
* T(X)T(X)T(X) \= objeto transformado;  
* Φ\\PhiΦ \= descritor relacional/topológico;  
* dΦd\_\\PhidΦ​ \= distância no espaço das assinaturas;  
* ε\\varepsilonε \= tolerância admitida.

A literatura de watermarking mostra que transformações geométricas são justamente uma dificuldade de sincronização. SyncSeal, por exemplo, estima a transformação geométrica sofrida pela imagem para poder desfazê-la antes da extração. [\[arxiv.org\]](https://arxiv.org/pdf/2509.15208), [\[arxiv.org\]](https://arxiv.org/html/2509.15208)

Nossa pergunta experimental seria diferente:

Eˊ possıˊvel decodificar sem estimar T?\\boxed{ \\text{É possível decodificar sem estimar }T? }Eˊ possıˊvel decodificar sem estimar T?​

Se a resposta experimental for sim para uma classe útil de transformações, teremos encontrado uma propriedade funcional bastante interessante.

---

# **10\. E há uma evolução matemática ainda mais criativa**

Em vez de simplesmente pedir **invariância**, podemos pedir **equivariância**.

Se GGG for um grupo de transformações, queremos:

Φ(gX)=ρ(g)Φ(X).\\Phi(gX) \= \\rho(g)\\Phi(X).Φ(gX)=ρ(g)Φ(X).

### **Definição dos integrantes**

* GGG \= grupo de transformações;  
* g∈Gg\\in Gg∈G \= uma transformação;  
* Φ\\PhiΦ \= representação topológica;  
* ρ(g)\\rho(g)ρ(g) \= ação correspondente no espaço das representações.

Existe uma teoria matemática de cohomologia persistente equivariante que estuda simultaneamente a topologia de espaços filtrados e ações de grupos. [\[arxiv.org\]](https://arxiv.org/pdf/2408.17331), [\[arxiv.org\]](https://arxiv.org/html/2408.17331v1)

Isso sugere uma evolução intelectualmente forte:

Coˊdigo Topoloˊgico Equivariante\\boxed{ \\text{Código Topológico Equivariante} }Coˊdigo Topoloˊgico Equivariante​

O símbolo não precisaria permanecer literalmente igual após uma transformação. Poderia mudar de uma maneira **matematicamente previsível**.

---

# **11\. Exemplo conceitual**

Suponha:

G=C4G=C\_4G=C4​

representando rotações discretas.

### **Definição dos integrantes**

* C4C\_4C4​ \= grupo cíclico com quatro elementos.

Podemos procurar símbolos KiK\_iKi​ tais que:

gKi=Kσg(i).gK\_i=K\_{\\sigma\_g(i)}.gKi​=Kσg​(i)​.

### **Definição dos integrantes**

* ggg \= transformação pertencente a C4C\_4C4​;  
* σg\\sigma\_gσg​ \= permutação conhecida dos símbolos induzida por ggg.

Então uma rotação poderia transformar:

K3→K7,K\_3\\rightarrow K\_7,K3​→K7​,

mas a regra seria conhecida.

Isso possibilitaria simultaneamente inferir:

1. **qual símbolo foi transmitido**;  
2. **qual ação ocorreu sobre ele**.

Essa direção é substancialmente mais interessante do que simplesmente tentar resistir cegamente à transformação.

---

# **12\. Meu veredicto**

Se fosse preciso escolher **uma única nova direção para o projeto**, eu escolheria:

Coˊdigo Relacional Topoloˊgico Equivariante\\boxed{ \\textbf{Código Relacional Topológico Equivariante} }Coˊdigo Relacional Topoloˊgico Equivariante​

com quatro princípios:

bits na˜o esta˜o nos pixels↓bits na˜o esta˜o sequer nas regio˜es↓sıˊmbolos esta˜o nas relac¸o˜es globais↓transformac¸o˜es agem previsivelmente sobre essas relac¸o˜es\\boxed{ \\begin{array}{c} \\text{bits não estão nos pixels}\\\\ \\downarrow\\\\ \\text{bits não estão sequer nas regiões}\\\\ \\downarrow\\\\ \\text{símbolos estão nas relações globais}\\\\ \\downarrow\\\\ \\text{transformações agem previsivelmente sobre essas relações} \\end{array} }bits na˜o esta˜o nos pixels↓bits na˜o esta˜o sequer nas regio˜es↓sıˊmbolos esta˜o nas relac¸​o˜es globais↓transformac¸​o˜es agem previsivelmente sobre essas relac¸​o˜es​​

Isso aproveita aquilo que seu projeto realmente tem de diferente, em vez de tentar superar STC e matrix embedding exatamente no território onde eles são fortes.

E há uma vantagem metodológica importante: podemos construir primeiro um protótipo **puramente matemático**, enumerando pequenos complexos, procurando automaticamente alfabetos A\\mathcal AA com grande dmin⁡d\_{\\min}dmin​, grande separação topológica e órbitas favoráveis sob um grupo GGG. Só depois precisamos envolver pixels ou glifos.

A primeira pergunta computacional ficaria muito concreta:

Qual eˊ o maior alfabeto de complexos pequenos que maximiza(dmin⁡,δ)e possui uma ac¸a˜o controlada de G?\\boxed{ \\text{Qual é o maior alfabeto de complexos pequenos que maximiza} \\quad (d\_{\\min},\\delta) \\quad \\text{e possui uma ação controlada de }G? }Qual eˊ o maior alfabeto de complexos pequenos que maximiza(dmin​,δ)e possui uma ac¸​a˜o controlada de G?​

Essa é uma pergunta que podemos realmente **calcular, testar e tentar transformar em um resultado matemático**, mesmo que no final ela mostre que a hipótese original estava errada.

