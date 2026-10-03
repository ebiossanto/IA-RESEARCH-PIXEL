## **1\. Estado da arte e restrições que a proposta deve respeitar**

O FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard define o ML-KEM, cuja segurança está relacionada à dificuldade computacional de Module-LWE. O padrão contém os conjuntos de parâmetros ML-KEM-512, ML-KEM-768 e ML-KEM-1024 e afirma que ML-KEM é atualmente considerado seguro mesmo contra adversários quânticos. [\[csrc.nist.gov\]](https://csrc.nist.gov/pubs/fips/203/final), [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf)

A combinação “reticulados \+ ações de grupos” já possui antecedentes. O trabalho Properties of Lattice Isomorphism as a Cryptographic Group Action formalizou o problema de isomorfismo de reticulados como ação de grupo, mas mostrou que essa ação não possui certas propriedades de imprevisibilidade e pseudorrandomicidade desejáveis. [\[eprint.iacr.org\]](https://eprint.iacr.org/2023/1093), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/978-3-031-62743-9_6.pdf?pdf=inline%20link)

Há ainda um alerta mais forte: reutilizar o mesmo segredo na ação de isomorfismos de reticulados pode comprometer propriedades de segurança com poucas instâncias relacionadas. [\[cic.iacr.org\]](https://cic.iacr.org/p/2/2/9)

Também não devemos basear segurança exclusivamente em grupos de tranças. Há algoritmos de formas normais, ataques por comprimento, representações lineares e ataques ao problema de conjugação. Uma implementação prática chegou a quebrar uma parametrização típica do protocolo Ko-Lee sem precisar resolver diretamente o problema de conjugação originalmente alegado. [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/0711.3941), [\[arxiv.org\]](https://arxiv.org/abs/0711.3941) [\[shpilrain....y.cuny.edu\]](https://shpilrain.ccny.cuny.edu/kl_attack.pdf)

Portanto, a nova construção obedecerá a quatro princípios:

1. **Module-LWE será a fonte primária de confidencialidade.**  
2. **A topologia não será tratada como “magia criptográfica”.**  
3. **A decomposição de difeomorfismos não será assumida difícil sem evidência.**  
4. **A quantidade ΔI\\Delta IΔI será definida por entropia ou divergência estatística, não por uma descrição intuitiva de complexidade.**

---

# **2\. Um primeiro resultado negativo necessário**

Antes de apresentar a construção, é importante demonstrar por que a versão mais simples da ideia não funciona.

## **Proposição 1: deformação pública não aumenta a segurança**

Seja XXX o espaço de mensagens ou pontos de uma rede e seja

F:X→XF:X\\rightarrow XF:X→X

uma bijeção eficientemente computável, cuja inversa também seja pública e eficientemente computável.

Considere um criptossistema Π\\PiΠ com cifragem

c=Enc⁡pk(m;r).c=\\operatorname{Enc}\_{pk}(m;r).c=Encpk​(m;r).

Defina o sistema deformado:

Enc⁡pkF(m;r)=F(Enc⁡pk(m;r)).\\operatorname{Enc}^{F}\_{pk}(m;r) \= F\\bigl(\\operatorname{Enc}\_{pk}(m;r)\\bigr).EncpkF​(m;r)=F(Encpk​(m;r)).

Então ΠF\\Pi^FΠF e Π\\PiΠ possuem a mesma segurança indistinguível, a menos da complexidade de avaliar FFF ou F−1F^{-1}F−1.

### **Prova**

Dado um adversário AF\\mathcal A\_FAF​ contra ΠF\\Pi^FΠF, construímos um adversário A\\mathcal AA contra Π\\PiΠ.

Quando A\\mathcal AA recebe um desafio c⋆c^\\starc⋆, calcula

cF⋆=F(c⋆)c\_F^\\star=F(c^\\star)cF⋆​=F(c⋆)

e entrega cF⋆c\_F^\\starcF⋆​ a AF\\mathcal A\_FAF​.

A distribuição é exatamente a distribuição de um desafio em ΠF\\Pi^FΠF. Logo,

Adv⁡ΠA=Adv⁡ΠFAF.\\operatorname{Adv}\_{\\Pi}^{\\mathcal A} \= \\operatorname{Adv}\_{\\Pi^F}^{\\mathcal A\_F}.AdvΠA​=AdvΠFAF​​.

Portanto, uma deformação pública e reversível é apenas uma mudança de representação. □\\square□

## **Consequência**

“Dobrar”, “curvar” ou “deformar” publicamente um reticulado não acrescenta segurança. Para produzir algo novo, a deformação precisa cumprir uma função criptográfica verificável, como:

* evolução secreta de estado;  
* vinculação de contexto;  
* separação entre sessões;  
* autenticação estrutural;  
* redução comprovável de vazamento;  
* resistência a ataques de reordenação ou repetição.

---

# **3\. Outro obstáculo: homotopia do toro é essencialmente linear**

Reticulados euclidianos sugerem naturalmente o toro

Tn=Rn/Zn.\\mathbb T^n=\\mathbb R^n/\\mathbb Z^n.Tn=Rn/Zn.

Porém,

π1(Tn)≅Zn.\\pi\_1(\\mathbb T^n)\\cong\\mathbb Z^n.π1​(Tn)≅Zn.

Uma classe de homotopia de laços no toro é determinada por seu vetor de números de enrolamento:

\[γ\]⟷(w1,…,wn)∈Zn.\[\\gamma\]\\longleftrightarrow (w\_1,\\ldots,w\_n)\\in\\mathbb Z^n.\[γ\]⟷(w1​,…,wn​)∈Zn.

Um difeomorfismo

f:Tn→Tnf:\\mathbb T^n\\rightarrow\\mathbb T^nf:Tn→Tn

induz um automorfismo

f∗:π1(Tn)→π1(Tn),f\_\*:\\pi\_1(\\mathbb T^n)\\rightarrow \\pi\_1(\\mathbb T^n),f∗​:π1​(Tn)→π1​(Tn),

representado por uma matriz em

GL(n,Z).GL(n,\\mathbb Z).GL(n,Z).

## **Veredicto**

Se usarmos apenas o toro, “mensagens como classes de homotopia” se reduzem a vetores inteiros transformados linearmente. Isso não fornece por si só uma nova hipótese difícil.

Esse resultado corta um caminho aparentemente sofisticado, mas matematicamente trivializável.

---

# **4\. A nova proposta: ΔH-KEM**

## **4.1 Nome**

**ΔH-KEM: Key Encapsulation with Homotopy Transport and Structural Information Budget**

Em português:

> Encapsulamento de chaves com transporte homotópico e orçamento de informação estrutural.

## **4.2 Ideia central**

A arquitetura possui duas camadas rigorosamente separadas:

### **Camada de segurança comprovável**

Um KEM baseado em Module-LWE, inicialmente ML-KEM.

### **Camada topológica dinâmica**

Uma máquina de estados secreta construída sobre um complexo celular finito, na qual cada mensagem válida determina uma classe de caminho.

A topologia não substitui Module-LWE. Ela fornece:

* vinculação da cifra ao histórico da sessão;  
* autenticação da ordem das mensagens;  
* separação entre contextos;  
* detecção de rollback;  
* evolução unilateral de estado;  
* possibilidade de apagamento criptográfico dos estados antigos;  
* uma medida quantitativa ΔI\\Delta IΔI do vazamento estrutural.

---

# **5\. Espaço topológico de mensagens**

Seja KKK um complexo celular finito e conexo, com:

* conjunto de vértices VVV;  
* conjunto de arestas orientadas EEE;  
* conjunto de faces FFF;  
* vértice-base v0v\_0v0​.

Cada símbolo de mensagem será representado não por um ponto, mas por uma classe de caminhos:

m⟼\[γm\].m\\longmapsto\[\\gamma\_m\].m⟼\[γm​\].

Escolhemos inicialmente uma superfície orientável com gênero g≥2g\\geq 2g≥2. Seu grupo fundamental possui apresentação:

π1(Σg)=⟨a1,b1,…,ag,bg  |  ∏i=1g\[ai,bi\]=1⟩.\\pi\_1(\\Sigma\_g) \= \\left\\langle a\_1,b\_1,\\ldots,a\_g,b\_g \\;\\middle|\\; \\prod\_{i=1}^{g}\[a\_i,b\_i\]=1 \\right\\rangle.π1​(Σg​)=⟨a1​,b1​,…,ag​,bg​​i=1∏g​\[ai​,bi​\]=1⟩.

Aqui,

\[ai,bi\]=aibiai−1bi−1.\[a\_i,b\_i\]=a\_i b\_i a\_i^{-1}b\_i^{-1}.\[ai​,bi​\]=ai​bi​ai−1​bi−1​.

Diferentemente do toro, para g≥2g\\geq2g≥2 esse grupo é não abeliano.

## **Codificação**

Escolha um código injetivo:

Code⁡:{0,1}ℓ→C⊆π1(Σg).\\operatorname{Code}: \\{0,1\\}^{\\ell} \\rightarrow \\mathcal C\\subseteq\\pi\_1(\\Sigma\_g).Code:{0,1}ℓ→C⊆π1​(Σg​).

Para cada bloco m∈{0,1}ℓm\\in\\{0,1\\}^{\\ell}m∈{0,1}ℓ,

wm=Code⁡(m)w\_m=\\operatorname{Code}(m)wm​=Code(m)

é uma palavra reduzida nos geradores.

Exigimos:

1. palavras distintas representam elementos distintos;  
2. todas as palavras possuem comprimento limitado;  
3. há redundância suficiente para detectar alterações;  
4. a decodificação é determinística.

A condição 1 precisa ser verificada por uma forma normal ou procedimento de redução apropriado. Ela não pode ser presumida apenas porque as palavras escritas são diferentes.

---

# **6\. Transporte dinâmico**

Seja G\\mathcal GG um conjunto finito de automorfismos combinatórios de KKK, ou de mapas celulares que preservem a estrutura necessária.

A chave de sessão KsK\_sKs​, obtida por ML-KEM, alimenta uma função pseudoaleatória:

PRF⁡Ks.\\operatorname{PRF}\_{K\_s}.PRFKs​​.

Para cada contador de sessão jjj, calculamos:

zj=PRF⁡Ks("delta-H"∥ctx⁡∥j∥hj−1).z\_j \= \\operatorname{PRF}\_{K\_s} \\bigl( \\texttt{"delta-H"}\\parallel \\operatorname{ctx}\\parallel j\\parallel h\_{j-1} \\bigr).zj​=PRFKs​​("delta-H"∥ctx∥j∥hj−1​).

O valor zjz\_jzj​ seleciona uma transformação:

ϕj=Select⁡(zj)∈G.\\phi\_j=\\operatorname{Select}(z\_j)\\in\\mathcal G.ϕj​=Select(zj​)∈G.

O transporte acumulado é:

Φj=ϕj∘ϕj−1∘⋯∘ϕ1.\\Phi\_j \= \\phi\_j\\circ\\phi\_{j-1}\\circ\\cdots\\circ\\phi\_1.Φj​=ϕj​∘ϕj−1​∘⋯∘ϕ1​.

A representação topológica da mensagem no instante jjj é:

Wj=(Φj)∗(wmj).W\_j=(\\Phi\_j)\_\*(w\_{m\_j}).Wj​=(Φj​)∗​(wmj​​).

Aqui (Φj)∗(\\Phi\_j)\_\*(Φj​)∗​ é a ação induzida sobre o grupo fundamental ou sobre a estrutura combinatória adotada.

## **Ponto importante**

O destinatário não tenta resolver um problema de decomposição arbitrário. Ele deriva as mesmas transformações a partir de KsK\_sKs​, do contexto e do histórico autenticado.

Isso evita depender da hipótese não demonstrada:

“decompor um difeomorfismo eˊ difıˊcil”.\\text{“decompor um difeomorfismo é difícil”.}“decompor um difeomorfismo eˊ difıˊcil”.

---

# **7\. Construção criptográfica**

## **7.1 Geração de chaves**

Execute o algoritmo de geração de chaves do KEM:

(pk,sk)←KEM.KeyGen⁡(1λ).(pk,sk)\\leftarrow\\operatorname{KEM.KeyGen}(1^\\lambda).(pk,sk)←KEM.KeyGen(1λ).

A chave pública é pkpkpk; a chave secreta é sksksk.

## **7.2 Encapsulamento**

O remetente executa:

(ckem,Ks)←KEM.Encaps⁡(pk).(c\_{\\mathrm{kem}},K\_s) \\leftarrow \\operatorname{KEM.Encaps}(pk).(ckem​,Ks​)←KEM.Encaps(pk).

De KsK\_sKs​, deriva chaves independentes:

(Kenc,Ktop,Kstate)=KDF⁡(Ks∥ckem∥ctx⁡).(K\_{\\mathrm{enc}},K\_{\\mathrm{top}},K\_{\\mathrm{state}}) \= \\operatorname{KDF} \\bigl( K\_s\\parallel c\_{\\mathrm{kem}}\\parallel\\operatorname{ctx} \\bigr).(Kenc​,Ktop​,Kstate​)=KDF(Ks​∥ckem​∥ctx).

Essa separação de domínios é necessária para que a mesma sequência de bits não seja reutilizada em funções criptográficas diferentes.

## **7.3 Estado inicial**

Defina:

h0=H("initial-state"∥ckem∥ctx⁡).h\_0= H( \\texttt{"initial-state"} \\parallel c\_{\\mathrm{kem}} \\parallel\\operatorname{ctx} ).h0​=H("initial-state"∥ckem​∥ctx).

## **7.4 Processamento do bloco jjj**

Para uma mensagem mjm\_jmj​:

1. Codifique:

wj=Code⁡(mj).w\_j=\\operatorname{Code}(m\_j).wj​=Code(mj​).

1. Derive a transformação:

ϕj=Select⁡(PRF⁡Ktop(j∥hj−1∥ctx⁡)).\\phi\_j \= \\operatorname{Select} \\left( \\operatorname{PRF}\_{K\_{\\mathrm{top}}} (j\\parallel h\_{j-1}\\parallel\\operatorname{ctx}) \\right).ϕj​=Select(PRFKtop​​(j∥hj−1​∥ctx)).

1. Atualize:

Φj=ϕj∘Φj−1.\\Phi\_j=\\phi\_j\\circ\\Phi\_{j-1}.Φj​=ϕj​∘Φj−1​.

1. Transporte o código:

w\~j=(Φj)∗(wj).\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j).wj​=(Φj​)∗​(wj​).

1. Serialize canonicamente:

xj=Serialize⁡(w\~j).x\_j=\\operatorname{Serialize}(\\widetilde w\_j).xj​=Serialize(wj​).

1. Cifre e autentique:

cj=AEAD.Enc⁡Kenc,j(xj;AD⁡j),c\_j= \\operatorname{AEAD.Enc}\_{K\_{\\mathrm{enc},j}} \\left( x\_j; \\operatorname{AD}\_j \\right),cj​=AEAD.EncKenc,j​​(xj​;ADj​),

onde

AD⁡j=ckem∥ctx⁡∥j∥hj−1.\\operatorname{AD}\_j= c\_{\\mathrm{kem}} \\parallel\\operatorname{ctx} \\parallel j \\parallel h\_{j-1}.ADj​=ckem​∥ctx∥j∥hj−1​.

1. Atualize o histórico:

hj=H(hj−1∥j∥cj).h\_j= H(h\_{j-1}\\parallel j\\parallel c\_j).hj​=H(hj−1​∥j∥cj​).

O ciphertext completo é:

C=(ckem,c1,…,ct).C= (c\_{\\mathrm{kem}},c\_1,\\ldots,c\_t).C=(ckem​,c1​,…,ct​).

---

# **8\. Decapsulamento e recuperação**

O receptor calcula:

Ks=KEM.Decaps⁡(sk,ckem).K\_s= \\operatorname{KEM.Decaps}(sk,c\_{\\mathrm{kem}}).Ks​=KEM.Decaps(sk,ckem​).

Em seguida, deriva as mesmas chaves, transformações e estados.

Para cada jjj:

1. verifica e decifra cjc\_jcj​;  
2. recupera xjx\_jxj​;  
3. desserializa w\~j\\widetilde w\_jwj​;  
4. calcula

wj=(Φj−1)∗(w\~j);w\_j=(\\Phi\_j^{-1})\_\*(\\widetilde w\_j);wj​=(Φj−1​)∗​(wj​);

1. aplica

mj=Decode⁡(wj);m\_j=\\operatorname{Decode}(w\_j);mj​=Decode(wj​);

1. rejeita se a palavra não pertencer ao conjunto válido C\\mathcal CC.

---

# **9\. Teorema de correção**

## **Teorema 1**

Suponha que:

1. o KEM decapsule corretamente;  
2. a AEAD seja correta;  
3. cada ϕj\\phi\_jϕj​ seja invertível;  
4. Decode⁡(Code⁡(m))=m\\operatorname{Decode}(\\operatorname{Code}(m))=mDecode(Code(m))=m;  
5. a serialização seja injetiva sobre os códigos utilizados.

Então o ΔH-KEM recupera corretamente cada mensagem.

## **Prova**

Na cifragem,

w\~j=(Φj)∗(wj).\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j).wj​=(Φj​)∗​(wj​).

Após a decifragem autenticada, o receptor recupera exatamente w\~j\\widetilde w\_jwj​. Como Φj\\Phi\_jΦj​ é invertível,

(Φj−1)∗(w\~j)=(Φj−1)∗(Φj)∗(wj)=wj.(\\Phi\_j^{-1})\_\*(\\widetilde w\_j) \= (\\Phi\_j^{-1})\_\*(\\Phi\_j)\_\*(w\_j) \= w\_j.(Φj−1​)∗​(wj​)=(Φj−1​)∗​(Φj​)∗​(wj​)=wj​.

Portanto,

Decode⁡((Φj−1)∗(w\~j))=Decode⁡(wj)=mj.\\operatorname{Decode} \\left( (\\Phi\_j^{-1})\_\*(\\widetilde w\_j) \\right) \= \\operatorname{Decode}(w\_j) \= m\_j.Decode((Φj−1​)∗​(wj​))=Decode(wj​)=mj​.

Logo a recuperação é correta. □\\square□

---

# **10\. Informação estrutural ΔI\\Delta IΔI**

O conceito precisa medir algo observável e testável.

Seja:

* SjS\_jSj​: estado topológico secreto na etapa jjj;  
* VjV\_jVj​: visão completa do adversário até essa etapa;  
* MjM\_jMj​: mensagem ou classe homotópica;  
* CjC\_jCj​: ciphertext observado.

## **10.1 Vazamento estrutural por informação mútua**

Definimos:

Lj=I(Sj;Vj),L\_j \= I(S\_j;V\_j),Lj​=I(Sj​;Vj​),

onde I(X;Y)I(X;Y)I(X;Y) é a informação mútua.

Se SjS\_jSj​ for independente da visão adversarial, então

Lj=0.L\_j=0.Lj​=0.

Quanto maior LjL\_jLj​, mais informação sobre a estrutura secreta foi revelada.

## **10.2 Ganho ou perda estrutural**

Definimos:

ΔIj=H(Sj∣Vj−1)−H(Sj∣Vj).\\Delta I\_j \= H(S\_j\\mid V\_{j-1}) \- H(S\_j\\mid V\_j).ΔIj​=H(Sj​∣Vj−1​)−H(Sj​∣Vj​).

Como condicionar por observações adicionais não aumenta a entropia condicional em média,

ΔIj≥0.\\Delta I\_j\\geq 0.ΔIj​≥0.

Equivalentemente,

ΔIj=I(Sj;Cj∣Vj−1).\\Delta I\_j \= I(S\_j;C\_j\\mid V\_{j-1}).ΔIj​=I(Sj​;Cj​∣Vj−1​).

Essa igualdade segue diretamente da definição de informação mútua condicional:

I(X;Y∣Z)=H(X∣Z)−H(X∣Y,Z).I(X;Y\\mid Z) \= H(X\\mid Z)-H(X\\mid Y,Z).I(X;Y∣Z)=H(X∣Z)−H(X∣Y,Z).

Portanto, ΔIj\\Delta I\_jΔIj​ é exatamente o vazamento incremental introduzido pelo ciphertext CjC\_jCj​.

Essa é uma interpretação rigorosa do “Gap de Informação Estrutural”.

## **10.3 Versão operacional com min-entropia**

Para ataques de adivinhação, é mais apropriado usar:

H∞(S∣V)=−log⁡2(Ev\[max⁡sPr⁡\[S=s∣V=v\]\]).H\_\\infty(S\\mid V) \= \-\\log\_2 \\left( \\mathbb E\_v \\left\[ \\max\_s \\Pr\[S=s\\mid V=v\] \\right\] \\right).H∞​(S∣V)=−log2​(Ev​\[smax​Pr\[S=s∣V=v\]\]).

Definimos:

ΔIj(∞)=H∞(Sj∣Vj−1)−H∞(Sj∣Vj).\\Delta I\_j^{(\\infty)} \= H\_\\infty(S\_j\\mid V\_{j-1}) \- H\_\\infty(S\_j\\mid V\_j).ΔIj(∞)​=H∞​(Sj​∣Vj−1​)−H∞​(Sj​∣Vj​).

O sucesso ótimo de um adversário que tenta adivinhar SjS\_jSj​ é:

Pguess(Sj∣Vj)=2−H∞(Sj∣Vj).P\_{\\mathrm{guess}}(S\_j\\mid V\_j) \= 2^{-H\_\\infty(S\_j\\mid V\_j)}.Pguess​(Sj​∣Vj​)=2−H∞​(Sj​∣Vj​).

Logo, a min-entropia possui interpretação operacional direta.

---

# **11\. Gap estrutural de órbita**

Há uma segunda medida, específica da ação topológica.

Seja GGG um grupo finito agindo sobre um conjunto de representações X\\mathcal XX. Para x∈Xx\\in\\mathcal Xx∈X, defina a órbita:

Orb⁡(x)={g⋅x:g∈G}.\\operatorname{Orb}(x) \= \\{g\\cdot x:g\\in G\\}.Orb(x)={g⋅x:g∈G}.

E o estabilizador:

Stab⁡(x)={g∈G:g⋅x=x}.\\operatorname{Stab}(x) \= \\{g\\in G:g\\cdot x=x\\}.Stab(x)={g∈G:g⋅x=x}.

Pelo teorema órbita-estabilizador:

∣Orb⁡(x)∣=∣G∣∣Stab⁡(x)∣.|\\operatorname{Orb}(x)| \= \\frac{|G|}{|\\operatorname{Stab}(x)|}.∣Orb(x)∣=∣Stab(x)∣∣G∣​.

Definimos o gap de órbita:

ΔIorb(x)=log⁡2∣Orb⁡(x)∣=log⁡2∣G∣−log⁡2∣Stab⁡(x)∣.\\Delta I\_{\\mathrm{orb}}(x) \= \\log\_2|\\operatorname{Orb}(x)| \= \\log\_2|G| \- \\log\_2|\\operatorname{Stab}(x)|.ΔIorb​(x)=log2​∣Orb(x)∣=log2​∣G∣−log2​∣Stab(x)∣.

## **Interpretação**

* órbita pequena significa pouca diversidade estrutural;  
* estabilizador grande significa muitas chaves produzindo a mesma representação;  
* órbita grande significa maior número de representações transportadas possíveis.

Entretanto, isso **não equivale automaticamente a bits de segurança**. É apenas uma medida combinatória. Para convertê-la em segurança, é necessário demonstrar que os elementos da órbita são computacionalmente indistinguíveis ou suficientemente próximos de uma distribuição desejada.

---

# **12\. Segurança por redução híbrida**

## **Teorema 2: confidencialidade condicional**

Considere uma versão do ΔH-KEM em que:

1. o KEM é IND-CCA seguro;  
2. a KDF é modelada por uma construção adequada para derivação de chaves;  
3. a PRF é segura;  
4. a AEAD fornece confidencialidade e integridade para nonces não reutilizados;  
5. os comprimentos serializados são ocultados ou independentes da mensagem.

Então a vantagem de um adversário contra a confidencialidade do sistema pode ser limitada por uma soma da forma:

Adv⁡ΔHconf(A)≤Adv⁡KEMIND-CCA+Adv⁡PRF+Adv⁡AEAD+εlen+εenc.\\operatorname{Adv}\_{\\Delta H}^{\\mathrm{conf}}(\\mathcal A) \\leq \\operatorname{Adv}\_{\\mathrm{KEM}}^{\\mathrm{IND\\text{-}CCA}} \+ \\operatorname{Adv}\_{\\mathrm{PRF}} \+ \\operatorname{Adv}\_{\\mathrm{AEAD}} \+ \\varepsilon\_{\\mathrm{len}} \+ \\varepsilon\_{\\mathrm{enc}}.AdvΔHconf​(A)≤AdvKEMIND-CCA​+AdvPRF​+AdvAEAD​+εlen​+εenc​.

Aqui:

* εlen\\varepsilon\_{\\mathrm{len}}εlen​ mede o vazamento de comprimento;  
* εenc\\varepsilon\_{\\mathrm{enc}}εenc​ cobre colisões ou ambiguidades na codificação.

## **Esboço rigoroso por jogos**

### **Jogo G0G\_0G0​**

É o ataque real.

### **Jogo G1G\_1G1​**

Substituímos o segredo produzido pelo KEM por um segredo uniforme.

A diferença entre G0G\_0G0​ e G1G\_1G1​ é limitada pela segurança IND-CCA do KEM.

### **Jogo G2G\_2G2​**

Substituímos as saídas da PRF por funções verdadeiramente aleatórias.

A diferença é limitada por:

Adv⁡PRF.\\operatorname{Adv}\_{\\mathrm{PRF}}.AdvPRF​.

### **Jogo G3G\_3G3​**

Substituímos as cifras AEAD da codificação transportada por cifras de strings neutras de mesmo comprimento.

A diferença é limitada pela segurança da AEAD, desde que nonces e chaves derivadas sejam usados corretamente.

### **Jogo final**

A visão adversarial não depende do bit de desafio, exceto por comprimento, colisões de codificação ou metadados explicitamente expostos.

Logo:

Adv⁡(Gfinal)≤εlen+εenc.\\operatorname{Adv}(G\_{\\mathrm{final}}) \\leq \\varepsilon\_{\\mathrm{len}}+\\varepsilon\_{\\mathrm{enc}}.Adv(Gfinal​)≤εlen​+εenc​.

Somando as diferenças entre jogos, obtemos o limite proposto. □\\square□

## **Limitação honesta**

Esse teorema não prova que a topologia aumenta a confidencialidade de ML-KEM. Ele prova algo mais defensável:

> a camada topológica pode ser acrescentada sem destruir a confidencialidade, desde que seja implementada sob proteção criptográfica e que os vazamentos de representação sejam controlados.

---

# **13\. Onde a topologia realmente agrega valor**

A parte potencialmente nova não é “usar uma superfície para esconder bits”. É vincular uma sequência criptográfica a uma caminhada em um espaço de estados topológico.

## **13.1 Integridade da trajetória**

O estado na etapa jjj depende de:

hj−1,j,ctx⁡.h\_{j-1},\\quad j,\\quad \\operatorname{ctx}.hj−1​,j,ctx.

Assim:

* remover um bloco altera os estados seguintes;  
* trocar dois blocos impede a reconstrução;  
* inserir um bloco falso quebra a verificação;  
* reproduzir um bloco em outra sessão produz contexto diferente.

## **13.2 Não equivalência de histórico**

Duas sessões podem conter as mesmas mensagens, mas seguir trajetórias diferentes:

Φj(1)≠Φj(2).\\Phi\_j^{(1)}\\neq\\Phi\_j^{(2)}.Φj(1)​=Φj(2)​.

A mensagem é vinculada não apenas ao conteúdo, mas ao caminho criptográfico que levou até ela.

## **13.3 Apagamento progressivo**

Podemos atualizar:

Kj+1=H(Kj∥hj)K\_{j+1}=H(K\_j\\parallel h\_j)Kj+1​=H(Kj​∥hj​)

e apagar KjK\_jKj​.

Se o apagamento for efetivo, a exposição de Kj+1K\_{j+1}Kj+1​ não fornece automaticamente KjK\_jKj​, assumindo a propriedade unidirecional necessária do mecanismo de atualização.

Isso cria uma forma de evolução de estado. Uma afirmação completa de forward secrecy ainda exigiria modelo próprio, porque comprometer a chave secreta estática do KEM pode afetar sessões registradas, dependendo do protocolo de estabelecimento utilizado.

## **13.4 Autenticação semântica de contexto**

A mesma mensagem em contextos diferentes satisfaz:

Encode⁡ctx⁡1(m)≠Encode⁡ctx⁡2(m)\\operatorname{Encode}\_{\\operatorname{ctx}\_1}(m) \\neq \\operatorname{Encode}\_{\\operatorname{ctx}\_2}(m)Encodectx1​​(m)=Encodectx2​​(m)

com alta probabilidade, pois o transporte depende de ctx⁡\\operatorname{ctx}ctx.

Isso pode ser útil em:

* documentos versionados;  
* registros médicos encadeados;  
* trilhas de auditoria;  
* comandos industriais sequenciais;  
* protocolos que não admitem reordenação.

---

# **14\. Deformações geométricas seguras**

Usar difeomorfismos contínuos arbitrários cria problemas:

* precisão numérica;  
* inversão instável;  
* serialização não canônica;  
* possíveis canais laterais;  
* dificuldade de definir igualdade exata.

Por isso, a implementação deve usar versões discretizadas:

ϕ:K→K,\\phi:K\\rightarrow K,ϕ:K→K,

onde KKK é um complexo celular finito.

Uma transformação pode ser representada por:

* permutação de vértices;  
* permutação orientada de arestas;  
* ação compatível nas faces;  
* matriz inteira esparsa sobre cadeias;  
* automorfismo explicitamente invertível.

## **Condição de cadeia**

Com operadores de bordo

∂k:Ck(K)→Ck−1(K),\\partial\_k:C\_k(K)\\rightarrow C\_{k-1}(K),∂k​:Ck​(K)→Ck−1​(K),

uma transformação celular válida deve satisfazer:

∂kΦk=Φk−1∂k.\\partial\_k\\Phi\_k \= \\Phi\_{k-1}\\partial\_k.∂k​Φk​=Φk−1​∂k​.

Essa identidade garante que ciclos são enviados a ciclos e bordos são enviados a bordos.

Consequentemente, Φ\\PhiΦ induz mapas bem definidos em homologia:

Φ∗:Hk(K)→Hk(K).\\Phi\_\*:H\_k(K)\\rightarrow H\_k(K).Φ∗​:Hk​(K)→Hk​(K).

Essa verificação é exata e pode ser executada por álgebra linear modular ou inteira.

---

# **15\. Uma inovação adicional: síndrome homológica autenticada**

Podemos associar a cada código transportado uma síndrome:

σj=B \[w\~j\](modp),\\sigma\_j \= B\\,\[\\widetilde w\_j\] \\pmod p,σj​=B\[wj​\](modp),

onde:

* \[w\~j\]\[\\widetilde w\_j\]\[wj​\] é uma representação vetorial do ciclo;  
* BBB é uma matriz derivada da chave;  
* ppp é primo.

A síndrome é incluída dentro da cifra autenticada.

Na decifragem, o receptor verifica:

σj=?B \[w\~j\](modp).\\sigma\_j \\stackrel{?}{=} B\\,\[\\widetilde w\_j\]\\pmod p.σj​=?B\[wj​\](modp).

Existem então três níveis de verificação:

1. tag da AEAD;  
2. validade combinatória da palavra;  
3. consistência homológica da trajetória.

A terceira camada não substitui a AEAD. Ela funciona como invariante de consistência e pode ajudar a detectar defeitos de implementação, corrupção de estado ou falhas internas distintas de uma falsificação válida.

---

# **16\. Decomposição topológica como problema experimental**

Ainda é possível estudar a ideia inicialmente desejada de “segurança pela decomposição”, mas não devemos usá-la na versão de produção.

Defina o problema:

## **Problema de recuperação de transporte oculto**

Dados:

* um complexo KKK;  
* geradores S={ϕ1,…,ϕr}\\mathcal S=\\{\\phi\_1,\\ldots,\\phi\_r\\}S={ϕ1​,…,ϕr​};  
* uma representação inicial xxx;  
* uma representação final yyy;  
* a promessa de que

y=(ϕit∘⋯∘ϕi1)(x),y=(\\phi\_{i\_t}\\circ\\cdots\\circ\\phi\_{i\_1})(x),y=(ϕit​​∘⋯∘ϕi1​​)(x),

recuperar uma sequência válida

(i1,…,it).(i\_1,\\ldots,i\_t).(i1​,…,it​).

A pesquisa deveria estudar:

1. complexidade do problema de decisão;  
2. complexidade do problema de busca;  
3. existência de formas normais;  
4. ataques meet-in-the-middle;  
5. ataques por invariantes;  
6. ataques por linearização;  
7. redução a problemas de código, conjugação ou isomorfismo;  
8. comportamento quântico.

## **Advertência**

Mesmo que recuperar a sequência exata seja difícil, talvez seja fácil recuperar:

* uma sequência equivalente;  
* a ação final;  
* a mensagem;  
* um invariante suficiente para quebrar o protocolo.

Esse foi um dos problemas históricos das construções baseadas em grupos: o atacante não precisa necessariamente resolver o problema originalmente anunciado. A criptografia baseada em tranças fornece exemplos dessa diferença entre “resolver o problema matemático” e “quebrar o protocolo”. [\[ar5iv.labs.arxiv.org\]](https://ar5iv.labs.arxiv.org/html/0711.3941), [\[shpilrain....y.cuny.edu\]](https://shpilrain.ccny.cuny.edu/kl_attack.pdf)

---

# **17\. O que é novo e o que não é**

## **Componentes conhecidos**

* ML-KEM e Module-LWE;  
* KDF, PRF e AEAD;  
* grupos fundamentais;  
* ações induzidas por mapas;  
* complexos celulares;  
* homologia;  
* evolução de chaves por hash;  
* ações de grupos em objetos criptográficos.

Além disso, já existe pesquisa recente sobre estruturas geométricas mais gerais para criptografia homomórfica baseada em reticulados, inclusive considerando o problema de isomorfismo de reticulados.

