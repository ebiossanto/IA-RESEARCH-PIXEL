Vou construir a versão formal completa e corrigir um ponto importante: para garantir que cada evento seja realmente **local**, a persistência deve ser calculada em uma janela cubical identificada, ou por homologia relativa. Caso contrário, pixels exteriores à janela podem interferir no nascimento e na morte da classe.

Complexos cubicais são uma representação natural de imagens em grade, e a persistência cubical pode ser calculada diretamente a partir dos valores dos pixels. [\[arxiv.org\]](https://arxiv.org/abs/2606.04801), [\[arxiv.org\]](https://arxiv.org/pdf/2606.04801)

# **1\. Espaço dos glifos**

Seja

Ω={1,…,m}×{1,…,n}\\Omega=\\{1,\\ldots,m\\}\\times\\{1,\\ldots,n\\}Ω={1,…,m}×{1,…,n}

uma grade finita.

Um glifo em escala de cinza é uma função

g:Ω→\[0,1\].g:\\Omega\\to\[0,1\].g:Ω→\[0,1\].

Usaremos g(p)g(p)g(p) como valor de filtração, não como intensidade visual direta. Se a convenção da imagem for “preto \= 1”, pode-se tomar:

g(p)=1−I(p),g(p)=1-I(p),g(p)=1−I(p),

onde I(p)I(p)I(p) é a intensidade visual.

Fixe um limiar de suporte

θ∈(0,1).\\theta\\in(0,1).θ∈(0,1).

Definimos o suporte visível do caractere por

Sθ(g)={p∈Ω:g(p)≤θ}.S\_\\theta(g)=\\{p\\in\\Omega:g(p)\\le\\theta\\}.Sθ​(g)={p∈Ω:g(p)≤θ}.

Assim, pixels com valor de filtração menor ou igual a θ\\thetaθ pertencem ao corpo visível do glifo.

O complexo cubical global é

Kθ(g)=⋃p∈Sθ(g)Qp,K\_\\theta(g) \= \\bigcup\_{p\\in S\_\\theta(g)}Q\_p,Kθ​(g)=p∈Sθ​(g)⋃​Qp​,

onde QpQ\_pQp​ é o quadrado fechado associado ao pixel ppp, juntamente com suas faces.

A homologia global é

Hkglob(g)=Hk(Kθ(g);F2).H\_k^{\\mathrm{glob}}(g) \= H\_k(K\_\\theta(g);\\mathbb F\_2).Hkglob​(g)=Hk​(Kθ​(g);F2​).

---

# **2\. Glifo-base normalizado**

A construção requer um glifo-base previamente normalizado, denotado por

g0.g\_{\\mathbf 0}.g0​.

O símbolo 0\\mathbf 00 representa o vetor nulo de

F2r.\\mathbb F\_2^r.F2r​.

Escolhemos rrr janelas disjuntas:

W1,…,Wr⊆Sθ(g0),W\_1,\\ldots,W\_r\\subseteq S\_\\theta(g\_{\\mathbf 0}),W1​,…,Wr​⊆Sθ​(g0​),

com

Wi∩Wj=∅para i≠j.W\_i\\cap W\_j=\\varnothing \\qquad \\text{para }i\\ne j.Wi​∩Wj​=∅para i=j.

Inicialmente, cada janela será um bloco 3×33\\times33×3:

Wi=\[qi,11qi,12qi,13qi,21qi,22qi,23qi,31qi,32qi,33\].W\_i= \\begin{bmatrix} q\_{i,11}\&q\_{i,12}\&q\_{i,13}\\\\ q\_{i,21}\&q\_{i,22}\&q\_{i,23}\\\\ q\_{i,31}\&q\_{i,32}\&q\_{i,33} \\end{bmatrix}.Wi​=​qi,11​qi,21​qi,31​​qi,12​qi,22​qi,32​​qi,13​qi,23​qi,33​​​.

Defina o centro:

ci=qi,22c\_i=q\_{i,22}ci​=qi,22​

e o anel:

Ai=Wi∖{ci}.A\_i=W\_i\\setminus\\{c\_i\\}.Ai​=Wi​∖{ci​}.

O complexo cubical formado pelos oito pixels de AiA\_iAi​ é homotopicamente equivalente a um círculo:

K(Ai)≃S1.K(A\_i)\\simeq S^1.K(Ai​)≃S1.

Portanto:

H1(K(Ai);F2)≅F2.H\_1(K(A\_i);\\mathbb F\_2)\\cong\\mathbb F\_2.H1​(K(Ai​);F2​)≅F2​.

Já o bloco completo é contrátil:

K(Wi)≃{ponto},K(W\_i)\\simeq\\{\\mathrm{ponto}\\},K(Wi​)≃{ponto},

logo:

H1(K(Wi);F2)=0.H\_1(K(W\_i);\\mathbb F\_2)=0.H1​(K(Wi​);F2​)=0.

Essa diferença é o mecanismo utilizado para criar um evento persistente.

---

# **3\. Parâmetros locais**

Para cada janela WiW\_iWi​, escolha três valores:

0≤ai\<di,0\<di,1\<θ.0\\le a\_i\<d\_{i,0}\<d\_{i,1}\<\\theta.0≤ai​\<di,0​\<di,1​\<θ.

Interpretamos:

* aia\_iai​: nascimento do ciclo local;  
* di,0d\_{i,0}di,0​: morte correspondente ao bit 000;  
* di,1d\_{i,1}di,1​: morte correspondente ao bit 111\.

Como todos satisfazem

ai,di,0,di,1\<θ,a\_i,d\_{i,0},d\_{i,1}\<\\theta,ai​,di,0​,di,1​\<θ,

todos os nove pixels continuam pertencendo ao suporte global do caractere.

---

# **4\. Configurações locais**

Para u∈F2={0,1}u\\in\\mathbb F\_2=\\{0,1\\}u∈F2​={0,1}, defina a configuração local

Li(u):Wi→\[0,1\]L\_i^{(u)}:W\_i\\to\[0,1\]Li(u)​:Wi​→\[0,1\]

por

Li(u)(p)={ai,p∈Ai,di,u,p=ci.L\_i^{(u)}(p)= \\begin{cases} a\_i,\&p\\in A\_i,\\\\ d\_{i,u},\&p=c\_i. \\end{cases}Li(u)​(p)={ai​,di,u​,​p∈Ai​,p=ci​.​

Portanto:

Li(0)=\[aiaiaiaidi,0aiaiaiai\],L\_i^{(0)} \= \\begin{bmatrix} a\_i\&a\_i\&a\_i\\\\ a\_i\&d\_{i,0}\&a\_i\\\\ a\_i\&a\_i\&a\_i \\end{bmatrix},Li(0)​=​ai​ai​ai​​ai​di,0​ai​​ai​ai​ai​​​,

e

Li(1)=\[aiaiaiaidi,1aiaiaiai\].L\_i^{(1)} \= \\begin{bmatrix} a\_i\&a\_i\&a\_i\\\\ a\_i\&d\_{i,1}\&a\_i\\\\ a\_i\&a\_i\&a\_i \\end{bmatrix}.Li(1)​=​ai​ai​ai​​ai​di,1​ai​​ai​ai​ai​​​.

As duas configurações têm:

* os mesmos pixels;  
* o mesmo suporte binário;  
* o mesmo anel;  
* somente um valor central diferente.

---

# **5\. Família codificada de glifos**

Para cada vetor

z=(z1,…,zr)∈F2r,z=(z\_1,\\ldots,z\_r)\\in\\mathbb F\_2^r,z=(z1​,…,zr​)∈F2r​,

definimos o glifo gzg\_zgz​ por

gz(p)={ai,p∈Ai,di,zi,p=ci,g0(p),p∉⋃i=1rWi.g\_z(p)= \\begin{cases} a\_i,\&p\\in A\_i,\\\\ d\_{i,z\_i},\&p=c\_i,\\\\ g\_{\\mathbf 0}(p), & p\\notin\\displaystyle\\bigcup\_{i=1}^rW\_i. \\end{cases}gz​(p)=⎩⎨⎧​ai​,di,zi​​,g0​(p),​p∈Ai​,p=ci​,p∈/i=1⋃r​Wi​.​

O conjunto de palavras-código é

C={gz:z∈F2r}.\\mathcal C= \\{g\_z:z\\in\\mathbb F\_2^r\\}.C={gz​:z∈F2r​}.

Esse conjunto contém, potencialmente,

2r2^r2r

variantes do mesmo caractere.

---

# **6\. Operadores fundamentais**

Sejam

e1,…,ere\_1,\\ldots,e\_re1​,…,er​

os vetores da base canônica de F2r\\mathbb F\_2^rF2r​.

Defina

Pi:C→CP\_i:\\mathcal C\\to\\mathcal CPi​:C→C

por

Pi(gz)=gz+ei.P\_i(g\_z)=g\_{z+e\_i}.Pi​(gz​)=gz+ei​​.

A soma é efetuada em F2r\\mathbb F\_2^rF2r​, portanto módulo 2\.

Isso significa que PiP\_iPi​ troca somente o estado da janela WiW\_iWi​:

di,0⟷di,1.d\_{i,0}\\longleftrightarrow d\_{i,1}.di,0​⟷di,1​.

Explicitamente,

Pi(g)(p)={di,1,p=ci e g(ci)=di,0,di,0,p=ci e g(ci)=di,1,g(p),p≠ci.P\_i(g)(p)= \\begin{cases} d\_{i,1},& p=c\_i\\text{ e }g(c\_i)=d\_{i,0},\\\\ d\_{i,0},& p=c\_i\\text{ e }g(c\_i)=d\_{i,1},\\\\ g(p),\&p\\ne c\_i. \\end{cases}Pi​(g)(p)=⎩⎨⎧​di,1​,di,0​,g(p),​p=ci​ e g(ci​)=di,0​,p=ci​ e g(ci​)=di,1​,p=ci​.​

---

# **7\. Involutividade**

## **Lema 1**

Para todo iii,

Pi2=id⁡C.P\_i^2=\\operatorname{id}\_{\\mathcal C}.Pi2​=idC​.

## **Demonstração**

Para qualquer gz∈Cg\_z\\in\\mathcal Cgz​∈C,

Pi2(gz)=Pi(gz+ei)=gz+ei+ei.P\_i^2(g\_z) \= P\_i(g\_{z+e\_i}) \= g\_{z+e\_i+e\_i}.Pi2​(gz​)=Pi​(gz+ei​​)=gz+ei​+ei​​.

Em F2r\\mathbb F\_2^rF2r​,

ei+ei=0.e\_i+e\_i=0.ei​+ei​=0.

Logo,

Pi2(gz)=gz.P\_i^2(g\_z)=g\_z.Pi2​(gz​)=gz​.

Portanto,

Pi2=id⁡C.P\_i^2=\\operatorname{id}\_{\\mathcal C}.Pi2​=idC​.

□\\square□

---

# **8\. Comutatividade**

## **Lema 2**

Para quaisquer i,ji,ji,j,

PiPj=PjPi.P\_iP\_j=P\_jP\_i.Pi​Pj​=Pj​Pi​.

## **Demonstração**

Para qualquer gzg\_zgz​,

PiPj(gz)=Pi(gz+ej)=gz+ej+ei.P\_iP\_j(g\_z) \= P\_i(g\_{z+e\_j}) \= g\_{z+e\_j+e\_i}.Pi​Pj​(gz​)=Pi​(gz+ej​​)=gz+ej​+ei​​.

Analogamente,

PjPi(gz)=gz+ei+ej.P\_jP\_i(g\_z) \= g\_{z+e\_i+e\_j}.Pj​Pi​(gz​)=gz+ei​+ej​​.

Como a soma em F2r\\mathbb F\_2^rF2r​ é comutativa,

ei+ej=ej+ei.e\_i+e\_j=e\_j+e\_i.ei​+ej​=ej​+ei​.

Logo,

PiPj(gz)=PjPi(gz).P\_iP\_j(g\_z)=P\_jP\_i(g\_z).Pi​Pj​(gz​)=Pj​Pi​(gz​).

□\\square□

A disjunção das janelas fornece também uma interpretação pixelar: PiP\_iPi​ e PjP\_jPj​ modificam pixels centrais diferentes.

---

# **9\. Ação de F2r\\mathbb F\_2^rF2r​**

Defina

α:F2r×C→C\\alpha: \\mathbb F\_2^r\\times\\mathcal C \\to\\mathcal Cα:F2r​×C→C

por

α(x,gz)=gx+z.\\alpha(x,g\_z)=g\_{x+z}.α(x,gz​)=gx+z​.

Equivalentemente,

x⋅gz=P1x1∘⋯∘Prxr(gz).x\\cdot g\_z \= P\_1^{x\_1}\\circ\\cdots\\circ P\_r^{x\_r}(g\_z).x⋅gz​=P1x1​​∘⋯∘Prxr​​(gz​).

## **Teorema 1**

A aplicação α\\alphaα define uma ação de F2r\\mathbb F\_2^rF2r​ sobre C\\mathcal CC.

## **Demonstração**

Para o elemento neutro 0\\mathbf 00:

0⋅gz=g0+z=gz.\\mathbf 0\\cdot g\_z \= g\_{\\mathbf 0+z} \= g\_z.0⋅gz​=g0+z​=gz​.

Se x,y∈F2rx,y\\in\\mathbb F\_2^rx,y∈F2r​, então

x⋅(y⋅gz)=x⋅gy+z=gx+y+z.x\\cdot(y\\cdot g\_z) \= x\\cdot g\_{y+z} \= g\_{x+y+z}.x⋅(y⋅gz​)=x⋅gy+z​=gx+y+z​.

Por outro lado,

(x+y)⋅gz=gx+y+z.(x+y)\\cdot g\_z \= g\_{x+y+z}.(x+y)⋅gz​=gx+y+z​.

Portanto,

x⋅(y⋅gz)=(x+y)⋅gz.x\\cdot(y\\cdot g\_z) \= (x+y)\\cdot g\_z.x⋅(y⋅gz​)=(x+y)⋅gz​.

□\\square□

---

# **10\. Liberdade da ação**

## **Teorema 2**

A ação de F2r\\mathbb F\_2^rF2r​ sobre C\\mathcal CC é livre.

## **Demonstração**

Suponha que

x⋅gz=gz.x\\cdot g\_z=g\_z.x⋅gz​=gz​.

Então:

gx+z=gz.g\_{x+z}=g\_z.gx+z​=gz​.

Se x≠0x\\ne0x=0, existe um índice iii tal que

xi=1.x\_i=1.xi​=1.

Consequentemente,

(x+z)i≠zi.(x+z)\_i\\ne z\_i.(x+z)i​=zi​.

No pixel central cic\_ici​, os dois glifos possuem valores diferentes:

gx+z(ci)=di,(x+z)i,g\_{x+z}(c\_i)=d\_{i,(x+z)\_i},gx+z​(ci​)=di,(x+z)i​​,

enquanto

gz(ci)=di,zi.g\_z(c\_i)=d\_{i,z\_i}.gz​(ci​)=di,zi​​.

Como

di,0≠di,1,d\_{i,0}\\ne d\_{i,1},di,0​=di,1​,

segue que

gx+z≠gz.g\_{x+z}\\ne g\_z.gx+z​=gz​.

Isso contradiz a hipótese. Portanto,

x=0.x=0.x=0.

Logo, o estabilizador de qualquer gzg\_zgz​ é trivial:

Stab⁡(gz)={0}.\\operatorname{Stab}(g\_z)=\\{0\\}.Stab(gz​)={0}.

A ação é livre. □\\square□

## **Corolário**

Cada órbita contém exatamente

2r2^r2r

glifos.

Como a ação também é transitiva sobre C\\mathcal CC, o conjunto C\\mathcal CC é um torsor de F2r\\mathbb F\_2^rF2r​.

---

# **11\. Preservação da homologia global**

## **Teorema 3**

Para todo

z∈F2r,z\\in\\mathbb F\_2^r,z∈F2r​,

temos

Kθ(gz)=Kθ(g0).K\_\\theta(g\_z)=K\_\\theta(g\_{\\mathbf0}).Kθ​(gz​)=Kθ​(g0​).

Consequentemente,

Hk(Kθ(gz);F2)=Hk(Kθ(g0);F2)H\_k(K\_\\theta(g\_z);\\mathbb F\_2) \= H\_k(K\_\\theta(g\_{\\mathbf0});\\mathbb F\_2)Hk​(Kθ​(gz​);F2​)=Hk​(Kθ​(g0​);F2​)

para todo k≥0k\\ge0k≥0.

## **Demonstração**

Fora das janelas WiW\_iWi​, os glifos são idênticos.

Dentro das janelas, os únicos valores possíveis são

ai,di,0,di,1.a\_i,\\quad d\_{i,0},\\quad d\_{i,1}.ai​,di,0​,di,1​.

Por hipótese:

ai\<θ,di,0\<θ,di,1\<θ.a\_i\<\\theta,\\qquad d\_{i,0}\<\\theta,\\qquad d\_{i,1}\<\\theta.ai​\<θ,di,0​\<θ,di,1​\<θ.

Portanto, para todo zzz,

Wi⊆Sθ(gz).W\_i\\subseteq S\_\\theta(g\_z).Wi​⊆Sθ​(gz​).

Nenhum pixel é adicionado ou removido do suporte quando o vetor zzz muda. Assim:

Sθ(gz)=Sθ(g0).S\_\\theta(g\_z) \= S\_\\theta(g\_{\\mathbf0}).Sθ​(gz​)=Sθ​(g0​).

Logo, os complexos cubicais são iguais:

Kθ(gz)=Kθ(g0).K\_\\theta(g\_z) \= K\_\\theta(g\_{\\mathbf0}).Kθ​(gz​)=Kθ​(g0​).

A igualdade dos grupos de homologia segue imediatamente.

□\\square□

## **Consequências**

Para todo zzz,

βk(gz)=βk(g0),\\beta\_k(g\_z)=\\beta\_k(g\_{\\mathbf0}),βk​(gz​)=βk​(g0​),

em particular:

β0(gz)=β0(g0),\\beta\_0(g\_z)=\\beta\_0(g\_{\\mathbf0}),β0​(gz​)=β0​(g0​), β1(gz)=β1(g0),\\beta\_1(g\_z)=\\beta\_1(g\_{\\mathbf0}),β1​(gz​)=β1​(g0​),

e

χ(gz)=χ(g0).\\chi(g\_z)=\\chi(g\_{\\mathbf0}).χ(gz​)=χ(g0​).

Portanto, a topologia final do caractere não é alterada.

---

# **12\. Persistência local rigorosamente isolada**

Para evitar interferência do restante do caractere, a persistência da janela WiW\_iWi​ é calculada apenas no complexo cubical restrito a WiW\_iWi​.

Para t∈\[0,1\]t\\in\[0,1\]t∈\[0,1\], defina:

Wit(g)={p∈Wi:g(p)≤t}.W\_i^t(g) \= \\{p\\in W\_i:g(p)\\le t\\}.Wit​(g)={p∈Wi​:g(p)≤t}.

O complexo local é

Kit(g)=K(Wit(g)).K\_i^t(g)=K(W\_i^t(g)).Kit​(g)=K(Wit​(g)).

Como

s≤t⟹Kis(g)⊆Kit(g),s\\le t \\quad\\Longrightarrow\\quad K\_i^s(g)\\subseteq K\_i^t(g),s≤t⟹Kis​(g)⊆Kit​(g),

temos uma filtração:

Ki(g)={Kit(g)}t∈\[0,1\].\\mathcal K\_i(g) \= \\{K\_i^t(g)\\}\_{t\\in\[0,1\]}.Ki​(g)={Kit​(g)}t∈\[0,1\]​.

Aplicamos homologia com coeficientes em F2\\mathbb F\_2F2​:

Hi,1(g)={H1(Kit(g);F2)}t∈\[0,1\].\\mathcal H\_{i,1}(g) \= \\{ H\_1(K\_i^t(g);\\mathbb F\_2) \\}\_{t\\in\[0,1\]}.Hi,1​(g)={H1​(Kit​(g);F2​)}t∈\[0,1\]​.

---

# **13\. Cálculo exato do evento persistente**

Fixe gzg\_zgz​ e uma janela WiW\_iWi​.

## **Caso 1: t\<ait\<a\_it\<ai​**

Nenhum pixel da janela está presente:

Kit(gz)=∅.K\_i^t(g\_z)=\\varnothing.Kit​(gz​)=∅.

Logo:

H1(Kit(gz);F2)=0.H\_1(K\_i^t(g\_z);\\mathbb F\_2)=0.H1​(Kit​(gz​);F2​)=0.

## **Caso 2: ai≤t\<di,zia\_i\\le t\<d\_{i,z\_i}ai​≤t\<di,zi​​**

Os oito pixels do anel pertencem ao complexo, mas o centro ainda não:

Kit(gz)=K(Ai).K\_i^t(g\_z)=K(A\_i).Kit​(gz​)=K(Ai​).

Como

K(Ai)≃S1,K(A\_i)\\simeq S^1,K(Ai​)≃S1,

temos:

H1(Kit(gz);F2)≅F2.H\_1(K\_i^t(g\_z);\\mathbb F\_2) \\cong\\mathbb F\_2.H1​(Kit​(gz​);F2​)≅F2​.

Uma classe unidimensional nasce em

t=ai.t=a\_i.t=ai​.

## **Caso 3: t≥di,zit\\ge d\_{i,z\_i}t≥di,zi​​**

O pixel central entra no complexo:

Kit(gz)=K(Wi).K\_i^t(g\_z)=K(W\_i).Kit​(gz​)=K(Wi​).

O bloco 3×33\\times33×3 completo é contrátil, portanto:

H1(Kit(gz);F2)=0.H\_1(K\_i^t(g\_z);\\mathbb F\_2)=0.H1​(Kit​(gz​);F2​)=0.

A classe morre em

t=di,zi.t=d\_{i,z\_i}.t=di,zi​​.

## **Conclusão**

O código de barras local em dimensão 1 contém exatamente o intervalo

Ji(zi)=\[ai,di,zi).J\_i(z\_i) \= \[a\_i,d\_{i,z\_i}).Ji​(zi​)=\[ai​,di,zi​​).

Para o bit zero:

Ji(0)=\[ai,di,0),J\_i(0)=\[a\_i,d\_{i,0}),Ji​(0)=\[ai​,di,0​),

e para o bit um:

Ji(1)=\[ai,di,1).J\_i(1)=\[a\_i,d\_{i,1}).Ji​(1)=\[ai​,di,1​).

A persistência é:

ℓi,0=di,0−ai,\\ell\_{i,0}=d\_{i,0}-a\_i,ℓi,0​=di,0​−ai​, ℓi,1=di,1−ai.\\ell\_{i,1}=d\_{i,1}-a\_i.ℓi,1​=di,1​−ai​.

Como

di,0\<di,1,d\_{i,0}\<d\_{i,1},di,0​\<di,1​,

segue que

ℓi,0\<ℓi,1.\\ell\_{i,0}\<\\ell\_{i,1}.ℓi,0​\<ℓi,1​.

O bit não é determinado pela existência final de um buraco. Ele é determinado pela **duração da classe local**.

---

# **14\. Assinatura persistente global do código**

Defina

Φ(gz)=(J1(z1),…,Jr(zr)).\\Phi(g\_z) \= \\bigl( J\_1(z\_1),\\ldots,J\_r(z\_r) \\bigr).Φ(gz​)=(J1​(z1​),…,Jr​(zr​)).

Equivalentemente, como os nascimentos aia\_iai​ são conhecidos:

Φ(gz)=(d1,z1,…,dr,zr).\\Phi(g\_z) \= \\bigl( d\_{1,z\_1},\\ldots,d\_{r,z\_r} \\bigr).Φ(gz​)=(d1,z1​​,…,dr,zr​​).

## **Teorema 4**

A aplicação

Φ:C→Rr\\Phi:\\mathcal C\\to\\mathbb R^rΦ:C→Rr

é injetiva.

## **Demonstração**

Suponha

Φ(gz)=Φ(gw).\\Phi(g\_z)=\\Phi(g\_w).Φ(gz​)=Φ(gw​).

Então, para todo iii,

di,zi=di,wi.d\_{i,z\_i}=d\_{i,w\_i}.di,zi​​=di,wi​​.

Como

di,0≠di,1,d\_{i,0}\\ne d\_{i,1},di,0​=di,1​,

segue que

zi=wiz\_i=w\_izi​=wi​

para todo iii. Logo:

z=w.z=w.z=w.

Portanto:

gz=gw.g\_z=g\_w.gz​=gw​.

□\\square□

Assim, os eventos persistentes locais determinam unicamente o vetor de bits.

---

# **15\. Decodificação**

Defina, para cada região,

ηi=di,0+di,12.\\eta\_i \= \\frac{d\_{i,0}+d\_{i,1}}{2}.ηi​=2di,0​+di,1​​.

Se a morte da classe local observada for d^i\\widehat d\_idi​, defina:

z^i={0,d^i\<ηi,1,d^i\>ηi.\\widehat z\_i= \\begin{cases} 0,&\\widehat d\_i\<\\eta\_i,\\\\\[2mm\] 1,&\\widehat d\_i\>\\eta\_i. \\end{cases}zi​=⎩⎨⎧​0,1,​di​\<ηi​,di​\>ηi​.​

De forma equivalente:

z^i=arg⁡min⁡u∈{0,1}∣d^i−di,u∣.\\widehat z\_i \= \\arg\\min\_{u\\in\\{0,1\\}} |\\widehat d\_i-d\_{i,u}|.zi​=argu∈{0,1}min​∣di​−di,u​∣.

O vetor recuperado é

z^=(z^1,…,z^r).\\widehat z \= (\\widehat z\_1,\\ldots,\\widehat z\_r).z=(z1​,…,zr​).

No modelo sem ruído:

z^=z.\\widehat z=z.z=z.

---

# **16\. Separação pela distância bottleneck**

Os diagramas locais ideais são

Di(0)={(ai,di,0)}D\_i^{(0)}=\\{(a\_i,d\_{i,0})\\}Di(0)​={(ai​,di,0​)}

e

Di(1)={(ai,di,1)}.D\_i^{(1)}=\\{(a\_i,d\_{i,1})\\}.Di(1)​={(ai​,di,1​)}.

O custo de emparelhar diretamente os dois pontos é

di,1−di,0.d\_{i,1}-d\_{i,0}.di,1​−di,0​.

O custo de enviar um ponto (ai,d)(a\_i,d)(ai​,d) à diagonal é

d−ai2.\\frac{d-a\_i}{2}.2d−ai​​.

Assim, a distância bottleneck exata entre os dois diagramas unitários é

δi=dB(Di(0),Di(1))=min⁡{di,1−di,0,di,1−ai2}.\\delta\_i \= d\_B(D\_i^{(0)},D\_i^{(1)}) \= \\min \\left\\{ d\_{i,1}-d\_{i,0}, \\frac{d\_{i,1}-a\_i}{2} \\right\\}.δi​=dB​(Di(0)​,Di(1)​)=min{di,1​−di,0​,2di,1​−ai​​}.

Isso corrige uma simplificação comum: a distância entre as palavras não é automaticamente di,1−di,0d\_{i,1}-d\_{i,0}di,1​−di,0​, pois o emparelhamento com a diagonal pode ser mais barato.

Uma condição suficiente para que o emparelhamento direto seja ótimo é

di,1−di,0≤di,1−ai2.d\_{i,1}-d\_{i,0} \\le \\frac{d\_{i,1}-a\_i}{2}.di,1​−di,0​≤2di,1​−ai​​.

Equivalentemente:

di,1+ai≤2di,0.d\_{i,1}+a\_i\\le2d\_{i,0}.di,1​+ai​≤2di,0​.

Sob essa condição:

δi=di,1−di,0.\\delta\_i=d\_{i,1}-d\_{i,0}.δi​=di,1​−di,0​.

A distância mínima topológica do código é

δmin⁡=min⁡1≤i≤rδi.\\delta\_{\\min} \= \\min\_{1\\le i\\le r}\\delta\_i.δmin​=1≤i≤rmin​δi​.

---

# **17\. Robustez certificada sob ruído limitado**

Suponha que o glifo recebido seja g^\\widehat gg​ e que, em todas as janelas,

∥g^−gz∥∞≤ε.\\|\\widehat g-g\_z\\|\_\\infty\\le\\varepsilon.∥g​−gz​∥∞​≤ε.

O teorema de estabilidade de diagramas de persistência limita a distância bottleneck pela norma uniforme da perturbação:

dB(D(gz),D(g^))≤∥gz−g^∥∞.d\_B(D(g\_z),D(\\widehat g)) \\le \\|g\_z-\\widehat g\\|\_\\infty.dB​(D(gz​),D(g​))≤∥gz​−g​∥∞​.

Esse resultado formaliza que pequenas alterações na função de filtração produzem pequenas alterações em seus diagramas de persistência. [\[math.uchicago.edu\]](https://math.uchicago.edu/~shmuel/AAT-readings/Data%20Analysis%20/Edelsbrunner,%20Harer,%20Stability.pdf), [\[arxiv.org\]](https://arxiv.org/html/2006.16824v6)

Para cada janela:

dB(Di(gz),Di(g^))≤ε.d\_B(D\_i(g\_z),D\_i(\\widehat g)) \\le\\varepsilon.dB​(Di​(gz​),Di​(g​))≤ε.

Uma condição suficiente para decodificação inequívoca é:

2ε\<δmin⁡.2\\varepsilon\<\\delta\_{\\min}.2ε\<δmin​.

Ou seja:

ε\<δmin⁡2.\\boxed{ \\varepsilon\<\\frac{\\delta\_{\\min}}{2}. }ε\<2δmin​​.​

Além disso, para impedir que o intervalo persistente seja confundido com a diagonal, exigimos:

di,0−ai\>2ε.d\_{i,0}-a\_i\>2\\varepsilon.di,0​−ai​\>2ε.

Para preservar o suporte global mesmo após perturbação:

di,1+ε\<θ.d\_{i,1}+\\varepsilon\<\\theta.di,1​+ε\<θ.

Portanto, condições suficientes são:

di,0−ai\>2ε,δi\>2ε,di,1+ε\<θ.\\boxed{ \\begin{aligned} d\_{i,0}-a\_i&\>2\\varepsilon,\\\\ \\delta\_i&\>2\\varepsilon,\\\\ d\_{i,1}+\\varepsilon&\<\\theta. \\end{aligned} }di,0​−ai​δi​di,1​+ε​\>2ε,\>2ε,\<θ.​​

Essas são garantias matemáticas no modelo de ruído limitado em norma L∞L\_\\inftyL∞​.

---

# **18\. Relação com ΔI\\Delta IΔI**

Defina a informação persistente local como o comprimento do intervalo:

Ii(gz)=di,zi−ai.I\_i(g\_z)=d\_{i,z\_i}-a\_i.Ii​(gz​)=di,zi​​−ai​.

Em relação ao estado-base zi=0z\_i=0zi​=0:

ΔIi(gz∣g0)=Ii(gz)−Ii(g0).\\Delta I\_i(g\_z\\mid g\_{\\mathbf0}) \= I\_i(g\_z)-I\_i(g\_{\\mathbf0}).ΔIi​(gz​∣g0​)=Ii​(gz​)−Ii​(g0​).

Logo:

ΔIi(gz∣g0)={0,zi=0,di,1−di,0,zi=1.\\Delta I\_i(g\_z\\mid g\_{\\mathbf0}) \= \\begin{cases} 0,\&z\_i=0,\\\\ d\_{i,1}-d\_{i,0},\&z\_i=1. \\end{cases}ΔIi​(gz​∣g0​)={0,di,1​−di,0​,​zi​=0,zi​=1.​

Defina

λi=di,1−di,0\>0.\\lambda\_i=d\_{i,1}-d\_{i,0}\>0.λi​=di,1​−di,0​\>0.

Então:

ΔIi=λizi.\\Delta I\_i=\\lambda\_i z\_i.ΔIi​=λi​zi​.

A informação estrutural vetorial é

ΔI(gz)=(λ1z1,…,λrzr).\\Delta\\mathbf I(g\_z) \= (\\lambda\_1z\_1,\\ldots,\\lambda\_rz\_r).ΔI(gz​)=(λ1​z1​,…,λr​zr​).

## **Proposição**

A aplicação

z⟼ΔI(gz)z\\longmapsto\\Delta\\mathbf I(g\_z)z⟼ΔI(gz​)

é injetiva.

## **Demonstração**

Se

ΔI(gz)=ΔI(gw),\\Delta\\mathbf I(g\_z) \= \\Delta\\mathbf I(g\_w),ΔI(gz​)=ΔI(gw​),

então:

λizi=λiwi\\lambda\_i z\_i=\\lambda\_iw\_iλi​zi​=λi​wi​

para todo iii.

Como λi\>0\\lambda\_i\>0λi​\>0,

zi=wiz\_i=w\_izi​=wi​

para todo iii. Portanto:

z=w.z=w.z=w.

□\\square□

A versão vetorial de ΔI\\Delta IΔI é, portanto, suficiente para recuperar o bloco.

---

# **19\. Versão com homologia relativa**

A persistência em janelas recortadas exige que o decodificador conheça as posições WiW\_iWi​. Uma formulação mais intrínseca usa pares de complexos.

Para cada janela, defina sua fronteira cubical:

∂Wi.\\partial W\_i.∂Wi​.

Considere o par filtrado

(Kit(g),Kit(g)∩∂Wi).\\left( K\_i^t(g), K\_i^t(g)\\cap\\partial W\_i \\right).(Kit​(g),Kit​(g)∩∂Wi​).

A homologia relativa é

H1(Kit(g),Kit(g)∩∂Wi;F2).H\_1\\left( K\_i^t(g), K\_i^t(g)\\cap\\partial W\_i; \\mathbb F\_2 \\right).H1​(Kit​(g),Kit​(g)∩∂Wi​;F2​).

Essa construção trata a fronteira como parte fixa do contexto local. Contudo, ela exige cuidado: dependendo da escolha do subcomplexo de fronteira, a classe relativa obtida pode não coincidir com o ciclo ordinário do anel.

Por isso, para a primeira construção formal e implementação, recomendo usar:

H1(Kit(g);F2)H\_1(K\_i^t(g);\\mathbb F\_2)H1​(Kit​(g);F2​)

na janela recortada e explicitamente identificada. A versão relativa deve ser tratada como uma generalização posterior, com cálculo separado dos grupos relativos.

---

# **20\. Generalização abstrata**

O bloco 3×33\\times33×3 não é essencial.

Para cada iii, escolha complexos cubicais finitos

Ai⊂BiA\_i\\subset B\_iAi​⊂Bi​

satisfazendo:

Hk(Ai;F2)≅F2H\_k(A\_i;\\mathbb F\_2)\\cong\\mathbb F\_2Hk​(Ai​;F2​)≅F2​

para alguma dimensão kkk, e

Hk(Bi;F2)=0.H\_k(B\_i;\\mathbb F\_2)=0.Hk​(Bi​;F2​)=0.

Defina uma filtração local:

Kit(zi)={∅,t\<ai,Ai,ai≤t\<di,zi,Bi,t≥di,zi.K\_i^t(z\_i)= \\begin{cases} \\varnothing,\&t\<a\_i,\\\\ A\_i,\&a\_i\\le t\<d\_{i,z\_i},\\\\ B\_i,\&t\\ge d\_{i,z\_i}. \\end{cases}Kit​(zi​)=⎩⎨⎧​∅,Ai​,Bi​,​t\<ai​,ai​≤t\<di,zi​​,t≥di,zi​​.​

Então existe uma classe persistente

\[ai,di,zi).\[a\_i,d\_{i,z\_i}).\[ai​,di,zi​​).

Os operadores PiP\_iPi​ trocam

di,0↔di,1.d\_{i,0}\\leftrightarrow d\_{i,1}.di,0​↔di,1​.

Se os suportes das construções forem disjuntos, esses operadores podem ser combinados em uma ação de

F2r.\\mathbb F\_2^r.F2r​.

O bloco 3×33\\times33×3 corresponde ao caso:

Ai=anel de oito quadrados,A\_i=\\text{anel de oito quadrados},Ai​=anel de oito quadrados, Bi=bloco preenchido de nove quadrados,B\_i=\\text{bloco preenchido de nove quadrados},Bi​=bloco preenchido de nove quadrados, k=1.k=1.k=1.

---

# **21\. Critério de admissibilidade de uma janela**

Uma janela WiW\_iWi​ é admissível somente se satisfizer todas estas condições:

## **Condição geométrica**

Wi⊆Sθ(g0).W\_i\\subseteq S\_\\theta(g\_{\\mathbf0}).Wi​⊆Sθ​(g0​).

## **Condição de separação**

Wi∩Wj=∅(i≠j).W\_i\\cap W\_j=\\varnothing \\qquad(i\\ne j).Wi​∩Wj​=∅(i=j).

## **Condição homológica local**

H1(K(Ai);F2)≅F2H\_1(K(A\_i);\\mathbb F\_2)\\cong\\mathbb F\_2H1​(K(Ai​);F2​)≅F2​

e

H1(K(Wi);F2)=0.H\_1(K(W\_i);\\mathbb F\_2)=0.H1​(K(Wi​);F2​)=0.

## **Condição de margem**

di,0−ai\>2ε,d\_{i,0}-a\_i\>2\\varepsilon,di,0​−ai​\>2ε, δi\>2ε.\\delta\_i\>2\\varepsilon.δi​\>2ε.

## **Condição de suporte**

di,1+ε\<θ.d\_{i,1}+\\varepsilon\<\\theta.di,1​+ε\<θ.

## **Condição perceptual**

Deve ser testada experimentalmente:

dP(gz,g0)≤τP.d\_P(g\_z,g\_{\\mathbf0})\\le\\tau\_P.dP​(gz​,g0​)≤τP​.

Esta última não é consequência da topologia. Ela precisa ser validada por métricas visuais e estudos de legibilidade.

---

# **22\. Teorema principal**

## **Teorema 5\. Código persistente local com ação livre**

Sejam W1,…,WrW\_1,\\ldots,W\_rW1​,…,Wr​ blocos 3×33\\times33×3 disjuntos contidos no suporte global de um glifo g0g\_{\\mathbf0}g0​. Para cada iii, escolha valores

0≤ai\<di,0\<di,1\<θ.0\\le a\_i\<d\_{i,0}\<d\_{i,1}\<\\theta.0≤ai​\<di,0​\<di,1​\<θ.

Construa os glifos gzg\_zgz​ e os operadores PiP\_iPi​ conforme as definições anteriores.

Então:

1. cada operador é uma involução:  
    Pi2=id⁡;P\_i^2=\\operatorname{id};Pi2​=id;  
2. os operadores comutam:  
    PiPj=PjPi;P\_iP\_j=P\_jP\_i;Pi​Pj​=Pj​Pi​;  
3. os operadores definem uma ação de:  
    F2r;\\mathbb F\_2^r;F2r​;  
4. a ação é livre;

5. a órbita possui exatamente:  
    2r2^r2r  
    glifos;

6. o complexo cubical global é idêntico para todos os glifos;

7. todos os grupos de homologia global são preservados;

8. a janela WiW\_iWi​ contém exatamente uma classe local H1H\_1H1​ com intervalo:  
    \[ai,di,zi);\[a\_i,d\_{i,z\_i});\[ai​,di,zi​​);  
9. o vetor de intervalos persistentes determina unicamente zzz;

10. sob ruído uniforme limitado por ε\\varepsilonε, a decodificação é garantida se:  
     2ε\<δmin⁡2\\varepsilon\<\\delta\_{\\min}2ε\<δmin​  
     e os intervalos permanecerem afastados da diagonal e do limiar global.

---

# **23\. O que foi provado e o que permanece aberto**

## **Provado no modelo discreto**

* existência da ação de F2r\\mathbb F\_2^rF2r​;  
* involutividade;  
* comutatividade;  
* liberdade da ação;  
* cardinalidade 2r2^r2r;  
* preservação exata do suporte global;  
* preservação exata da homologia global;  
* existência dos intervalos persistentes locais;  
* injetividade da assinatura persistente;  
* condição suficiente de robustez em norma L∞L\_\\inftyL∞​.

## **Ainda não provado**

* invisibilidade para observadores humanos;  
* resistência a JPEG, impressão ou câmera;  
* manutenção dos pixels centrais após reamostragem;  
* indetectabilidade esteganalítica;  
* existência de rrr janelas em qualquer caractere;  
* segurança criptográfica do sistema completo;  
* vantagem prática sobre perturbações geométricas comuns.

---

# **24\. Conclusão**

A construção rigorosa é:

Pi(gz)=gz+ei\\boxed{ P\_i(g\_z)=g\_{z+e\_i} }Pi​(gz​)=gz+ei​​​

e

x⋅gz=gx+z.\\boxed{ x\\cdot g\_z=g\_{x+z}. }x⋅gz​=gx+z​.​

Os bits são codificados por:

zi⟷\[ai,di,zi).\\boxed{ z\_i \\longleftrightarrow \[a\_i,d\_{i,z\_i}). }zi​⟷\[ai​,di,zi​​).​

A homologia global permanece constante porque:

Kθ(gz)=Kθ(g0).\\boxed{ K\_\\theta(g\_z)=K\_\\theta(g\_{\\mathbf0}). }Kθ​(gz​)=Kθ​(g0​).​

A topologia final do caractere não muda. O que muda é sua evolução topológica local durante a filtração:

H1:0⟶F2⟶0.\\boxed{ H\_1: 0 \\longrightarrow \\mathbb F\_2 \\longrightarrow 0\. }H1​:0⟶F2​⟶0.​

O instante da segunda transição contém o bit. Essa é uma construção genuinamente algébrico-topológica: o bloco pertence a F2r\\mathbb F\_2^rF2r​, os operadores formam uma ação livre, e a representação observável do bloco é dada por eventos locais de homologia persistente.

