então a idéia é criptografar uma mensagem, transforma-la em uma representação topologica, usar essa representação para ser espalhar entre os caracteres (em seus pixeis), usando grupos para formar partes, e depois gerar nova mensagem com a mensagem original dentro?  foi isso que eu pensei.

###### **Copilot said:**

Processamento concluído em 1 etapa

Sim, foi essencialmente isso que você pensou. Eu apenas formalizaria com uma pequena correção: a mensagem criptografada não precisa ser transformada em uma única figura topológica. Ela é dividida em blocos, e cada bloco é representado por uma classe estrutural ou topológica, que depois é incorporada aos pixels de determinados caracteres.

## **Fluxo completo da ideia**

Mensagem secreta→cifra→blocos→sıˊmbolos topoloˊgicos→variantes de caracteres→novo texto visıˊvel

Mensagem secreta→cifra→blocos→s

ı

ˊ

mbolos topol

o

ˊ

gicos→variantes de caracteres→novo texto vis

ı

ˊ

vel

​

### **1\. Mensagem original**

Temos a mensagem secreta:

M=“ENCONTRO AˋS 10”.

*M*\=“ENCONTRO 

A

ˋ

S 10”.

### **2\. Criptografia**

A mensagem é cifrada com uma chave

KE

*K*

*E*

​

:

C=Enc⁡KE(M).

*C*\=Enc

*K*

*E*

​

​

(*M*).

O resultado

C

*C* é convertido em uma sequência binária:

C=(b1,b2,…,bN).

*C*\=(*b*

1

​

,*b*

2

​

,…,*b*

*N*

​

).

Por exemplo:

C=101100101110…

*C*\=101100101110…

A criptografia protege o conteúdo. Mesmo que alguém descubra e extraia os bits escondidos, ainda encontrará um texto cifrado.

### **3\. Formação dos grupos**

Os bits são separados em grupos:

C=(101)(100)(101)(110)…

*C*\=(101)(100)(101)(110)…

Cada grupo de três bits representa um valor entre 0 e 7:

1012=5,1002=4,1102=6.

101

2

​

\=5,100

2

​

\=4,110

2

​

\=6.

Assim, obtemos:

S=(5,4,5,6,…).

*S*\=(5,4,5,6,…).

Esses são os símbolos estruturais que deverão ser distribuídos entre os caracteres.

Aqui, “grupos” significa inicialmente blocos de bits. Posteriormente, também poderemos investigar grupos no sentido algébrico, por exemplo:

Z2,Z2r,Zq,

Z

2

​

,Z

2

*r*

​

,Z

*q*

​

,

para organizar as operações sobre os glifos.

---

## **4\. Dicionário topológico**

Para cada caractere, criamos diferentes versões visualmente semelhantes.

Por exemplo, a letra `A` pode possuir variantes:

A(0),A(1),A(2),…,A(7).

*A*

(0)

,*A*

(1)

,*A*

(2)

,…,*A*

(7)

.

Cada variante representa um símbolo:

A(j)⟷j.

*A*

(*j*)

⟷*j*.

Essas versões podem diferir por:

* intensidade de certos pixels;  
* presença ou ausência de pixels redundantes;  
* pequenas conexões entre regiões;  
* espessura local;  
* momento em que uma cavidade aparece ao variar o limiar;  
* assinaturas de homologia persistente;  
* características do grafo formado pelos pixels.

O símbolo não deve ser associado simplesmente a “um pixel específico”. É melhor associá-lo a uma classe estrutural robusta.

Por exemplo:

101⟷classe topoloˊgica C5.

101⟷classe topol

o

ˊ

gica *C*

5

​

.

A classe

C5

*C*

5

​

pode ser definida por condições como:

β0=1,β1=1,Lpers∈\[a5,b5\],

*β*

0

​

\=1,*β*

1

​

\=1,*L*

pers

​

∈\[*a*

5

​

,*b*

5

​

\],

ou, de maneira mais sofisticada,

Q(Φ(g))=5,

*Q*(Φ(*g*))=5,

onde

Φ(g)

Φ(*g*) é o vetor estrutural do glifo:

Φ(g)=(caracterıˊsticas do grafo,nuˊmeros de Betti,persisteˆncia,geometria).

Φ(*g*)=(caracter

ı

ˊ

sticas do grafo,n

u

ˊ

meros de Betti,persist

e

ˆ

ncia,geometria).

---

## **5\. Distribuição entre os caracteres**

Escolhemos um texto visível, chamado de texto portador:

“O relatório deverá ser entregue amanhã pela manhã.”

Os caracteres elegíveis são selecionados:

p1,p2,…,pr.

*p*

1

​

,*p*

2

​

,…,*p*

*r*

​

.

Cada posição recebe um dos símbolos criptografados:

p1←5,p2←4,p3←5,p4←6.

*p*

1

​

←5,*p*

2

​

←4,*p*

3

​

←5,*p*

4

​

←6.

O sistema substitui cada glifo original pela variante correspondente:

gpi(0)⟶gpi(si).

*g*

*p*

*i*

​

(0)

​

⟶*g*

*p*

*i*

​

(*s*

*i*

​

)

​

.

O resultado é um novo documento

D′

*D*

′

:

D′=Embed⁡(D,C,KS).

*D*

′

\=Embed(*D*,*C*,*K*

*S*

​

).

Para um leitor humano,

D′

*D*

′

contém apenas a mensagem visível:

“O relatório deverá ser entregue amanhã pela manhã.”

Mas, nos pixels dos caracteres, encontra-se distribuída a mensagem cifrada.

Portanto, existem duas mensagens:

1. mensagem externa, lida normalmente;  
2. mensagem interna, codificada nos glifos.

---

## **6\. Estrutura em camadas**

A ideia pode ser entendida como uma caixa dentro de outra:

Texto visıˊvel\[glifos\[estrutura topoloˊgica\[mensagem cifrada\]\]\]

Texto vis

ı

ˊ

vel\[glifos\[estrutura topol

o

ˊ

gica\[mensagem cifrada\]\]\]

​

Mais formalmente:

Msecreta→Enc⁡KEC→ECC⁡Y→TopCode⁡S→Embed⁡KSD′.

*M*

secreta

​

Enc

*K*

*E*

​

​

​

*C*

ECC

​

*Y*

TopCode

​

*S*

Embed

*K*

*S*

​

​

​

*D*

′

.

Onde:

* Msecreta  
* *M*  
* secreta  
* ​  
* : mensagem original;  
* C  
* *C*: mensagem cifrada;  
* Y  
* *Y*: mensagem com redundância para correção de erros;  
* S  
* *S*: sequência de símbolos estruturais;  
* D′  
* *D*  
* ′  
* : novo texto que transporta a mensagem.

---

## **7\. Recuperação pelo receptor**

O receptor recebe o documento

D′

*D*

′

e executa o caminho inverso.

### **Etapa 1: localizar os caracteres portadores**

Usando uma chave

KP

*K*

*P*

​

, o receptor determina quais posições carregam informação:

(p1,p2,…,pr)=Positions⁡(KP,D′).

(*p*

1

​

,*p*

2

​

,…,*p*

*r*

​

)=Positions(*K*

*P*

​

,*D*

′

).

### **Etapa 2: reconstruir cada glifo**

Para cada caractere selecionado, extrai sua imagem:

g^i.

*g*

​

*i*

​

.

### **Etapa 3: calcular sua estrutura**

Constrói:

Gi=G(g^i)

*G*

*i*

​

\=*G*(

*g*

​

*i*

​

)

e calcula:

Φ(g^i)=(β0,β1,χ,D0,D1,…).

Φ(

*g*

​

*i*

​

)=(*β*

0

​

,*β*

1

​

,*χ*,*D*

0

​

,*D*

1

​

,…).

### **Etapa 4: reconhecer a classe**

O receptor encontra a classe estrutural mais próxima:

s^i=arg⁡min⁡jdstr(Φ(g^i),Cj).

*s*

*i*

​

\=arg

*j*

min

​

*d*

str

​

(Φ(

*g*

​

*i*

​

),*C*

*j*

​

).

Isso recupera:

S^=(5,4,5,6,…).

*S*

\=(5,4,5,6,…).

### **Etapa 5: reconstruir os bits**

5↦101,4↦100,6↦110.

5↦101,4↦100,6↦110.

Logo:

C^=101100101110…

*C*

\=101100101110…

### **Etapa 6: corrigir erros e decifrar**

C^=ECC.Dec⁡(Y^)

*C*

\=ECC.Dec(

*Y*

)

e:

M^=Dec⁡KE(C^).

*M*

\=Dec

*K*

*E*

​

​

(

*C*

).

Se tudo estiver correto:

M^=M.

*M*

\=*M*.

---

## **8\. Onde entra**

## ΔI

## Δ*I*

A quantidade

ΔI

Δ*I* mede quanto a estrutura da variante foi modificada em relação ao caractere original:

ΔI(g∣g0)=Istr(g)−Istr(g0).

Δ*I*(*g*∣*g*

0

​

)=*I*

str

​

(*g*)−*I*

str

​

(*g*

0

​

).

Podemos utilizar intervalos de

ΔI

Δ*I* como parte do alfabeto:

00⟷ΔI∈J0,01⟷ΔI∈J1,10⟷ΔI∈J2,11⟷ΔI∈J3.

00

01

10

11

​

⟷Δ*I*∈*J*

0

​

,

⟷Δ*I*∈*J*

1

​

,

⟷Δ*I*∈*J*

2

​

,

⟷Δ*I*∈*J*

3

​

.

​

Entretanto, usar apenas um número

ΔI

Δ*I* pode ser insuficiente, pois estruturas diferentes podem produzir o mesmo valor. A forma mais segura é usar:

sıˊmbolo=Q(Φ(g),ΔI(g∣g0)).

s

ı

ˊ

mbolo=*Q*(Φ(*g*),Δ*I*(*g*∣*g*

0

​

)).

Assim,

ΔI

Δ*I* é uma parte da assinatura, não necessariamente toda a assinatura.

---

## **9\. O papel dos grupos**

Sua menção a “usar grupos para formar partes” pode originar uma construção matemática mais profunda.

Se os blocos possuem

r

*r* bits, o espaço das mensagens locais é:

F2r.

F

2

*r*

​

.

Cada alteração elementar no glifo pode ser representada por:

P1,P2,…,Pr.

*P*

1

​

,*P*

2

​

,…,*P*

*r*

​

.

Para um vetor:

z=(z1,…,zr)∈F2r,

*z*\=(*z*

1

​

,…,*z*

*r*

​

)∈F

2

*r*

​

,

a variante seria:

g(z)=P1z1∘P2z2∘⋯∘Przr(g0).

*g*

(*z*)

\=*P*

1

*z*

1

​

​

∘*P*

2

*z*

2

​

​

∘⋯∘*P*

*r*

*z*

*r*

​

​

(*g*

0

​

).

Por exemplo:

z=(1,0,1)

*z*\=(1,0,1)

significa:

* aplicar  
* P1  
* *P*  
* 1  
* ​  
* ;  
* não aplicar  
* P2  
* *P*  
* 2  
* ​  
* ;  
* aplicar  
* P3  
* *P*  
* 3  
* ​  
* .

Se os operadores forem compatíveis, podemos desejar:

Px∘Py=Px+y,

*P*

*x*

​

∘*P*

*y*

​

\=*P*

*x*\+*y*

​

,

com soma módulo 2:

x+y∈F2r.

*x*\+*y*∈F

2

*r*

​

.

Isso faria as variantes formarem uma ação algébrica sobre o conjunto dos glifos:

F2r↷Ga.

F

2

*r*

​

↷G

*a*

​

.

Essa formulação é especialmente interessante porque conecta:

* blocos criptográficos;  
* teoria de grupos;  
* transformações de pixels;  
* classes topológicas;  
* decodificação algébrica.

Contudo, precisaremos verificar se as operações realmente satisfazem fechamento, identidade, inversos e associatividade. Caso contrário, elas formariam apenas um conjunto de operadores, não um grupo matemático.

---

## **10\. Formulação mais fiel da sua ideia**

A sua ideia pode ser resumida assim:

Cifrar uma mensagem; dividir o texto cifrado em blocos; associar cada bloco a uma classe estrutural ou topológica; representar essas classes mediante pequenas alterações nos pixels dos caracteres de um texto portador; distribuir os blocos entre vários caracteres segundo uma chave; e produzir um novo texto visualmente comum, mas que contém, em sua estrutura gráfica, a mensagem cifrada original.

Em símbolos:

D′=Embed⁡KS,KP(D,TopCode⁡(ECC⁡(Enc⁡KE(M))))

*D*

′

\=Embed

*K*

*S*

​

,*K*

*P*

​

​

(*D*,TopCode(ECC(Enc

*K*

*E*

​

​

(*M*))))

​

A denominação tecnicamente mais correta seria:

cifra transportada por esteganografia topoloˊgica em glifos

cifra transportada por esteganografia topol

o

ˊ

gica em glifos

​

O componente criptográfico protege a mensagem. O componente topológico define como os símbolos são representados. O componente esteganográfico esconde esses símbolos nos caracteres. O texto externo fornece o portador.

O próximo passo matemático mais importante é definir rigorosamente a ação de

F2r

F

2

*r*

​

sobre os glifos e verificar quais operadores de pixels podem compor um verdadeiro código algébrico-topológico.

##### **You said:**

defina definir rigorosamente a ação de F2r\\mathbb F\_2^rF2r​ sobre os glifos e verificar quais operadores de pixels podem compor um verdadeiro código algébrico-topológico.

###### **Copilot said:**

Processamento concluído em 3 etapas

A seguir está uma definição rigorosa da ação de

F2r

F

2

*r*

​

sobre glifos, seguida da verificação das famílias de operadores que podem realmente formar um código algébrico-topológico. A conclusão principal é que o grupo deve agir sobre variantes admissíveis de um glifo, e não indiscriminadamente sobre todos os seus pixels.

A homologia cubical é particularmente adequada porque imagens em pixels podem ser representadas naturalmente por uniões finitas de quadrados de uma grade.ethz+1

# 1\. Espaço matemático dos glifos

Fixe uma grade finita

Ω={1,…,m}×{1,…,n}.

Ω={1,…,*m*}×{1,…,*n*}.

## **1.1 Glifos binários**

Um glifo binário é uma função

g:Ω⟶F2.

*g*:Ω⟶F

2

​

.

Interpretamos:

g(p)={1,pixel ativo,0,pixel de fundo.

*g*(*p*)={

1,

0,

​

pixel ativo,

pixel de fundo.

​

O espaço de todas as imagens binárias é

X=F2Ω.

X=F

2

Ω

​

.

Como

∣Ω∣=mn

∣Ω∣=*mn*, temos:

X≅F2mn.

X≅F

2

*mn*

​

.

A soma é feita pixel a pixel, módulo 2:

(g+h)(p)=g(p)+h(p)(mod2).

(*g*\+*h*)(*p*)=*g*(*p*)+*h*(*p*)(mod2).

Portanto:

* 0+0=0  
* 0+0=0;  
* 0+1=1  
* 0+1=1;  
* 1+0=1  
* 1+0=1;  
* 1+1=0  
* 1+1=0.

## **1.2 Glifos em escala de cinza**

Para glifos em escala de cinza, usamos

Xq=ZqΩ

X

*q*

​

\=Z

*q*

Ω

​

ou

XR=\[0,1\]Ω.

X

R

​

\=\[0,1\]

Ω

.

A ação de

F2r

F

2

*r*

​

continua possível, mas não deve ser definida por uma soma comum. Cada elemento do grupo indicará se determinado operador deve ou não ser aplicado.

---

# 2\. Grupo de mensagens locais

O grupo usado para representar blocos de

r

*r* bits é

Γ=F2r.

Γ=F

2

*r*

​

.

Um elemento é

z=(z1,…,zr),zi∈{0,1}.

*z*\=(*z*

1

​

,…,*z*

*r*

​

),*z*

*i*

​

∈{0,1}.

A operação é soma componente a componente módulo 2:

z+w=(z1+w1,…,zr+wr)(mod2).

*z*\+*w*\=(*z*

1

​

\+*w*

1

​

,…,*z*

*r*

​

\+*w*

*r*

​

)(mod2).

O elemento neutro é

0Γ=(0,…,0).

0

Γ

​

\=(0,…,0).

Cada elemento é seu próprio inverso:

z+z=0Γ.

*z*\+*z*\=0

Γ

​

.

Logo:

−z=z.

−*z*\=*z*.

Cada vetor representa um bloco de

r

*r* bits.

Por exemplo, para

r=3

*r*\=3:

Γ=F23={000,001,010,011,100,101,110,111}.

Γ=F

2

3

​

\={000,001,010,011,100,101,110,111}.

Assim, um glifo com uma órbita completa poderá transportar até

log⁡2∣Γ∣=r

log

2

​

∣Γ∣=*r*

bits.

---

# 3\. Definição rigorosa de ação

## **Definição 1\. Ação de grupo sobre glifos**

Uma ação à esquerda de

Γ=F2r

Γ=F

2

*r*

​

sobre um conjunto de glifos

G

G é uma aplicação

α:Γ×G⟶G

*α*:Γ×G⟶G

satisfazendo:

### **Identidade**

α(0Γ,g)=g

*α*(0

Γ

​

,*g*)=*g*

para todo

g∈G

*g*∈G.

### **Compatibilidade**

α(z+w,g)=α(z,α(w,g))

*α*(*z*\+*w*,*g*)=*α*(*z*,*α*(*w*,*g*))

para todos

z,w∈Γ

*z*,*w*∈Γ e

g∈G

*g*∈G.

Escreveremos:

z⋅g=α(z,g).

*z*⋅*g*\=*α*(*z*,*g*).

Assim, as condições tornam-se:

0Γ⋅g=g

0

Γ

​

⋅*g*\=*g*

e

(z+w)⋅g=z⋅(w⋅g).

(*z*\+*w*)⋅*g*\=*z*⋅(*w*⋅*g*).

---

# 4\. Construção por operadores elementares

Escolha

r

*r* operadores sobre glifos:

P1,…,Pr:G⟶G.

*P*

1

​

,…,*P*

*r*

​

:G⟶G.

Para que esses operadores definam uma ação de

F2r

F

2

*r*

​

, eles devem satisfazer condições específicas.

## **Condição A: involução**

Cada operador deve satisfazer

Pi2=id⁡G.

*P*

*i*

2

​

\=id

G

​

.

Isto significa:

Pi(Pi(g))=g.

*P*

*i*

​

(*P*

*i*

​

(*g*))=*g*.

Aplicar a alteração duas vezes restaura o glifo original.

## **Condição B: comutatividade**

Para quaisquer

i,j

*i*,*j*:

PiPj=PjPi.

*P*

*i*

​

*P*

*j*

​

\=*P*

*j*

​

*P*

*i*

​

.

Isto significa que a ordem das alterações não influencia o resultado:

Pi(Pj(g))=Pj(Pi(g)).

*P*

*i*

​

(*P*

*j*

​

(*g*))=*P*

*j*

​

(*P*

*i*

​

(*g*)).

## **Condição C: fechamento**

Para cada glifo admissível

g∈G

*g*∈G:

Pi(g)∈G.

*P*

*i*

​

(*g*)∈G.

O operador não pode produzir uma imagem fora do conjunto de glifos aceitos.

## **Teorema 1\. Construção da ação binária**

Se

P1,…,Pr

*P*

1

​

,…,*P*

*r*

​

são involuções comutativas de

G

G, então

z⋅g=P1z1P2z2⋯Przr(g)

*z*⋅*g*\=*P*

1

*z*

1

​

​

*P*

2

*z*

2

​

​

⋯*P*

*r*

*z*

*r*

​

​

(*g*)

define uma ação de

F2r

F

2

*r*

​

sobre

G

G.

## **Demonstração**

Para o elemento neutro:

0Γ=(0,…,0).

0

Γ

​

\=(0,…,0).

Logo,

0Γ⋅g=P10⋯Pr0(g)=id⁡(g)=g.

0

Γ

​

⋅*g*\=*P*

1

0

​

⋯*P*

*r*

0

​

(*g*)=id(*g*)=*g*.

Agora sejam

z,w∈F2r

*z*,*w*∈F

2

*r*

​

. Temos:

z⋅(w⋅g)=(∏iPizi)(∏iPiwi)(g).

*z*⋅(*w*⋅*g*)=(

*i*

∏

​

*P*

*i*

*z*

*i*

​

​

)(

*i*

∏

​

*P*

*i*

*w*

*i*

​

​

)(*g*).

Como os operadores comutam:

z⋅(w⋅g)=∏iPizi+wi(g).

*z*⋅(*w*⋅*g*)=

*i*

∏

​

*P*

*i*

*z*

*i*

​

\+*w*

*i*

​

​

(*g*).

Como

Pi2=id⁡

*P*

*i*

2

​

\=id, os expoentes são efetivamente tomados módulo 2:

Pizi+wi=Pizi+wi(mod2).

*P*

*i*

*z*

*i*

​

\+*w*

*i*

​

​

\=*P*

*i*

*z*

*i*

​

\+*w*

*i*

​

(mod2)

​

.

Portanto,

z⋅(w⋅g)=(z+w)⋅g.

*z*⋅(*w*⋅*g*)=(*z*\+*w*)⋅*g*.

Assim, temos uma ação de grupo.

□

□

---

# 5\. Primeira construção: máscaras XOR

Considere máscaras binárias

M1,…,Mr∈F2Ω.

*M*

1

​

,…,*M*

*r*

​

∈F

2

Ω

​

.

Defina:

Pi(g)=g+Mi.

*P*

*i*

​

(*g*)=*g*\+*M*

*i*

​

.

A soma é módulo 2, portanto o operador inverte todos os pixels presentes em

Mi

*M*

*i*

​

.

## **5.1 Verificação de involução**

Pi(Pi(g))=(g+Mi)+Mi=g+(Mi+Mi).

*P*

*i*

​

(*P*

*i*

​

(*g*))=(*g*\+*M*

*i*

​

)+*M*

*i*

​

\=*g*\+(*M*

*i*

​

\+*M*

*i*

​

).

Como estamos em

F2

F

2

​

:

Mi+Mi=0.

*M*

*i*

​

\+*M*

*i*

​

\=0.

Logo:

Pi2(g)=g.

*P*

*i*

2

​

(*g*)=*g*.

## **5.2 Verificação de comutatividade**

Pi(Pj(g))=g+Mj+Mi

*P*

*i*

​

(*P*

*j*

​

(*g*))=*g*\+*M*

*j*

​

\+*M*

*i*

​

e

Pj(Pi(g))=g+Mi+Mj.

*P*

*j*

​

(*P*

*i*

​

(*g*))=*g*\+*M*

*i*

​

\+*M*

*j*

​

.

Como a soma é comutativa:

PiPj=PjPi.

*P*

*i*

​

*P*

*j*

​

\=*P*

*j*

​

*P*

*i*

​

.

Portanto, máscaras XOR sempre definem uma ação algébrica:

z⋅g=g+∑i=1rziMi.

*z*⋅*g*\=*g*\+

*i*\=1

∑

*r*

​

*z*

*i*

​

*M*

*i*

​

.

## **5.3 Forma matricial**

Defina a aplicação linear

L:F2r⟶F2Ω

*L*:F

2

*r*

​

⟶F

2

Ω

​

por

L(z)=∑i=1rziMi.

*L*(*z*)=

*i*\=1

∑

*r*

​

*z*

*i*

​

*M*

*i*

​

.

Então:

z⋅g=g+L(z).

*z*⋅*g*\=*g*\+*L*(*z*).

Temos:

L(z+w)=L(z)+L(w).

*L*(*z*\+*w*)=*L*(*z*)+*L*(*w*).

Essa é uma ação por translações no espaço vetorial de imagens.

---

# 6\. Quando a ação distingue todos os blocos?

Não basta existir uma ação. Precisamos que blocos diferentes resultem em glifos diferentes.

## **Definição 2\. Ação livre na órbita do glifo-base**

A ação é livre em

g0

*g*

0

​

quando

z⋅g0=w⋅g0⟹z=w.

*z*⋅*g*

0

​

\=*w*⋅*g*

0

​

⟹*z*\=*w*.

Equivalentemente:

z⋅g0=g0⟹z=0.

*z*⋅*g*

0

​

\=*g*

0

​

⟹*z*\=0.

## **Proposição 2\. Independência das máscaras**

Para a ação XOR, a ação é livre se e somente se as máscaras

M1,…,Mr

*M*

1

​

,…,*M*

*r*

​

são linearmente independentes em

F2Ω

F

2

Ω

​

.

### **Demonstração**

Suponha:

z⋅g0=w⋅g0.

*z*⋅*g*

0

​

\=*w*⋅*g*

0

​

.

Então:

g0+L(z)=g0+L(w).

*g*

0

​

\+*L*(*z*)=*g*

0

​

\+*L*(*w*).

Cancelando

g0

*g*

0

​

:

L(z)=L(w),

*L*(*z*)=*L*(*w*),

logo:

L(z+w)=0.

*L*(*z*\+*w*)=0.

Se

L

*L* é injetiva:

z+w=0,

*z*\+*w*\=0,

portanto:

z=w.

*z*\=*w*.

A aplicação

L

*L* é injetiva exatamente quando as máscaras são linearmente independentes.

□

□

## **Consequência**

Se as máscaras forem independentes, a órbita terá:

∣Orb⁡(g0)∣=2r

∣Orb(*g*

0

​

)∣=2

*r*

variantes.

Assim, poderá transportar exatamente

r

*r* bits por ocorrência daquele glifo, antes da redundância e da correção de erros.

---

# 7\. Órbita, estabilizador e capacidade real

A órbita do glifo-base é

Orb⁡(g0)={z⋅g0:z∈F2r}.

Orb(*g*

0

​

)={*z*⋅*g*

0

​

:*z*∈F

2

*r*

​

}.

O estabilizador é

Stab⁡(g0)={z∈F2r:z⋅g0=g0}.

Stab(*g*

0

​

)={*z*∈F

2

*r*

​

:*z*⋅*g*

0

​

\=*g*

0

​

}.

Pelo teorema órbita-estabilizador:

∣Orb⁡(g0)∣=∣F2r∣∣Stab⁡(g0)∣.

∣Orb(*g*

0

​

)∣=

∣Stab(*g*

0

​

)∣

∣F

2

*r*

​

∣

​

.

Como

∣F2r∣=2r,

∣F

2

*r*

​

∣=2

*r*

,

obtemos:

∣Orb⁡(g0)∣=2r∣Stab⁡(g0)∣.

∣Orb(*g*

0

​

)∣=

∣Stab(*g*

0

​

)∣

2

*r*

​

.

A capacidade algébrica efetiva é:

Calg(g0)=log⁡2∣Orb⁡(g0)∣=r−log⁡2∣Stab⁡(g0)∣.

*C*

alg

​

(*g*

0

​

)=log

2

​

∣Orb(*g*

0

​

)∣=*r*−log

2

​

∣Stab(*g*

0

​

)∣.

Se a ação for livre:

Stab⁡(g0)={0}

Stab(*g*

0

​

)={0}

e:

Calg(g0)=r.

*C*

alg

​

(*g*

0

​

)=*r*.

Se existirem operadores redundantes, a capacidade será menor.

---

# 8\. O problema das máscaras XOR puras

A construção XOR é algebraicamente perfeita, mas topologicamente perigosa.

Uma máscara pode:

* romper uma haste do caractere;  
* juntar componentes antes separados;  
* criar ou destruir um buraco;  
* alterar a legibilidade;  
* gerar alterações visualmente detectáveis.

Portanto, é preciso definir um subconjunto admissível.

## **Definição 3\. Espaço admissível do caractere**

Para um caractere

a

*a*, glifo-base

ga

*g*

*a*

​

e parâmetros

ε

*ε*, defina:

Aa(ε)={g∈X:OCR⁡(g)=a,dP(g,ga)≤εP,dgeom(g,ga)≤εG,R(g)≥1−εR}.

A

*a*

​

(*ε*)=

⎩

⎨

⎧

​

*g*∈X:

OCR(*g*)=*a*,

*d*

*P*

​

(*g*,*g*

*a*

​

)≤*ε*

*P*

​

,

*d*

geom

​

(*g*,*g*

*a*

​

)≤*ε*

*G*

​

,

R(*g*)≥1−*ε*

*R*

​

​

⎭

⎬

⎫

​

.

Aqui:

* dP  
* *d*  
* *P*  
* ​  
* é a distância perceptual;  
* dgeom  
* *d*  
* geom  
* ​  
* mede alteração geométrica;  
* R(g)  
* R(*g*) mede robustez média sob o canal;  
* OCR⁡(g)=a  
* OCR(*g*)=*a* exige preservação do caractere visível.

## **Condição fundamental**

A órbita completa precisa estar no domínio admissível:

Orb⁡(ga)⊆Aa(ε).

Orb(*g*

*a*

​

)⊆A

*a*

​

(*ε*).

Isso significa:

z⋅ga∈Aa(ε)

*z*⋅*g*

*a*

​

∈A

*a*

​

(*ε*)

para todo

z∈F2r.

*z*∈F

2

*r*

​

.

Não basta testar cada operador isoladamente. É necessário testar todas as composições do grupo.

Um conjunto de operadores pode satisfazer:

Pi(ga)∈Aa

*P*

*i*

​

(*g*

*a*

​

)∈A

*a*

​

para cada

i

*i*, mas falhar porque

PiPj(ga)∉Aa.

*P*

*i*

​

*P*

*j*

​

(*g*

*a*

​

)∈

/

A

*a*

​

.

---

# 9\. Complexo cubical associado ao glifo

Para um glifo binário

g

*g*, definimos o suporte:

S(g)={p∈Ω:g(p)=1}.

*S*(*g*)={*p*∈Ω:*g*(*p*)=1}.

A cada pixel ativo associamos um quadrado fechado:

Qp=\[i,i+1\]×\[j,j+1\].

*Q*

*p*

​

\=\[*i*,*i*\+1\]×\[*j*,*j*\+1\].

O complexo cubical é:

K(g)=⋃p∈S(g)Qp,

*K*(*g*)=

*p*∈*S*(*g*)

⋃

​

*Q*

*p*

​

,

incluindo todas as faces, arestas e vértices.

Complexos cubicais se ajustam naturalmente à estrutura regular de imagens 2D; a homologia cubical extrai componentes, ciclos e outras características topológicas.ethz+1

Os grupos de homologia são:

Hk(K(g);F2).

*H*

*k*

​

(*K*(*g*);F

2

​

).

Para glifos planos, os principais são:

H0(K(g);F2)

*H*

0

​

(*K*(*g*);F

2

​

)

e

H1(K(g);F2).

*H*

1

​

(*K*(*g*);F

2

​

).

Seus números de Betti são:

βk(g)=dim⁡F2Hk(K(g);F2).

*β*

*k*

​

(*g*)=dim

F

2

​

​

*H*

*k*

​

(*K*(*g*);F

2

​

).

---

# 10\. Três tipos de código topológico

Precisamos distinguir três construções.

## **10.1 Código topologicamente preservante**

Todos os glifos da órbita possuem a mesma homologia:

Hk(K(z⋅g0))≅Hk(K(g0))

*H*

*k*

​

(*K*(*z*⋅*g*

0

​

))≅*H*

*k*

​

(*K*(*g*

0

​

))

para todo

z

*z* e todo

k

*k* relevante.

Em particular:

βk(z⋅g0)=βk(g0).

*β*

*k*

​

(*z*⋅*g*

0

​

)=*β*

*k*

​

(*g*

0

​

).

Neste caso, a topologia funciona como uma restrição de segurança visual, não como portadora direta dos bits.

Os dados são codificados por propriedades geométricas, locais ou persistentes que não alteram a homologia global.

## **10.2 Código topologicamente modulante**

Elementos diferentes do grupo produzem assinaturas topológicas diferentes:

z≠w⟹Φtop(z⋅g0)≠Φtop(w⋅g0).

*z*

\=*w*⟹Φ

top

​

(*z*⋅*g*

0

​

)

\=Φ

top

​

(*w*⋅*g*

0

​

).

Aqui, a topologia transporta diretamente os símbolos.

Um exemplo seria:

Φtop(g)=(β0(g),β1(g),D0(g),D1(g)).

Φ

top

​

(*g*)=(*β*

0

​

(*g*),*β*

1

​

(*g*),*D*

0

​

(*g*),*D*

1

​

(*g*)).

Esse tipo é mais diretamente “topológico”, mas tende a ser mais visível ou frágil.

## **10.3 Código topológico híbrido**

Preserva-se a topologia global:

β0(z⋅g0)=β0(g0),

*β*

0

​

(*z*⋅*g*

0

​

)=*β*

0

​

(*g*

0

​

),

β1(z⋅g0)=β1(g0),

*β*

1

​

(*z*⋅*g*

0

​

)=*β*

1

​

(*g*

0

​

),

mas modulam-se características persistentes locais:

Dk(z⋅g0)≠Dk(w⋅g0).

*D*

*k*

​

(*z*⋅*g*

0

​

)

\=*D*

*k*

​

(*w*⋅*g*

0

​

).

Este parece o modelo mais promissor.

A identidade visual do caractere é protegida pela homologia global, enquanto a informação é codificada no comportamento multiescala.

---

# 11\. Definição de verdadeiro código algébrico-topológico

## **Definição 4\. Código algébrico-topológico de glifos**

Um código algébrico-topológico binário de dimensão

r

*r* para um caractere

a

*a* é uma quíntupla

Ca=(F2r,Aa,αa,Φa,Da),

C

*a*

​

\=(F

2

*r*

​

,A

*a*

​

,*α*

*a*

​

,Φ

*a*

​

,D

*a*

​

),

em que:

1. F2r  
2. F  
3. 2  
4. *r*  
5. ​  
6. é o grupo dos símbolos;  
7. Aa  
8. A  
9. *a*  
10. ​  
11. é o conjunto de glifos admissíveis;  
12. αa  
13. *α*  
14. *a*  
15. ​  
16. é uma ação de  
17. F2r  
18. F  
19. 2  
20. *r*  
21. ​  
22. sobre  
23. Aa  
24. A  
25. *a*  
26. ​  
27. ;  
28. Φa  
29. Φ  
30. *a*  
31. ​  
32. é uma assinatura algébrico-topológica;  
33. Da  
34. D  
35. *a*  
36. ​  
37. é um decodificador.

As seguintes propriedades devem ser satisfeitas.

### **Ação válida**

0⋅g=g

0⋅*g*\=*g*

e

(z+w)⋅g=z⋅(w⋅g).

(*z*\+*w*)⋅*g*\=*z*⋅(*w*⋅*g*).

### **Fechamento admissível**

z⋅ga∈Aa

*z*⋅*g*

*a*

​

∈A

*a*

​

para todo

z

*z*.

### **Separação**

z≠w⟹dΦ(z⋅ga,w⋅ga)≥δ.

*z*

\=*w*⟹*d*

Φ

​

(*z*⋅*g*

*a*

​

,*w*⋅*g*

*a*

​

)≥*δ*.

### **Decodificação**

Da(Φa(z⋅ga))=z.

D

*a*

​

(Φ

*a*

​

(*z*⋅*g*

*a*

​

))=*z*.

### **Robustez**

Para transformações

T

*T* do canal:

Pr⁡\[Da(Φa(T(z⋅ga)))=z\]≥1−ε.

Pr\[D

*a*

​

(Φ

*a*

​

(*T*(*z*⋅*g*

*a*

​

)))=*z*\]≥1−*ε*.

### **Restrição perceptual**

dP(z⋅ga,ga)≤εP.

*d*

*P*

​

(*z*⋅*g*

*a*

​

,*g*

*a*

​

)≤*ε*

*P*

​

.

Se todas forem satisfeitas, teremos um código algébrico-topológico operacional, e não apenas um conjunto informal de alterações.

---

# 12\. Operadores avaliados

## **12.1 Inversão de pixels por XOR**

Definição:

PM(g)=g+M.

*P*

*M*

​

(*g*)=*g*\+*M*.

Resultado:

* involução: sim;  
* comutatividade: sim;  
* ação de  
* F2r  
* F  
* 2  
* *r*  
* ​  
* : sim;  
* fechamento perceptual: não garantido;  
* preservação topológica: não garantida.

É a construção algébrica mais limpa, mas exige seleção rigorosa das máscaras.

---

## **12.2 Troca de intensidade entre dois níveis**

Escolha dois níveis:

c0\<c1.

*c*

0

​

\<*c*

1

​

.

Em uma região

Ri

*R*

*i*

​

, defina:

Pi(g)(p)={c0+c1−g(p),p∈Ri e g(p)∈{c0,c1},g(p),caso contraˊrio.

*P*

*i*

​

(*g*)(*p*)={

*c*

0

​

\+*c*

1

​

−*g*(*p*),

*g*(*p*),

​

*p*∈*R*

*i*

​

 e *g*(*p*)∈{*c*

0

​

,*c*

1

​

},

caso contr

a

ˊ

rio.

​

O operador troca:

c0↔c1.

*c*

0

​

↔*c*

1

​

.

Logo:

Pi2=id⁡.

*P*

*i*

2

​

\=id.

Se as regiões

Ri

*R*

*i*

​

forem disjuntas:

Ri∩Rj=∅,

*R*

*i*

​

∩*R*

*j*

​

\=∅,

então:

PiPj=PjPi.

*P*

*i*

​

*P*

*j*

​

\=*P*

*j*

​

*P*

*i*

​

.

Resultado:

* involução: sim;  
* comutatividade: sim, em regiões disjuntas;  
* baixo impacto visual: possível;  
* homologia persistente: pode ser modulada;  
* capacidade topológica global: normalmente baixa;  
* robustez: precisa ser testada contra normalização de contraste.

Este é um dos melhores candidatos para a primeira implementação.

---

## **12.3 Permutação de pares de pixels**

Escolha pares de pixels:

(ai,bi).

(*a*

*i*

​

,*b*

*i*

​

).

Defina

Pi

*P*

*i*

​

trocando suas intensidades:

Pi(g)(ai)=g(bi),

*P*

*i*

​

(*g*)(*a*

*i*

​

)=*g*(*b*

*i*

​

),

Pi(g)(bi)=g(ai).

*P*

*i*

​

(*g*)(*b*

*i*

​

)=*g*(*a*

*i*

​

).

Nos demais pixels:

Pi(g)(p)=g(p).

*P*

*i*

​

(*g*)(*p*)=*g*(*p*).

Toda transposição é uma involução:

Pi2=id⁡.

*P*

*i*

2

​

\=id.

Transposições com suportes disjuntos comutam.

Resultado:

* involução: sim;  
* comutatividade: sim, se os pares forem disjuntos;  
* histograma global: preservado;  
* soma de intensidades: preservada;  
* topologia: pode mudar;  
* detecção por histograma: potencialmente reduzida;  
* geometria local: precisa ser controlada.

---

## **12.4 Adição e remoção do mesmo pixel**

Um operador “adicionar pixel” isolado não é involutivo:

Ai(Ai(g))=Ai(g),

*A*

*i*

​

(*A*

*i*

​

(*g*))=*A*

*i*

​

(*g*),

em vez de retornar

g

*g*.

Esse operador é idempotente:

Ai2=Ai,

*A*

*i*

2

​

\=*A*

*i*

​

,

não involutivo.

Portanto, ele não gera diretamente uma ação de

F2

F

2

​

.

Para corrigir, deve ser substituído por alternância:

Pi(g)(pi)=1−g(pi).

*P*

*i*

​

(*g*)(*p*

*i*

​

)=1−*g*(*p*

*i*

​

).

Agora:

Pi2=id⁡.

*P*

*i*

2

​

\=id.

Conclusão: adição pura e remoção pura não servem como geradores de

F2r

F

2

*r*

​

; alternância serve.

---

## **12.5 Dilatação e erosão**

Dilatação

D

*D* e erosão

E

*E* geralmente não satisfazem:

D2=id⁡

*D*

2

\=id

nem

E2=id⁡.

*E*

2

\=id.

Normalmente:

D(D(g))≠g

*D*(*D*(*g*))

\=*g*

e:

E(E(g))≠g.

*E*(*E*(*g*))

\=*g*.

Além disso:

DE≠ED.

*DE*

\=*ED*.

Conclusão: dilatação e erosão convencionais não geram uma ação de

F2r

F

2

*r*

​

.

Elas podem ser usadas na geração de candidatos ou no modelo de canal, mas não como operadores fundamentais do grupo, salvo se forem restringidas a pares de variantes e redefinidas como trocas involutivas.

---

## **12.6 Deslocamento de contorno**

Um operador que desloca um contorno apenas para fora não é involutivo. Para torná-lo adequado, devem ser definidas duas configurações:

Ci(0),Ci(1)

*C*

*i*

(0)

​

,*C*

*i*

(1)

​

e um operador de troca:

Pi:Ci(0)↔Ci(1).

*P*

*i*

​

:*C*

*i*

(0)

​

↔*C*

*i*

(1)

​

.

Se as regiões de contorno forem independentes e disjuntas, os operadores podem comutar.

Resultado:

* deslocamento unilateral: não;  
* troca entre duas posições predefinidas: sim;  
* preservação topológica: possível;  
* fechamento entre combinações: precisa ser verificado.

---

## **12.7 Ponte topológica**

Considere uma pequena ponte de pixels que pode estar em dois estados:

Bi(0)=ponte enfraquecida,

*B*

*i*

(0)

​

\=ponte enfraquecida,

Bi(1)=ponte fortalecida.

*B*

*i*

(1)

​

\=ponte fortalecida.

O operador troca os estados:

Pi(Bi(0))=Bi(1),

*P*

*i*

​

(*B*

*i*

(0)

​

)=*B*

*i*

(1)

​

,

Pi(Bi(1))=Bi(0).

*P*

*i*

​

(*B*

*i*

(1)

​

)=*B*

*i*

(0)

​

.

Logo:

Pi2=id⁡.

*P*

*i*

2

​

\=id.

No entanto, duas pontes podem interagir. A aplicação de uma pode alterar o efeito topológico da outra.

Precisamos verificar:

PiPj(g)=PjPi(g)

*P*

*i*

​

*P*

*j*

​

(*g*)=*P*

*j*

​

*P*

*i*

​

(*g*)

e não apenas que seus pixels sejam diferentes. Se a assinatura topológica depender da interação global, suportes disjuntos não garantem necessariamente independência topológica, embora garantam comutatividade pixel a pixel.

---

# 13\. Critério algébrico para selecionar operadores

Represente cada máscara

Mi

*M*

*i*

​

como uma coluna de uma matriz binária:

A=\[∣∣∣M1M2⋯Mr∣∣∣\]∈F2mn×r.

*A*\=

​

∣

*M*

1

​

∣

​

∣

*M*

2

​

∣

​

⋯

​

∣

*M*

*r*

​

∣

​

​

∈F

2

*mn*×*r*

​

.

A transformação é:

gz=g0+Az.

*g*

*z*

​

\=*g*

0

​

\+*Az*.

## **Condição de independência**

rank⁡F2(A)=r.

rank

F

2

​

​

(*A*)=*r*.

Isso garante:

Az=Aw⟹z=w.

*Az*\=*Aw*⟹*z*\=*w*.

## **Condição de peso**

O peso de Hamming da alteração é:

wH(Az)=∣{p:(Az)(p)=1}∣.

*w*

*H*

​

(*Az*)=∣{*p*:(*Az*)(*p*)=1}∣.

Para baixa distorção:

wH(Az)≤t

*w*

*H*

​

(*Az*)≤*t*

para todos os símbolos utilizados.

Mas, se todas as máscaras forem combináveis, a condição precisa valer para todo:

z∈F2r.

*z*∈F

2

*r*

​

.

## **Distância mínima pixelar**

A distância mínima do código é:

dmin⁡=min⁡z≠wdH(g0+Az,g0+Aw).

*d*

min

​

\=

*z*

\=*w*

min

​

*d*

*H*

​

(*g*

0

​

\+*Az*,*g*

0

​

\+*Aw*).

Como:

(g0+Az)+(g0+Aw)=A(z+w),

(*g*

0

​

\+*Az*)+(*g*

0

​

\+*Aw*)=*A*(*z*\+*w*),

segue que:

dmin⁡=min⁡u≠0wH(Au).

*d*

min

​

\=

*u*

\=0

min

​

*w*

*H*

​

(*Au*).

Esse é exatamente o tipo de distância mínima de um código linear binário.

---

# 14\. Critério topológico

Defina uma assinatura:

Φ(g)=(β0(g),β1(g),χ(g),V(g),E(g),Pers⁡0(g),Pers⁡1(g)).

Φ(*g*)=(*β*

0

​

(*g*),*β*

1

​

(*g*),*χ*(*g*),*V*(*g*),*E*(*g*),Pers

0

​

(*g*),Pers

1

​

(*g*)).

Os termos de persistência podem ser vetores ou resumos dos diagramas.

A distância estrutural pode ser:

dAT(g,h)2=λH∑k=01∣βk(g)−βk(h)∣2+λP∑k=01dB(Dk(g),Dk(h))2+λG∥ϕG(g)−ϕG(h)∥2.

*d*

AT

​

(*g*,*h*)

2

\=*λ*

*H*

​

*k*\=0

∑

1

​

∣*β*

*k*

​

(*g*)−*β*

*k*

​

(*h*)∣

2

\+*λ*

*P*

​

*k*\=0

∑

1

​

*d*

*B*

​

(*D*

*k*

​

(*g*),*D*

*k*

​

(*h*))

2

\+*λ*

*G*

​

∥*ϕ*

*G*

​

(*g*)−*ϕ*

*G*

​

(*h*)∥

2

.

Então exigimos:

dmin⁡AT=min⁡z≠wdAT(gz,gw)≥δAT.

*d*

min

AT

​

\=

*z*

\=*w*

min

​

*d*

AT

​

(*g*

*z*

​

,*g*

*w*

​

)≥*δ*

AT

​

.

A homologia persistente oferece descritores multiescala mediante nascimento e morte de características topológicas; complexos cubicais são usados justamente por se ajustarem às grades de imagens.arxiv+1

---

# 15\. Relação com

# ΔI

# Δ*I*

Defina:

Istr(g)=θTΦ(g).

*I*

str

​

(*g*)=*θ*

*T*

Φ(*g*).

Então:

ΔI(z;g0)=Istr(z⋅g0)−Istr(g0).

Δ*I*(*z*;*g*

0

​

)=*I*

str

​

(*z*⋅*g*

0

​

)−*I*

str

​

(*g*

0

​

).

Para o código ser decodificável apenas por

ΔI

Δ*I*, seria necessário:

z≠w⟹ΔI(z;g0)≠ΔI(w;g0).

*z*

\=*w*⟹Δ*I*(*z*;*g*

0

​

)

\=Δ*I*(*w*;*g*

0

​

).

Isso é muito exigente e provavelmente frágil.

A formulação mais segura é:

Ψ(g)=(Φ(g),ΔI(g∣g0)).

Ψ(*g*)=(Φ(*g*),Δ*I*(*g*∣*g*

0

​

)).

O decodificador usa:

z^=arg⁡min⁡z∈F2rdΨ(Ψ(g^),Ψ(z⋅g0)).

*z*

\=arg

*z*∈F

2

*r*

​

min

​

*d*

Ψ

​

(Ψ(

*g*

​

),Ψ(*z*⋅*g*

0

​

)).

Assim,

ΔI

Δ*I* complementa a assinatura completa.

---

# 16\. Construção recomendada

A melhor primeira construção é uma ação por trocas locais involutivas e com suportes disjuntos.

Escolha regiões:

R1,…,Rr⊆Ω

*R*

1

​

,…,*R*

*r*

​

⊆Ω

tais que:

Ri∩Rj=∅para i≠j.

*R*

*i*

​

∩*R*

*j*

​

\=∅para *i*

\=*j*.

Em cada região

Ri

*R*

*i*

​

, crie exatamente duas configurações:

ρi(0)eρi(1).

*ρ*

*i*

(0)

​

e*ρ*

*i*

(1)

​

.

Defina:

Pi:ρi(0)↔ρi(1).

*P*

*i*

​

:*ρ*

*i*

(0)

​

↔*ρ*

*i*

(1)

​

.

Como

Pi

*P*

*i*

​

troca dois estados:

Pi2=id⁡.

*P*

*i*

2

​

\=id.

Como os suportes são disjuntos:

PiPj=PjPi.

*P*

*i*

​

*P*

*j*

​

\=*P*

*j*

​

*P*

*i*

​

.

Portanto:

z⋅g0=P1z1⋯Przr(g0)

*z*⋅*g*

0

​

\=*P*

1

*z*

1

​

​

⋯*P*

*r*

*z*

*r*

​

​

(*g*

0

​

)

é uma ação verdadeira de

F2r

F

2

*r*

​

.

As configurações podem ser:

* dois níveis próximos de intensidade;  
* duas posições subpixel de um contorno;  
* duas distribuições locais com o mesmo histograma;  
* duas microestruturas que preservam  
* β0  
* *β*  
* 0  
* ​  
* e  
* β1  
* *β*  
* 1  
* ​  
* ;  
* dois padrões com assinaturas persistentes separadas.

---

# 17\. Algoritmo de verificação exata

Para cada caractere

a

*a*:

1. Escolher o glifo-base  
2. ga  
3. *g*  
4. *a*  
5. ​  
6. .  
7. Construir operadores  
8. P1,…,Pr  
9. *P*  
10. 1  
11. ​  
12. ,…,*P*  
13. *r*  
14. ​  
15. .  
16. Verificar involução:

Pi2(g)=g.

*P*

*i*

2

​

(*g*)=*g*.

1. Verificar comutatividade:

PiPj(g)=PjPi(g).

*P*

*i*

​

*P*

*j*

​

(*g*)=*P*

*j*

​

*P*

*i*

​

(*g*).

1. Enumerar todos os elementos:

z∈F2r.

*z*∈F

2

*r*

​

.

1. Gerar a órbita:

gz=z⋅ga.

*g*

*z*

​

\=*z*⋅*g*

*a*

​

.

1. Verificar ausência de colisões:

gz≠gwpara z≠w.

*g*

*z*

​

\=*g*

*w*

​

para *z*

\=*w*.

1. Verificar legibilidade:

OCR⁡(gz)=a.

OCR(*g*

*z*

​

)=*a*.

1. Calcular:

K(gz),H0(K(gz)),H1(K(gz)),D0(gz),D1(gz).

*K*(*g*

*z*

​

),*H*

0

​

(*K*(*g*

*z*

​

)),*H*

1

​

(*K*(*g*

*z*

​

)),*D*

0

​

(*g*

*z*

​

),*D*

1

​

(*g*

*z*

​

).

1. Verificar as restrições topológicas.  
2. Aplicar transformações do canal.  
3. Calcular a matriz de confusão.  
4. Determinar a margem mínima:

δ=min⁡z≠wdAT(gz,gw).

*δ*\=

*z*

\=*w*

min

​

*d*

AT

​

(*g*

*z*

​

,*g*

*w*

​

).

1. Aceitar o conjunto apenas se todas as combinações forem admissíveis.

Para imagens, ferramentas de homologia cubical persistente podem operar diretamente sobre matrizes 2D. O CubicalRipser, por exemplo, declara suporte a imagens 2D, coeficientes em

F2

F

2

​

e construções de filtração cubical.github

# 18\. Veredicto matemático

Os operadores com maior potencial para formar um verdadeiro código são:

1. máscaras XOR de pixels, desde que todas as combinações sejam admissíveis;  
2. trocas entre dois níveis de intensidade;  
3. transposições de pares de pixels;  
4. trocas entre duas configurações locais de contorno;  
5. trocas entre duas microestruturas topológicas predefinidas.

Não servem diretamente:

* adição pura de pixel;  
* remoção pura de pixel;  
* dilatação convencional;  
* erosão convencional;  
* suavização;  
* desfoque;  
* aumento unilateral de intensidade;  
* deslocamento unilateral de contorno.

Esses últimos falham principalmente porque não são involuções ou porque não comutam.

A estrutura central obtida é:

gz=g0+Az,z∈F2r

*g*

*z*

​

\=*g*

0

​

\+*Az*,*z*∈F

2

*r*

​

​

no caso binário linear, ou:

gz=P1z1⋯Przr(g0)

*g*

*z*

​

\=*P*

1

*z*

1

​

​

⋯*P*

*r*

*z*

*r*

​

​

(*g*

0

​

)

​

no caso geral.

O código será autenticamente algébrico-topológico quando:

Pi2=id⁡,PiPj=PjPi,∣Orb⁡(g0)∣=2r,Orb⁡(g0)⊆Aa,dAT(gz,gw)≥δ,D(Φ(T(gz)))=z com alta probabilidade.

​

*P*

*i*

2

​

\=id,

*P*

*i*

​

*P*

*j*

​

\=*P*

*j*

​

*P*

*i*

​

,

∣Orb(*g*

0

​

)∣=2

*r*

,

Orb(*g*

0

​

)⊆A

*a*

​

,

*d*

AT

​

(*g*

*z*

​

,*g*

*w*

​

)≥*δ*,

D(Φ(*T*(*g*

*z*

​

)))=*z* com alta probabilidade.

​

​

A inovação matemática mais promissora é construir operadores que formem uma ação livre de

F2r

F

2

*r*

​

, preservem a homologia global do caractere e codifiquem os bits em eventos de homologia persistente local. Isso fornece, simultaneamente, estrutura algébrica, controle topológico e uma regra objetiva de decodificação.

