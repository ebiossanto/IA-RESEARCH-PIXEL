sugestão permite transformar a topologia de simples “esconderijo” em uma **camada algébrica com alçapão**. A ideia mais criativa e coerente é representar o texto cifrado não diretamente por bits topológicos, mas por um ponto ruidoso de uma estrutura algébrica que somente o receptor, conhecendo uma base secreta, consegue decompor eficientemente.

Uma função alçapão tem três propriedades conceituais: é fácil de calcular, difícil de inverter sem uma informação secreta e fácil de inverter quando essa informação está disponível. A construção abaixo é uma proposta conceitual e não deve ser considerada segura até receber redução formal e criptoanálise independente. [\[en.wikipedia.org\]](https://en.wikipedia.org/wiki/Trapdoor_function), [\[ocw.mit.edu\]](https://ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/e79fd2bebd746f0261d6886ecd9f4848_MIT6_045JS11_lec18.pdf)

# **1\. Nova ideia: Cifra Topológica de Síndromes Persistentes**

Proponho chamar o núcleo de:

Cifra Topoloˊgica de Sıˊndromes Persistentes\\boxed{\\text{Cifra Topológica de Síndromes Persistentes}}Cifra Topoloˊgica de Sıˊndromes Persistentes​

ou:

Persistent Topological Syndrome Cipher\\boxed{\\textit{Persistent Topological Syndrome Cipher}}Persistent Topological Syndrome Cipher​

A arquitetura teria quatro espaços diferentes:

mensagens→palavras algeˊbricas→assinaturas persistentes→glifos.\\text{mensagens} \\rightarrow \\text{palavras algébricas} \\rightarrow \\text{assinaturas persistentes} \\rightarrow \\text{glifos}.mensagens→palavras algeˊbricas→assinaturas persistentes→glifos.

A diferença fundamental é que o invasor não vê diretamente os blocos da mensagem. Ele observa apenas uma realização visual ruidosa de uma palavra algébrica escondida entre os caracteres.

---

# **2\. O conceito de alçapão**

Considere dois objetos públicos:

HpubeGpub,H\_{\\mathrm{pub}} \\quad\\text{e}\\quad \\mathcal G\_{\\mathrm{pub}},Hpub​eGpub​,

onde:

* HpubH\_{\\mathrm{pub}}Hpub​ descreve relações públicas entre símbolos;  
* Gpub\\mathcal G\_{\\mathrm{pub}}Gpub​ descreve quais tipos de glifos podem ser produzidos.

O receptor possui uma estrutura secreta:

Tsec,T\_{\\mathrm{sec}},Tsec​,

que pode conter:

* uma base especialmente organizada;  
* uma permutação secreta das regiões topológicas;  
* uma decomposição secreta em subcódigos;  
* um decodificador eficiente;  
* referências topológicas secretas para cada fonte.

O remetente faz uma transformação fácil:

x⟼y,x\\longmapsto y,x⟼y,

mas um observador que possui apenas yyy não sabe qual decomposição corresponde ao bloco original.

Com o alçapão:

Tsec(y)⟼xT\_{\\mathrm{sec}}(y)\\longmapsto xTsec​(y)⟼x

torna-se eficiente.

---

# **3\. Por que a ação livre anterior não é um alçapão**

Na construção anterior, tínhamos:

z⋅g0=gz.z\\cdot g\_{\\mathbf0}=g\_z.z⋅g0​=gz​.

Como cada região local correspondia diretamente a um bit:

zi⟷\[ai,di,zi),z\_i \\longleftrightarrow \[a\_i,d\_{i,z\_i}),zi​⟷\[ai​,di,zi​​),

qualquer pessoa que conhecesse os parâmetros poderia recuperar zzz.

Portanto, a ação livre fornece:

* unicidade;  
* organização;  
* reversibilidade;  
* código estrutural.

Mas não fornece, sozinha, dificuldade computacional.

Precisamos substituir a codificação direta

zi⟷Jiz\_i\\longleftrightarrow J\_izi​⟷Ji​

por uma codificação misturada:

z⟼c⟼J1,…,Jn,z \\longmapsto c \\longmapsto J\_1,\\ldots,J\_n,z⟼c⟼J1​,…,Jn​,

na qual cada evento topológico depende de diversas coordenadas de zzz.

---

# **4\. Primeiro nível: mistura algébrica**

Seja

z∈F2rz\\in\\mathbb F\_2^rz∈F2r​

o bloco protegido.

Escolha um espaço maior:

F2n,n\>r.\\mathbb F\_2^n, \\qquad n\>r.F2n​,n\>r.

Uma codificação algébrica produz:

c=Gz∈F2n,c=Gz\\in\\mathbb F\_2^n,c=Gz∈F2n​,

onde

G∈F2n×r.G\\in\\mathbb F\_2^{n\\times r}.G∈F2n×r​.

A palavra ccc contém redundância.

Para evitar que o mesmo bloco sempre produza o mesmo padrão topológico, introduzimos um vetor aleatório:

e∈F2n.e\\in\\mathbb F\_2^n.e∈F2n​.

A palavra incorporada é:

y=c+e.y=c+e.y=c+e.

Mas isso ainda é insuficiente. Se GGG for público e o ruído for pequeno, o invasor poderá tentar recuperar zzz.

A ideia de alçapão é escolher GGG de modo que:

* publicamente, pareça uma transformação desorganizada;  
* secretamente, seja equivalente a um código com decodificação eficiente.

---

# **5\. Código secreto e aparência pública**

Suponha que o receptor construa um código secreto com matriz geradora:

G0.G\_0.G0​.

Esse código possui um algoritmo eficiente:

Decode⁡G0.\\operatorname{Decode}\_{G\_0}.DecodeG0​​.

Escolhem-se ainda:

* uma matriz invertível secreta  
   S∈GL(r,F2);S\\in GL(r,\\mathbb F\_2);S∈GL(r,F2​);  
* uma permutação secreta  
   P∈F2n×n.P\\in\\mathbb F\_2^{n\\times n}.P∈F2n×n​.

A matriz pública é:

Gpub=PG0S.G\_{\\mathrm{pub}}=PG\_0S.Gpub​=PG0​S.

O remetente calcula:

c=Gpubz+e.c=G\_{\\mathrm{pub}}z+e.c=Gpub​z+e.

Para o observador, GpubG\_{\\mathrm{pub}}Gpub​ deve parecer uma matriz sem estrutura útil.

O receptor desfaz a permutação:

P−1c=G0Sz+P−1e.P^{-1}c \= G\_0Sz+P^{-1}e.P−1c=G0​Sz+P−1e.

Depois usa o decodificador secreto:

Decode⁡G0(P−1c)=\\operatorname{Decode}\_{G\_0}(P^{-1}c) \=DecodeG0​​(P−1c)=

Conceitualmente, um **alçapão de suporte** pode ser implementado fazendo com que a chave determine, de maneira pseudoaleatória e reproduzível, **quais regiões de quais caracteres transportam dados, em que ordem e com qual interpretação**. Sem a chave, o observador vê muitas regiões candidatas e não consegue distinguir, de forma eficiente, suporte real, redundância e iscas.

Contudo, há uma distinção essencial:

suporte secreto na˜o eˊ, sozinho, func¸a˜o alc¸apa˜o criptograˊfica\\boxed{\\text{suporte secreto não é, sozinho, função alçapão criptográfica}}suporte secreto na˜o eˊ, sozinho, func¸​a˜o alc¸​apa˜o criptograˊfica​

Ele é mais corretamente uma camada de **seleção secreta e sincronização**. A segurança da mensagem deve continuar apoiada em criptografia estabelecida. O suporte secreto acrescenta ocultação e dificulta a extração.

# **1\. Modelo do documento**

Considere um documento com NNN ocorrências de caracteres:

D=(γ1,…,γN).D=(\\gamma\_1,\\ldots,\\gamma\_N).D=(γ1​,…,γN​).

Cada ocorrência γj\\gamma\_jγj​ possui um conjunto de regiões topológicas candidatas:

Rj={Rj,1,…,Rj,mj}.\\mathcal R\_j \= \\{R\_{j,1},\\ldots,R\_{j,m\_j}\\}.Rj​={Rj,1​,…,Rj,mj​​}.

O conjunto total é:

R(D)=⋃j=1NRj.\\mathcal R(D) \= \\bigcup\_{j=1}^{N}\\mathcal R\_j.R(D)=j=1⋃N​Rj​.

Se houver MMM regiões candidatas no total, identificamos:

R(D)={R1,…,RM}.\\mathcal R(D)=\\{R\_1,\\ldots,R\_M\\}.R(D)={R1​,…,RM​}.

Cada região precisa receber um identificador canônico, independente de pequenas variações de renderização:

ID⁡(Ri)=(posic¸a˜o do caractere,tipo do caractere,ıˊndice local,versa˜o do layout).\\operatorname{ID}(R\_i) \= (\\text{posição do caractere}, \\text{tipo do caractere}, \\text{índice local}, \\text{versão do layout}).ID(Ri​)=(posic¸​a˜o do caractere,tipo do caractere,ıˊndice local,versa˜o do layout).

O identificador não deve depender diretamente das coordenadas finais dos pixels, porque redimensionamento e rasterização podem alterá-las.

---

# **2\. Chave do suporte**

Seja KKK o segredo mestre. Dele derivamos chaves independentes:

Ksup=KDF⁡(K,"support-selection",ctx),K\_{\\mathrm{sup}} \= \\operatorname{KDF} (K,\\texttt{"support-selection"},\\mathrm{ctx}),Ksup​=KDF(K,"support-selection",ctx), Kord=KDF⁡(K,"support-order",ctx),K\_{\\mathrm{ord}} \= \\operatorname{KDF} (K,\\texttt{"support-order"},\\mathrm{ctx}),Kord​=KDF(K,"support-order",ctx), Kdecoy=KDF⁡(K,"decoy-generation",ctx),K\_{\\mathrm{decoy}} \= \\operatorname{KDF} (K,\\texttt{"decoy-generation"},\\mathrm{ctx}),Kdecoy​=KDF(K,"decoy-generation",ctx), Ktop=KDF⁡(K,"topology-interpretation",ctx).K\_{\\mathrm{top}} \= \\operatorname{KDF} (K,\\texttt{"topology-interpretation"},\\mathrm{ctx}).Ktop​=KDF(K,"topology-interpretation",ctx).

Uma KDF serve para derivar material criptográfico adicional a partir de um segredo, com separação entre diferentes finalidades. A NIST SP 800-108 Rev. 1 especifica derivações baseadas em funções pseudoaleatórias como HMAC, CMAC e KMAC. [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-108r1-upd1.pdf), [\[csrc.nist.gov\]](https://csrc.nist.gov/pubs/sp/800/108/r1/final)

Outra possibilidade é a RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function, que especifica HKDF como componente para derivar uma ou mais chaves fortes a partir de material de chave inicial. [\[rfc-editor.org\]](https://www.rfc-editor.org/info/rfc5869/)

A separação evita usar exatamente a mesma chave para:

* escolher posições;  
* ordenar posições;  
* gerar iscas;  
* cifrar a mensagem;  
* interpretar eventos topológicos.

---

# **3\. Seleção pseudoaleatória das regiões**

Para cada região candidata RiR\_iRi​, calcule uma pontuação:

si=PRF⁡Ksup(docID⁡∥ID⁡(Ri)∥ND),s\_i \= \\operatorname{PRF}\_{K\_{\\mathrm{sup}}} \\left( \\operatorname{docID} \\Vert \\operatorname{ID}(R\_i) \\Vert N\_D \\right),si​=PRFKsup​​(docID∥ID(Ri​)∥ND​),

onde:

* PRF⁡\\operatorname{PRF}PRF é uma função pseudoaleatória;  
* docID⁡\\operatorname{docID}docID identifica o documento;  
* NDN\_DND​ é um nonce ou identificador único da instância;  
* ∥\\Vert∥ denota concatenação.

A região pertence ao suporte verdadeiro se:

si\<τ,s\_i\<\\tau,si​\<τ,

para um limiar τ\\tauτ, ou se estiver entre as LLL menores pontuações.

Assim:

SK(D)=Select⁡L({(Ri,si)}i=1M).\\mathcal S\_K(D) \= \\operatorname{Select}\_L \\left( \\{(R\_i,s\_i)\\}\_{i=1}^{M} \\right).SK​(D)=SelectL​({(Ri​,si​)}i=1M​).

Temos:

SK(D)⊆R(D).\\mathcal S\_K(D)\\subseteq\\mathcal R(D).SK​(D)⊆R(D).

O conjunto SK(D)\\mathcal S\_K(D)SK​(D) é o suporte real.

Sem a chave, todas as regiões de R(D)\\mathcal R(D)R(D) são candidatas. Com a chave, o suporte é reconstruído deterministicamente.

---

# **4\. Seleção condicionada à qualidade**

Nem toda região pseudoaleatoriamente selecionada será adequada. Algumas podem estar próximas demais do contorno ou ser instáveis.

Defina uma função pública de elegibilidade:

E(Ri)∈{0,1}.E(R\_i)\\in\\{0,1\\}.E(Ri​)∈{0,1}.

Uma região é elegível se satisfaz condições como:

E(Ri)=1  ⟺  {Ri⊆Sθ(g),margin⁡(Ri)≥μ,robustness⁡(Ri)≥ρ,Ri∩Rj=∅ para regio˜es jaˊ selecionadas.E(R\_i)=1 \\iff \\begin{cases} R\_i\\subseteq S\_\\theta(g),\\\\ \\operatorname{margin}(R\_i)\\ge\\mu,\\\\ \\operatorname{robustness}(R\_i)\\ge\\rho,\\\\ R\_i\\cap R\_j=\\varnothing \\text{ para regiões já selecionadas}. \\end{cases}E(Ri​)=1⟺⎩⎨⎧​Ri​⊆Sθ​(g),margin(Ri​)≥μ,robustness(Ri​)≥ρ,Ri​∩Rj​=∅ para regio˜es jaˊ selecionadas.​

Primeiro construa:

Radm(D)={Ri:E(Ri)=1}.\\mathcal R\_{\\mathrm{adm}}(D) \= \\{R\_i:E(R\_i)=1\\}.Radm​(D)={Ri​:E(Ri​)=1}.

Depois aplique a PRF apenas sobre esse conjunto:

SK(D)=Select⁡L(Radm(D)).\\mathcal S\_K(D) \= \\operatorname{Select}\_L \\left( \\mathcal R\_{\\mathrm{adm}}(D) \\right).SK​(D)=SelectL​(Radm​(D)).

Isso separa:

* **admissibilidade**, uma propriedade geométrica pública;  
* **seleção**, uma decisão secreta.

---

# **5\. Ordem secreta dos blocos**

Conhecer as regiões utilizadas ainda não deve revelar a ordem dos bits.

Calcule uma segunda pontuação:

oi=PRF⁡Kord(docID⁡∥ID⁡(Ri)∥ND).o\_i \= \\operatorname{PRF}\_{K\_{\\mathrm{ord}}} \\left( \\operatorname{docID} \\Vert \\operatorname{ID}(R\_i) \\Vert N\_D \\right).oi​=PRFKord​​(docID∥ID(Ri​)∥ND​).

Ordene as regiões selecionadas por oio\_ioi​:

πK:{1,…,L}⟶SK(D).\\pi\_K: \\{1,\\ldots,L\\} \\longrightarrow \\mathcal S\_K(D).πK​:{1,…,L}⟶SK​(D).

O símbolo yjy\_jyj​ será gravado em:

πK(j).\\pi\_K(j).πK​(j).

Portanto:

yj⟼RπK(j).y\_j \\longmapsto R\_{\\pi\_K(j)}.yj​⟼RπK​(j)​.

O receptor recalcula os mesmos oio\_ioi​ e recupera a ordem.

Um observador sem KordK\_{\\mathrm{ord}}Kord​ não sabe se a leitura correta é:

R4,R19,R2,R31,…R\_4,R\_{19},R\_2,R\_{31},\\ldotsR4​,R19​,R2​,R31​,…

ou qualquer outra permutação.

---

# **6\. Suporte em grupos, não em regiões isoladas**

Uma versão mais criativa usa grupos de regiões.

A chave cria hiperarrestas:

E1,…,Eq,E\_1,\\ldots,E\_q,E1​,…,Eq​,

com:

Ej⊆Radm(D).E\_j\\subseteq\\mathcal R\_{\\mathrm{adm}}(D).Ej​⊆Radm​(D).

Cada bit não está em uma única região, mas na paridade das regiões do grupo:

bj=∑Ri∈Ejui(mod2),b\_j \= \\sum\_{R\_i\\in E\_j}u\_i \\pmod2,bj​=Ri​∈Ej​∑​ui​(mod2),

onde uiu\_iui​ é o símbolo topológico local extraído de RiR\_iRi​.

O suporte passa a ser um hipergrafo secreto:

HK=(V,EK),\\mathcal H\_K=(V,E\_K),HK​=(V,EK​),

onde:

V=Radm(D).V=\\mathcal R\_{\\mathrm{adm}}(D).V=Radm​(D).

A carga não está nos vértices individualmente. Ela está nas relações:

b=Hu(mod2),b=Hu\\pmod2,b=Hu(mod2),

onde HHH é a matriz de incidência secreta do hipergrafo.

Isso significa que um invasor pode até extrair todos os estados locais

u=(u1,…,uM)u=(u\_1,\\ldots,u\_M)u=(u1​,…,uM​)

sem conseguir identificar quais combinações formam a carga útil.

---

# **7\. Geração determinística do hipergrafo**

Para construir cada hiperaresta EjE\_jEj​, derive uma sequência:

rj,t=PRF⁡Ksup(docID⁡∥j∥t∥ND).r\_{j,t} \= \\operatorname{PRF}\_{K\_{\\mathrm{sup}}} \\left( \\operatorname{docID} \\Vert j\\Vert t\\Vert N\_D \\right).rj,t​=PRFKsup​​(docID∥j∥t∥ND​).

Mapeie os valores para índices de regiões:

ij,t=rj,t mod M.i\_{j,t} \= r\_{j,t}\\bmod M.ij,t​=rj,t​modM.

Então:

Ej={Rij,1,…,Rij,w},E\_j \= \\{R\_{i\_{j,1}},\\ldots,R\_{i\_{j,w}}\\},Ej​={Rij,1​​,…,Rij,w​​},

onde www é o peso da hiperaresta.

É necessário rejeitar:

* índices repetidos na mesma hiperaresta;  
* regiões não admissíveis;  
* sobreposição física indesejada;  
* matrizes HHH com posto inadequado.

A matriz de incidência é:

Hj,i={1,Ri∈Ej,0,Ri∉Ej.H\_{j,i} \= \\begin{cases} 1,\&R\_i\\in E\_j,\\\\ 0,\&R\_i\\notin E\_j. \\end{cases}Hj,i​={1,0,​Ri​∈Ej​,Ri​∈/Ej​.​

Para recuperar qqq relações independentes, deve-se exigir:

rank⁡F2(H)=q.\\operatorname{rank}\_{\\mathbb F\_2}(H)=q.rankF2​​(H)=q.

---

# **8\. Como incorporar os símbolos**

Suponha que a carga codificada seja:

b∈F2q.b\\in\\mathbb F\_2^q.b∈F2q​.

Precisamos encontrar estados locais:

u∈F2Mu\\in\\mathbb F\_2^Mu∈F2M​

tais que:

Hu=b.Hu=b.Hu=b.

Esse sistema geralmente possui várias soluções.

Escolha uma solução particular u0u\_0u0​. O conjunto de todas as soluções é:

u=u0+v,v∈ker⁡H.u=u\_0+v, \\qquad v\\in\\ker H.u=u0​+v,v∈kerH.

A componente vvv fornece randomização.

O codificador seleciona:

v←ker⁡Hv\\leftarrow\\ker Hv←kerH

e calcula:

u=u0+v.u=u\_0+v.u=u0​+v.

Assim, a mesma carga bbb admite muitos padrões locais diferentes.

De fato:

H(u0+v)=Hu0+Hv=b+0=b.H(u\_0+v) \= Hu\_0+Hv \= b+0 \= b.H(u0​+v)=Hu0​+Hv=b+0=b.

Essa é uma propriedade útil: a mensagem define uma **classe afim**:

Ub=u0+ker⁡H.\\mathcal U\_b \= u\_0+\\ker H.Ub​=u0​+kerH.

Cada documento pode escolher um representante diferente dessa classe.

---

# **9\. Interpretação topológica**

Cada coordenada uiu\_iui​ controla um intervalo persistente local:

ui=0⟷\[ai,di,0),u\_i=0 \\longleftrightarrow \[a\_i,d\_{i,0}),ui​=0⟷\[ai​,di,0​), ui=1⟷\[ai,di,1).u\_i=1 \\longleftrightarrow \[a\_i,d\_{i,1}).ui​=1⟷\[ai​,di,1​).

Portanto:

u⟼Φ(u)=(\[a1,d1,u1),…,\[aM,dM,uM)).u \\longmapsto \\Phi(u) \= \\left( \[a\_1,d\_{1,u\_1}), \\ldots, \[a\_M,d\_{M,u\_M}) \\right).u⟼Φ(u)=(\[a1​,d1,u1​​),…,\[aM​,dM,uM​​)).

As regiões não utilizadas diretamente pela matriz HHH também podem receber estados válidos. Isso evita a distinção visual entre regiões ativas e inativas.

---

# **10\. Regiões-isca**

Divida as regiões admissíveis em:

Radm=Sreal∪Sisca.\\mathcal R\_{\\mathrm{adm}} \= \\mathcal S\_{\\mathrm{real}} \\cup \\mathcal S\_{\\mathrm{isca}}.Radm​=Sreal​∪Sisca​.

Nas regiões-isca, gere símbolos:

uiisca=PRF⁡Kdecoy(docID⁡∥ID⁡(Ri)) mod 2.u\_i^{\\mathrm{isca}} \= \\operatorname{PRF}\_{K\_{\\mathrm{decoy}}} \\left( \\operatorname{docID} \\Vert \\operatorname{ID}(R\_i) \\right) \\bmod2.uiisca​=PRFKdecoy​​(docID∥ID(Ri​))mod2.

As iscas devem produzir as mesmas distribuições marginais dos símbolos verdadeiros.

Se símbolos reais possuem aproximadamente:

Pr⁡\[ui=0\]≈Pr⁡\[ui=1\]≈12,\\Pr\[u\_i=0\]\\approx\\Pr\[u\_i=1\]\\approx\\frac12,Pr\[ui​=0\]≈Pr\[ui​=1\]≈21​,

as iscas também devem respeitar essa distribuição.

O objetivo não é criar regiões “vazias” facilmente detectáveis, mas fazer com que todas pareçam pertencer ao mesmo processo.

---

# **11\. Sincronização sem revelar o suporte**

O receptor precisa saber:

* qual documento está processando;  
* qual nonce foi usado;  
* qual versão do layout;  
* qual fonte;  
* qual esquema de regiões.

Defina um contexto público:

ctx=(version,docID,ND,fontID,layoutHash).\\mathrm{ctx} \= ( \\mathrm{version}, \\mathrm{docID}, N\_D, \\mathrm{fontID}, \\mathrm{layoutHash} ).ctx=(version,docID,ND​,fontID,layoutHash).

Esse contexto pode ser armazenado externamente ou em uma pequena moldura autenticada. Ele não precisa ser secreto, mas deve ser autenticado.

Se o contexto for alterado, o receptor reconstruirá o suporte errado. Por isso, inclua-o como dado autenticado da cifra:

(C,tag)=AEAD.Enc⁡KE(N,M,ctx).(C,\\mathrm{tag}) \= \\operatorname{AEAD.Enc}\_{K\_E} (N,M,\\mathrm{ctx}).(C,tag)=AEAD.EncKE​​(N,M,ctx).

---

# **12\. Evitar reutilização do mesmo suporte**

Se dois documentos usarem a mesma chave, mesmo layout e mesmo contexto, produzirão o mesmo suporte:

SK(D1)=SK(D2).\\mathcal S\_K(D\_1)=\\mathcal S\_K(D\_2).SK​(D1​)=SK​(D2​).

Isso permite análise comparativa.

Por isso, cada instância deve possuir um identificador ou nonce distinto:

ND≠ND′.N\_D\\ne N\_D'.ND​=ND′​.

A seleção torna-se:

SK(D,ND).\\mathcal S\_K(D,N\_D).SK​(D,ND​).

Assim:

ND≠ND′N\_D\\ne N\_D'ND​=ND′​

deve produzir suportes aparentemente independentes.

O nonce não precisa ser secreto, mas não deve ser reutilizado no mesmo contexto de derivação.

---

# **13\. Versão simétrica**

Na versão mais simples, remetente e receptor compartilham uma chave mestra KKK.

## **Codificação**

1. Derivar Ksup,Kord,KdecoyK\_{\\mathrm{sup}},K\_{\\mathrm{ord}},K\_{\\mathrm{decoy}}Ksup​,Kord​,Kdecoy​.  
2. Enumerar regiões admissíveis.  
3. Selecionar suporte verdadeiro.  
4. Gerar hipergrafo HHH.  
5. Resolver: Hu=b.Hu=b.Hu=b.  
6. Randomizar com: v∈ker⁡H.v\\in\\ker H.v∈kerH.  
7. Gerar iscas.  
8. Converter os estados em eventos persistentes.

## **Decodificação**

1. Reenumerar as mesmas regiões.  
2. Recriar HHH usando a chave.  
3. Extrair: u^.\\widehat u.u.  
4. Calcular: b^=Hu^.\\widehat b=H\\widehat u.b=Hu.  
5. Corrigir erros.  
6. Verificar a autenticação criptográfica.

Essa versão é adequada para a primeira prova de conceito.

---

# **14\. Versão de chave pública**

Se apenas o receptor conhece o segredo, o remetente precisa obter uma chave temporária de suporte sem conhecê-la antecipadamente.

Uma solução conceitual é usar um mecanismo de encapsulamento de chave:

(ctKEM,ss)=Encaps⁡(pkR).(ct\_{\\mathrm{KEM}},ss) \= \\operatorname{Encaps}(pk\_R).(ctKEM​,ss)=Encaps(pkR​).

O remetente deriva:

Ksup=KDF⁡(ss,"support"),K\_{\\mathrm{sup}} \= \\operatorname{KDF} (ss,\\texttt{"support"}),Ksup​=KDF(ss,"support"), Kord=KDF⁡(ss,"order"),K\_{\\mathrm{ord}} \= \\operatorname{KDF} (ss,\\texttt{"order"}),Kord​=KDF(ss,"order"), Kdecoy=KDF⁡(ss,"decoy").K\_{\\mathrm{decoy}} \= \\operatorname{KDF} (ss,\\texttt{"decoy"}).Kdecoy​=KDF(ss,"decoy").

O receptor usa sua chave privada para recuperar o mesmo segredo:

ss=Decaps⁡(skR,ctKEM).ss \= \\operatorname{Decaps}(sk\_R,ct\_{\\mathrm{KEM}}).ss=Decaps(skR​,ctKEM​).

Um KEM permite que duas partes estabeleçam uma chave secreta compartilhada sobre um canal público. O FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard especifica ML-KEM e relaciona sua segurança ao problema Module Learning with Errors. [\[csrc.nist.gov\]](https://csrc.nist.gov/pubs/fips/203/final), [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf)

Nesse desenho:

* o KEM fornece o segredo temporário;  
* a KDF separa as chaves;  
* o alçapão de suporte organiza as regiões;  
* a cifra autenticada protege a mensagem;  
* a topologia transporta a carga.

O encapsulamento ctKEMct\_{\\mathrm{KEM}}ctKEM​ ainda precisa ser enviado ao receptor, possivelmente como cabeçalho convencional ou como parte redundante do próprio documento.

---

# **15\. Resistência à perda de caracteres**

Se um único caractere for removido, diversas relações do hipergrafo podem falhar. Portanto, o suporte não deve depender de uma única equação exata.

Use redundância:

b→ECCb′.b \\xrightarrow{\\mathrm{ECC}} b'.bECC​b′.

Depois incorpore b′b'b′.

Outra opção é construir:

H∈F2q×MH\\in\\mathbb F\_2^{q\\times M}H∈F2q×M​

com mais regiões que equações:

M≫q.M\\gg q.M≫q.

Na recuperação, use apenas regiões observadas com alta confiança.

Em vez de estados binários rígidos, cada região pode retornar uma probabilidade:

pi=Pr⁡\[ui=1∣Di\].p\_i=\\Pr\[u\_i=1\\mid D\_i\].pi​=Pr\[ui​=1∣Di​\].

O decodificador realiza inferência suave em vez de decisões imediatas.

---

# **16\. Critérios para o hipergrafo**

Um hipergrafo adequado deve satisfazer:

### **Posto suficiente**

rank⁡F2(H)=q.\\operatorname{rank}\_{\\mathbb F\_2}(H)=q.rankF2​​(H)=q.

### **Redundância**

Cada símbolo da carga deve influenciar várias regiões.

### **Grau controlado**

Nenhuma região deve participar de relações em excesso.

### **Ausência de regiões críticas**

A remoção de uma única região não deve impedir toda a recuperação.

### **Distribuição sobre o documento**

As regiões devem estar distribuídas entre caracteres distintos.

### **Baixa correlação visual**

Regiões ligadas pela mesma equação não devem formar um padrão geométrico óbvio.

Essas condições são decisões de projeto e precisam ser avaliadas experimentalmente.

---

# **17\. Pseudocódigo conceitual**

Plain Text  
1  
GERAR\_SUPORTE(K, documento, nonce, L):  
2  
regioes \<- enumerar\_regioes\_admissiveis(documento)  
3  
   
4  
K\_sup \<- KDF(K, "support", contexto)  
5  
K\_ord \<- KDF(K, "order", contexto)  
6  
K\_decoy \<- KDF(K, "decoy", contexto)  
7  
   
8  
para cada regiao R:  
9  
score\[R\] \<- PRF(K\_sup, nonce || ID(R))  
10  
   
11  
suporte \<- L regioes com menores scores  
12  
   
13  
para cada R em suporte:  
14  
ordem\[R\] \<- PRF(K\_ord, nonce || ID(R))  
15  
   
16  
suporte \<- ordenar(suporte, ordem)  
17  
   
18  
retornar suporte, K\_decoy  
Mostrar mais linhas  
Plain Text  
1  
INCORPORAR(K, documento, carga, nonce):  
2  
regioes \<- enumerar\_regioes\_admissiveis(documento)  
3  
H \<- gerar\_hipergrafo\_secreto(K, regioes, nonce)  
4  
   
5  
b \<- ECC(carga)  
6  
u0 \<- resolver\_sistema(H \* u \= b)  
7  
v \<- amostrar\_nucleo(H)  
8  
u \<- u0 \+ v  
9  
   
10  
para cada regiao R\_i:  
11  
se R\_i pertence ao modelo real:  
12  
gravar\_evento\_persistente(R\_i, u\_i)  
13  
senao:  
14  
isca \<- PRF(K\_decoy, nonce || ID(R\_i)) mod 2  
15  
gravar\_evento\_persistente(R\_i, isca)  
16  
   
17  
retornar documento\_modificado  
Mostrar mais linhas  
Plain Text  
1  
EXTRAIR(K, documento, nonce):  
2  
regioes \<- enumerar\_regioes\_admissiveis(documento)  
3  
H \<- gerar\_hipergrafo\_secreto(K, regioes, nonce)  
4  
   
5  
para cada regiao R\_i:  
6  
D\_i \<- calcular\_persistencia\_local(R\_i)  
7  
u\_hat\[i\] \<- classificar\_evento(D\_i)  
8  
   
9  
b\_hat \<- H \* u\_hat mod 2  
10  
carga \<- ECC\_Decode(b\_hat)  
11  
   
12  
verificar\_autenticacao(carga)  
13  
retornar carga  
Mostrar mais linhas  
---

# **18\. O que realmente constitui o “alçapão”**

O alçapão completo não deve ser apenas “saber onde estão os bits”. Ele deve ser a capacidade de reconstruir eficientemente:

TK=(SK,πK,HK,QK)\\boxed{ T\_K= (\\mathcal S\_K,\\pi\_K,H\_K,Q\_K) }TK​=(SK​,πK​,HK​,QK​)​

onde:

* SK\\mathcal S\_KSK​: regiões reais;  
* πK\\pi\_KπK​: ordem;  
* HKH\_KHK​: relações entre regiões;  
* QKQ\_KQK​: interpretação dos eventos persistentes.

Sem TKT\_KTK​, o observador vê:

{D1,…,DM},\\{D\_1,\\ldots,D\_M\\},{D1​,…,DM​},

uma coleção de eventos verdadeiros, aleatórios e iscas.

Com TKT\_KTK​, o receptor calcula:

b=HKQK(DπK(1),…,DπK(M)).b=H\_KQ\_K(D\_{\\pi\_K(1)},\\ldots,D\_{\\pi\_K(M)}).b=HK​QK​(DπK​(1)​,…,DπK​(M)​).

---

# **19\. Limite de segurança**

O alçapão de suporte não deve ser anunciado como uma nova primitiva criptográfica segura. Ele enfrenta ataques como:

* comparação de diversos documentos;  
* aprendizado das regiões frequentemente utilizadas;  
* classificação supervisionada dos eventos;  
* remoção ou normalização de todas as perturbações;  
* teste de hipóteses sobre possíveis hipergrafos;  
* vazamento pelo padrão de erros;  
* comprometimento da chave compartilhada.

A segurança deve ser dividida:

confidencialidade←cifra autenticada;estabelecimento de chave←KEM ou segredo compartilhado;ocultac¸a˜o estrutural←suporte secreto;robustez←ECC e persisteˆncia;diversificac¸a˜o←ker⁡H e iscas.\\boxed{ \\begin{aligned} \\text{confidencialidade} &\\leftarrow \\text{cifra autenticada};\\\\ \\text{estabelecimento de chave} &\\leftarrow \\text{KEM ou segredo compartilhado};\\\\ \\text{ocultação estrutural} &\\leftarrow \\text{suporte secreto};\\\\ \\text{robustez} &\\leftarrow \\text{ECC e persistência};\\\\ \\text{diversificação} &\\leftarrow \\ker H \\text{ e iscas}. \\end{aligned} }confidencialidadeestabelecimento de chaveocultac¸​a˜o estruturalrobustezdiversificac¸​a˜o​←cifra autenticada;←KEM ou segredo compartilhado;←suporte secreto;←ECC e persisteˆncia;←kerH e iscas.​​

## **Síntese**

A implementação conceitualmente mais forte é:

Hu=b,u=u0+v,v∈ker⁡H\\boxed{ Hu=b,\\qquad u=u\_0+v,\\quad v\\in\\ker H }Hu=b,u=u0​+v,v∈kerH​

com HHH derivada secretamente da chave e cada coordenada de uuu realizada como evento persistente local.

Isso produz três propriedades importantes:

1. a carga está em relações entre regiões, não em regiões isoladas;  
2. a mesma carga possui muitas representações visuais;  
3. o receptor reconstrói suporte, ordem e relações pela chave.

A seguir está uma formalização criptográfica inicial do **alçapão de suporte topológico**. O objetivo é definir corretamente a sintaxe, a correção e dois jogos diferentes: indistinguibilidade do suporte e indistinguibilidade esteganográfica do documento.

A segurança esteganográfica costuma ser formulada por indistinguibilidade computacional entre portadores normais e portadores contendo uma mensagem. Essa abordagem foi estabelecida no trabalho Provably Secure Steganography, que introduziu definições de esteganografia baseadas em indistinguibilidade computacional. [\[eprint.iacr.org\]](https://eprint.iacr.org/2002/137), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/3-540-45708-9_6.pdf)

> **Advertência:** o esquema abaixo é uma especificação de pesquisa. Ele ainda não possui redução de segurança e não deve ser empregado para proteger informações reais.

# **1\. Sintaxe geral**

Definimos um esquema de suporte topológico:

ΠTS=(KeyGen⁡,Embed⁡,Extract⁡).\\Pi\_{\\mathrm{TS}} \= (\\operatorname{KeyGen}, \\operatorname{Embed}, \\operatorname{Extract}).ΠTS​=(KeyGen,Embed,Extract).

Os algoritmos são probabilísticos e executados em tempo polinomial.

Seja:

* λ\\lambdaλ: parâmetro de segurança;  
* DDD: documento portador;  
* MMM: mensagem;  
* ctx\\mathsf{ctx}ctx: contexto público;  
* KKK: chave secreta;  
* D⋆D^\\starD⋆: documento modificado;  
* ⊥\\bot⊥: símbolo de falha.

A sintaxe é:

K←KeyGen⁡(1λ);K\\leftarrow\\operatorname{KeyGen}(1^\\lambda);K←KeyGen(1λ); D⋆←Embed⁡K(D,M,ctx);D^\\star \\leftarrow \\operatorname{Embed}\_K(D,M,\\mathsf{ctx});D⋆←EmbedK​(D,M,ctx); M^←Extract⁡K(D⋆,ctx).\\widehat M \\leftarrow \\operatorname{Extract}\_K(D^\\star,\\mathsf{ctx}).M←ExtractK​(D⋆,ctx).

A meta de correção é:

M^=M\\widehat M=MM=M

com alta probabilidade.

---

# **2\. Modelo público das regiões**

Considere um documento:

D=(γ1,…,γN),D=(\\gamma\_1,\\ldots,\\gamma\_N),D=(γ1​,…,γN​),

onde cada γj\\gamma\_jγj​ é uma ocorrência de caractere.

Um algoritmo público de enumeração produz:

Regions⁡(D,ctx)=RD={R1,…,Rm}.\\operatorname{Regions}(D,\\mathsf{ctx}) \= \\mathcal R\_D \= \\{R\_1,\\ldots,R\_m\\}.Regions(D,ctx)=RD​={R1​,…,Rm​}.

Cada região RiR\_iRi​ possui um identificador canônico:

id⁡(Ri)=(docID⁡,j,char⁡(γj),localIndex⁡,version⁡).\\operatorname{id}(R\_i) \= (\\operatorname{docID}, j, \\operatorname{char}(\\gamma\_j), \\operatorname{localIndex}, \\operatorname{version}).id(Ri​)=(docID,j,char(γj​),localIndex,version).

A enumeração deve ser determinística:

Regions⁡(D,ctx)=Regions⁡(D,ctx)\\operatorname{Regions}(D,\\mathsf{ctx}) \= \\operatorname{Regions}(D,\\mathsf{ctx})Regions(D,ctx)=Regions(D,ctx)

em execuções repetidas.

Depois de transformações do canal, exige-se uma correspondência suficientemente confiável:

Align⁡(Regions⁡(D⋆,ctx))≈RD.\\operatorname{Align} \\bigl( \\operatorname{Regions}(D^\\star,\\mathsf{ctx}) \\bigr) \\approx \\mathcal R\_D.Align(Regions(D⋆,ctx))≈RD​.

Essa estabilidade de identificação é uma condição prática ainda não demonstrada.

---

# **3\. Estados topológicos locais**

Cada região admite dois estados:

ui∈F2.u\_i\\in\\mathbb F\_2.ui​∈F2​.

Eles são realizados como intervalos locais de persistência:

ui=0⟷Ji(0)=\[ai,di,0),u\_i=0 \\longleftrightarrow J\_i^{(0)}=\[a\_i,d\_{i,0}),ui​=0⟷Ji(0)​=\[ai​,di,0​), ui=1⟷Ji(1)=\[ai,di,1).u\_i=1 \\longleftrightarrow J\_i^{(1)}=\[a\_i,d\_{i,1}).ui​=1⟷Ji(1)​=\[ai​,di,1​).

Com:

ai\<di,0\<di,1\<θ.a\_i\<d\_{i,0}\<d\_{i,1}\<\\theta.ai​\<di,0​\<di,1​\<θ.

Defina:

Write⁡(D,Ri,ui;ρi)\\operatorname{Write}(D,R\_i,u\_i;\\rho\_i)Write(D,Ri​,ui​;ρi​)

como o algoritmo que modifica a região RiR\_iRi​ para realizar o estado uiu\_iui​, usando aleatoriedade ρi\\rho\_iρi​.

Defina:

Read⁡(D⋆,Ri)∈{0,1,⊥}\\operatorname{Read}(D^\\star,R\_i) \\in \\{0,1,\\bot\\}Read(D⋆,Ri​)∈{0,1,⊥}

como o classificador do intervalo persistente observado.

Idealmente:

Read⁡(Write⁡(D,Ri,ui;ρi),Ri)=ui.\\operatorname{Read} \\bigl( \\operatorname{Write}(D,R\_i,u\_i;\\rho\_i), R\_i \\bigr) \= u\_i.Read(Write(D,Ri​,ui​;ρi​),Ri​)=ui​.

---

# **4\. Estrutura relacional secreta**

Seja:

u=(u1,…,um)∈F2mu=(u\_1,\\ldots,u\_m)\\in\\mathbb F\_2^mu=(u1​,…,um​)∈F2m​

o vetor de estados locais.

A carga não será uuu diretamente. Ela será uma síndrome:

b=Hu,b=Hu,b=Hu,

onde:

H∈F2q×mH\\in\\mathbb F\_2^{q\\times m}H∈F2q×m​

é uma matriz secreta de posto completo:

rank⁡F2(H)=q.\\operatorname{rank}\_{\\mathbb F\_2}(H)=q.rankF2​​(H)=q.

As colunas não nulas de HHH identificam o suporte algébrico:

S(H)={i:col⁡i(H)≠0}.S(H) \= \\{i:\\operatorname{col}\_i(H)\\ne0\\}.S(H)={i:coli​(H)=0}.

Cada linha define uma relação:

bj=∑i=1mHj,iui(mod2).b\_j \= \\sum\_{i=1}^{m}H\_{j,i}u\_i \\pmod2.bj​=i=1∑m​Hj,i​ui​(mod2).

Temos, portanto:

b=Hu.b=Hu.b=Hu.

A mensagem reside nas relações entre os caracteres, não em um pixel isolado.

---

# **5\. Algoritmo KeyGen⁡\\operatorname{KeyGen}KeyGen**

## **Definição**

KeyGen⁡(1λ)\\operatorname{KeyGen}(1^\\lambda)KeyGen(1λ)

executa:

### **Etapa 1: segredo mestre**

Amostre:

Kmaster←${0,1}λ.K\_{\\mathrm{master}} \\overset{\\$}{\\leftarrow} \\{0,1\\}^{\\lambda}.Kmaster​←${0,1}λ.

### **Etapa 2: separação de chaves**

Derive:

KE=KDF⁡(Kmaster,"payload-encryption");K\_E \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"payload-encryption"});KE​=KDF(Kmaster​,"payload-encryption"); KS=KDF⁡(Kmaster,"support-selection");K\_S \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"support-selection"});KS​=KDF(Kmaster​,"support-selection"); KH=KDF⁡(Kmaster,"hypergraph");K\_H \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"hypergraph"});KH​=KDF(Kmaster​,"hypergraph"); KO=KDF⁡(Kmaster,"support-order");K\_O \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"support-order"});KO​=KDF(Kmaster​,"support-order"); KD=KDF⁡(Kmaster,"decoys");K\_D \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"decoys"});KD​=KDF(Kmaster​,"decoys"); KT=KDF⁡(Kmaster,"topological-classes").K\_T \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"topological-classes"}).KT​=KDF(Kmaster​,"topological-classes").

A NIST SP 800-108 Rev. 1 especifica mecanismos para derivar material de chave adicional usando funções pseudoaleatórias como HMAC, CMAC e KMAC. A RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function define HKDF como componente para derivação de chaves a partir de material de chave inicial. [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-108r1-upd1.pdf), [\[csrc.nist.gov\]](https://csrc.nist.gov/pubs/sp/800/108/r1/final) [\[rfc-editor.org\]](https://www.rfc-editor.org/info/rfc5869/)

### **Etapa 3: parâmetros**

Escolha parâmetros públicos:

pp=(λ,q,mmin⁡,w,θ,ECC,TopVersion),\\mathsf{pp} \= (\\lambda,q,m\_{\\min},w,\\theta,\\mathsf{ECC},\\mathsf{TopVersion}),pp=(λ,q,mmin​,w,θ,ECC,TopVersion),

onde:

* qqq: comprimento da síndrome;  
* mmin⁡m\_{\\min}mmin​: número mínimo de regiões;  
* www: peso desejado das linhas de HHH;  
* θ\\thetaθ: limiar do suporte;  
* ECC\\mathsf{ECC}ECC: código corretor;  
* TopVersion\\mathsf{TopVersion}TopVersion: versão da construção topológica.

### **Saída**

K=(KE,KS,KH,KO,KD,KT).K= (K\_E,K\_S,K\_H,K\_O,K\_D,K\_T).K=(KE​,KS​,KH​,KO​,KD​,KT​).

O algoritmo retorna:

(K,pp).(K,\\mathsf{pp}).(K,pp).

## **Pseudocódigo**

Plain Text  
1  
KeyGen(1^lambda):  
2  
K\_master \<-$ {0,1}^lambda  
3  
   
4  
K\_E \<- KDF(K\_master, "payload-encryption")  
5  
K\_S \<- KDF(K\_master, "support-selection")  
6  
K\_H \<- KDF(K\_master, "hypergraph")  
7  
K\_O \<- KDF(K\_master, "support-order")  
8  
K\_D \<- KDF(K\_master, "decoys")  
9  
K\_T \<- KDF(K\_master, "topological-classes")  
10  
   
11  
pp \<- (lambda, q, m\_min, w, theta, ECC, TopVersion)  
12  
   
13  
return ((K\_E, K\_S, K\_H, K\_O, K\_D, K\_T), pp)  
Mostrar mais linhas  
---

# **6\. Geração determinística do suporte**

Dado:

ctx=(docID⁡,ND,layoutHash⁡,version⁡),\\mathsf{ctx} \= (\\operatorname{docID},N\_D,\\operatorname{layoutHash},\\operatorname{version}),ctx=(docID,ND​,layoutHash,version),

calcule, para cada região admissível:

σi=PRF⁡KS(ctx∥id⁡(Ri)).\\sigma\_i \= \\operatorname{PRF}\_{K\_S} \\bigl( \\mathsf{ctx}\\Vert\\operatorname{id}(R\_i) \\bigr).σi​=PRFKS​​(ctx∥id(Ri​)).

Escolha as sss regiões com menores valores:

SK(D,ctx)=Smallest⁡s{(i,σi)}i=1m.S\_K(D,\\mathsf{ctx}) \= \\operatorname{Smallest}\_s \\{(i,\\sigma\_i)\\}\_{i=1}^{m}.SK​(D,ctx)=Smallests​{(i,σi​)}i=1m​.

Esse conjunto é o suporte real.

A ordem é definida por:

ωi=PRF⁡KO(ctx∥id⁡(Ri)).\\omega\_i \= \\operatorname{PRF}\_{K\_O} \\bigl( \\mathsf{ctx}\\Vert\\operatorname{id}(R\_i) \\bigr).ωi​=PRFKO​​(ctx∥id(Ri​)).

Ordenando por ωi\\omega\_iωi​, obtemos:

πK:{1,…,s}→SK(D,ctx).\\pi\_K: \\{1,\\ldots,s\\} \\to S\_K(D,\\mathsf{ctx}).πK​:{1,…,s}→SK​(D,ctx).

---

# **7\. Geração da matriz relacional**

Defina:

H=GenMatrix⁡(KH,D,ctx,q,m).H \= \\operatorname{GenMatrix} (K\_H,D,\\mathsf{ctx},q,m).H=GenMatrix(KH​,D,ctx,q,m).

A matriz deve satisfazer:

H∈F2q×m,H\\in\\mathbb F\_2^{q\\times m},H∈F2q×m​, rank⁡(H)=q,\\operatorname{rank}(H)=q,rank(H)=q, supp⁡(H)⊆SK(D,ctx).\\operatorname{supp}(H) \\subseteq S\_K(D,\\mathsf{ctx}).supp(H)⊆SK​(D,ctx).

Uma construção conceitual é:

1. gerar candidatos por PRF;  
2. definir cada linha com peso aproximadamente www;  
3. rejeitar repetições;  
4. calcular o posto;  
5. repetir com contador crescente até obter posto qqq.

Formalmente:

H=FirstFullRank⁡{H(c)}c≥0,H \= \\operatorname{FirstFullRank} \\left\\{ H^{(c)} \\right\\}\_{c\\ge0},H=FirstFullRank{H(c)}c≥0​,

onde:

H(c)=MatrixFromPRF⁡(KH,ctx,c).H^{(c)} \= \\operatorname{MatrixFromPRF} (K\_H,\\mathsf{ctx},c).H(c)=MatrixFromPRF(KH​,ctx,c).

O contador final ccc pode ser reconstruído deterministicamente e não precisa ser secreto.

---

# **8\. Algoritmo Embed⁡\\operatorname{Embed}Embed**

## **Entrada**

(K,D,M,ctx).(K,D,M,\\mathsf{ctx}).(K,D,M,ctx).

## **Saída**

D⋆D^\\starD⋆

ou ⊥\\bot⊥.

## **Etapa 1: validação**

Calcule:

RD=Regions⁡(D,ctx).\\mathcal R\_D \= \\operatorname{Regions}(D,\\mathsf{ctx}).RD​=Regions(D,ctx).

Se:

∣RD∣\<mmin⁡,|\\mathcal R\_D|\<m\_{\\min},∣RD​∣\<mmin​,

retorne:

⊥.\\bot.⊥.

## **Etapa 2: proteção da mensagem**

Produza uma carga autenticada:

C=AEAD.Enc⁡KE(NE,M,ctx).C \= \\operatorname{AEAD.Enc}\_{K\_E} (N\_E,M,\\mathsf{ctx}).C=AEAD.EncKE​​(NE​,M,ctx).

O NIST SP 800-38D especifica GCM como modo de criptografia autenticada com dados associados. [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), [\[nist.gov\]](https://www.nist.gov/publications/recommendation-block-cipher-modes-operation-galoiscounter-mode-gcm-and-gmac)

Codifique:

b=ECC.Enc⁡(Frame⁡(NE,C)).b \= \\operatorname{ECC.Enc} \\bigl( \\operatorname{Frame}(N\_E,C) \\bigr).b=ECC.Enc(Frame(NE​,C)).

Exigimos:

b∈F2q.b\\in\\mathbb F\_2^q.b∈F2q​.

## **Etapa 3: reconstrução do alçapão de suporte**

Calcule:

S=SK(D,ctx),S=S\_K(D,\\mathsf{ctx}),S=SK​(D,ctx), π=πK(D,ctx),\\pi=\\pi\_K(D,\\mathsf{ctx}),π=πK​(D,ctx), H=GenMatrix⁡(KH,D,ctx,q,m).H=\\operatorname{GenMatrix}(K\_H,D,\\mathsf{ctx},q,m).H=GenMatrix(KH​,D,ctx,q,m).

## **Etapa 4: solução da síndrome**

Encontre uma solução particular:

u0∈F2mu\_0\\in\\mathbb F\_2^mu0​∈F2m​

tal que:

Hu0=b.Hu\_0=b.Hu0​=b.

Como:

rank⁡(H)=q,\\operatorname{rank}(H)=q,rank(H)=q,

a aplicação:

u↦Huu\\mapsto Huu↦Hu

é sobrejetiva em F2q\\mathbb F\_2^qF2q​, logo existe ao menos uma solução para todo bbb.

## **Etapa 5: randomização no núcleo**

Amostre:

v←$ker⁡H.v \\overset{\\$}{\\leftarrow} \\ker H.v←$kerH.

Defina:

u=u0+v.u=u\_0+v.u=u0​+v.

Então:

Hu=H(u0+v)=Hu0+Hv=b+0=b.Hu \= H(u\_0+v) \= Hu\_0+Hv \= b+0 \= b.Hu=H(u0​+v)=Hu0​+Hv=b+0=b.

Portanto, todos os elementos da classe afim

u0+ker⁡Hu\_0+\\ker Hu0​+kerH

representam a mesma carga.

## **Etapa 6: iscas**

Para cada região fora do suporte:

i∉S,i\\notin S,i∈/S,

defina:

ui=PRF⁡KD(ctx∥id⁡(Ri)) mod 2.u\_i \= \\operatorname{PRF}\_{K\_D} \\bigl( \\mathsf{ctx}\\Vert\\operatorname{id}(R\_i) \\bigr)\\bmod2.ui​=PRFKD​​(ctx∥id(Ri​))mod2.

Há uma sutileza: a randomização do núcleo deve atuar apenas nas coordenadas reais, ou HHH deve possuir colunas nulas nas coordenadas-isca. Assim, as iscas não alteram:

Hu=b.Hu=b.Hu=b.

## **Etapa 7: realização topológica**

Para cada região RiR\_iRi​, escolha aleatoriedade:

ρi←{0,1}λ\\rho\_i\\leftarrow\\{0,1\\}^\\lambdaρi​←{0,1}λ

e aplique:

D←Write⁡KT(D,Ri,ui;ρi).D \\leftarrow \\operatorname{Write}\_{K\_T} (D,R\_i,u\_i;\\rho\_i).D←WriteKT​​(D,Ri​,ui​;ρi​).

Todas as regiões admissíveis recebem estados, reais ou iscas.

## **Etapa 8: saída**

Retorne:

D⋆.D^\\star.D⋆.

## **Pseudocódigo**

Plain Text  
1  
Embed\_K(D, M, ctx):  
2  
R \<- Regions(D, ctx)  
3  
   
4  
if |R| \< m\_min:  
5  
return failure  
6  
   
7  
N\_E \<- fresh\_nonce()  
8  
C \<- AEAD.Enc(K\_E, N\_E, M, ctx)  
9  
b \<- ECC.Enc(Frame(N\_E, C))  
10  
   
11  
S \<- GenerateSupport(K\_S, D, ctx)  
12  
pi \<- GenerateOrder(K\_O, D, ctx)  
13  
H \<- GenMatrix(K\_H, D, ctx, S)  
14  
   
15  
u0 \<- SolveLinearSystem(H, b)  
16  
v \<- SampleKernel(H)  
17  
u \<- u0 \+ v  
18  
   
19  
for each i outside S:  
20  
u\[i\] \<- PRF(K\_D, ctx || ID(R\[i\])) mod 2  
21  
   
22  
D\_star \<- D  
23  
   
24  
for i from 1 to |R|:  
25  
rho\_i \<-$ {0,1}^lambda  
26  
D\_star \<- Write(K\_T, D\_star, R\[i\], u\[i\], rho\_i)  
27  
   
28  
return D\_star  
Mostrar mais linhas  
---

# **9\. Algoritmo Extract⁡\\operatorname{Extract}Extract**

## **Entrada**

(K,D⋆,ctx).(K,D^\\star,\\mathsf{ctx}).(K,D⋆,ctx).

## **Saída**

MMM

ou:

⊥.\\bot.⊥.

## **Etapa 1: reenumerar e alinhar**

Calcule:

R^=Regions⁡(D⋆,ctx).\\widehat{\\mathcal R} \= \\operatorname{Regions}(D^\\star,\\mathsf{ctx}).R=Regions(D⋆,ctx).

Alinhe as regiões aos identificadores canônicos:

R^i=Align⁡(D⋆,id⁡(Ri)).\\widehat R\_i \= \\operatorname{Align} (D^\\star,\\operatorname{id}(R\_i)).Ri​=Align(D⋆,id(Ri​)).

Se o alinhamento falhar acima de um limite, retorne ⊥\\bot⊥.

## **Etapa 2: reconstruir estrutura secreta**

Calcule:

S=SK(D⋆,ctx),S=S\_K(D^\\star,\\mathsf{ctx}),S=SK​(D⋆,ctx), π=πK(D⋆,ctx),\\pi=\\pi\_K(D^\\star,\\mathsf{ctx}),π=πK​(D⋆,ctx), H=GenMatrix⁡(KH,D⋆,ctx,q,m).H=\\operatorname{GenMatrix}(K\_H,D^\\star,\\mathsf{ctx},q,m).H=GenMatrix(KH​,D⋆,ctx,q,m).

É importante que esses algoritmos dependam de identificadores canônicos do texto e do layout, não dos valores modificados dos pixels.

## **Etapa 3: leitura topológica**

Para cada região real:

i∈S,i\\in S,i∈S,

calcule:

u^i=Read⁡KT(D⋆,R^i).\\widehat u\_i \= \\operatorname{Read}\_{K\_T} (D^\\star,\\widehat R\_i).ui​=ReadKT​​(D⋆,Ri​).

Se houver saída probabilística, obtenha:

pi=Pr⁡\[ui=1∣D⋆,R^i\].p\_i \= \\Pr\[u\_i=1\\mid D^\\star,\\widehat R\_i\].pi​=Pr\[ui​=1∣D⋆,Ri​\].

Isso permite decodificação suave.

## **Etapa 4: reconstrução da síndrome**

No modelo rígido:

b^=Hu^.\\widehat b \= H\\widehat u.b=Hu.

No modelo com confiabilidade:

b^=SoftSyndromeDecode⁡(H,p1,…,pm).\\widehat b \= \\operatorname{SoftSyndromeDecode} (H,p\_1,\\ldots,p\_m).b=SoftSyndromeDecode(H,p1​,…,pm​).

## **Etapa 5: correção de erros**

Calcule:

X^=ECC.Dec⁡(b^).\\widehat X \= \\operatorname{ECC.Dec}(\\widehat b).X=ECC.Dec(b).

Se a correção falhar:

ECC.Dec⁡(b^)=⊥,\\operatorname{ECC.Dec}(\\widehat b)=\\bot,ECC.Dec(b)=⊥,

retorne ⊥\\bot⊥.

## **Etapa 6: autenticação e abertura**

Extraia:

(N^E,C^)=Unframe⁡(X^).(\\widehat N\_E,\\widehat C) \= \\operatorname{Unframe}(\\widehat X).(NE​,C)=Unframe(X).

Calcule:

M^=AEAD.Dec⁡KE(N^E,C^,ctx).\\widehat M \= \\operatorname{AEAD.Dec}\_{K\_E} (\\widehat N\_E,\\widehat C,\\mathsf{ctx}).M=AEAD.DecKE​​(NE​,C,ctx).

Se a autenticação falhar, retorne ⊥\\bot⊥.

Caso contrário, retorne:

M^.\\widehat M.M.

## **Pseudocódigo**

Plain Text  
1  
Extract\_K(D\_star, ctx):  
2  
R\_hat \<- Regions(D\_star, ctx)  
3  
   
4  
S \<- GenerateSupport(K\_S, D\_star, ctx)  
5  
pi \<- GenerateOrder(K\_O, D\_star, ctx)  
6  
H \<- GenMatrix(K\_H, D\_star, ctx, S)  
7  
   
8  
for each i in S:  
9  
u\_hat\[i\] \<- Read(K\_T, D\_star, R\_hat\[i\])  
10  
   
11  
b\_hat \<- H \* u\_hat mod 2  
12  
X\_hat \<- ECC.Dec(b\_hat)  
13  
   
14  
if X\_hat \== failure:  
15  
return failure  
16  
   
17  
(N\_E, C) \<- Unframe(X\_hat)  
18  
M\_hat \<- AEAD.Dec(K\_E, N\_E, C, ctx)  
19  
   
20  
if M\_hat \== failure:  
21  
return failure  
22  
   
23  
return M\_hat  
Mostrar mais linhas  
---

# **10\. Correção perfeita no modelo ideal**

## **Definição 1\. Correção perfeita**

O esquema ΠTS\\Pi\_{\\mathrm{TS}}ΠTS​ é perfeitamente correto no canal identidade se, para todo:

λ,(K,pp)←KeyGen⁡(1λ),\\lambda,\\quad (K,\\mathsf{pp}) \\leftarrow \\operatorname{KeyGen}(1^\\lambda),λ,(K,pp)←KeyGen(1λ),

todo documento admissível DDD, toda mensagem MMM e todo contexto válido ctx\\mathsf{ctx}ctx:

Pr⁡\[Extract⁡K(Embed⁡K(D,M,ctx),ctx)=M\]=1.\\Pr\\left\[ \\operatorname{Extract}\_K \\left( \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}), \\mathsf{ctx} \\right) \= M \\right\] \=1.Pr\[ExtractK​(EmbedK​(D,M,ctx),ctx)=M\]=1.

A probabilidade é tomada sobre a aleatoriedade de:

* KeyGen⁡\\operatorname{KeyGen}KeyGen;  
* Embed⁡\\operatorname{Embed}Embed;  
* amostragem de ker⁡H\\ker HkerH;  
* realização dos glifos.

## **Teorema de correção ideal**

Suponha que:

1. rank⁡(H)=q\\operatorname{rank}(H)=qrank(H)=q;  
2. Hu0=bHu\_0=bHu0​=b;  
3. v∈ker⁡Hv\\in\\ker Hv∈kerH;  
4. Read⁡(Write⁡(ui))=ui\\operatorname{Read}(\\operatorname{Write}(u\_i))=u\_iRead(Write(ui​))=ui​;  
5. ECC.Dec⁡(ECC.Enc⁡(X))=X\\operatorname{ECC.Dec}(\\operatorname{ECC.Enc}(X))=XECC.Dec(ECC.Enc(X))=X;  
6. a cifra autenticada é correta.

Então:

Extract⁡K(Embed⁡K(D,M,ctx),ctx)=M.\\operatorname{Extract}\_K \\left( \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}), \\mathsf{ctx} \\right) \=M.ExtractK​(EmbedK​(D,M,ctx),ctx)=M.

### **Demonstração**

O codificador produz:

u=u0+v.u=u\_0+v.u=u0​+v.

Logo:

Hu=Hu0+Hv=b+0=b.Hu \= Hu\_0+Hv \= b+0 \= b.Hu=Hu0​+Hv=b+0=b.

Pela correção de leitura:

u^=u.\\widehat u=u.u=u.

Então:

b^=Hu^=Hu=b.\\widehat b=H\\widehat u=Hu=b.b=Hu=Hu=b.

Pela correção do ECC:

ECC.Dec⁡(b)=Frame⁡(NE,C).\\operatorname{ECC.Dec}(b) \= \\operatorname{Frame}(N\_E,C).ECC.Dec(b)=Frame(NE​,C).

Pela correção da cifra autenticada:

AEAD.Dec⁡KE(NE,AEAD.Enc⁡KE(NE,M,ctx),ctx)=M.\\operatorname{AEAD.Dec}\_{K\_E} \\bigl( N\_E, \\operatorname{AEAD.Enc}\_{K\_E}(N\_E,M,\\mathsf{ctx}), \\mathsf{ctx} \\bigr) \= M.AEAD.DecKE​​(NE​,AEAD.EncKE​​(NE​,M,ctx),ctx)=M.

Portanto, a saída é MMM. □\\square□

---

# **11\. Correção sob um canal**

Seja:

W\\mathcal WW

uma distribuição de transformações sobre documentos.

Uma transformação:

W←WW\\leftarrow\\mathcal WW←W

pode representar:

* redimensionamento;  
* compressão;  
* ruído;  
* rasterização;  
* impressão e captura;  
* perda de caracteres.

## **Definição 2\. (W,ε)(\\mathcal W,\\varepsilon)(W,ε)-correção**

O esquema é (W,ε)(\\mathcal W,\\varepsilon)(W,ε)-correto se:

Pr⁡\[Extract⁡K(W(Embed⁡K(D,M,ctx)),ctx)=M\]≥1−ε(λ).\\Pr\\left\[ \\operatorname{Extract}\_K \\left( W( \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}) ), \\mathsf{ctx} \\right) \=M \\right\] \\ge1-\\varepsilon(\\lambda).Pr\[ExtractK​(W(EmbedK​(D,M,ctx)),ctx)=M\]≥1−ε(λ).

Idealmente:

ε(λ)\\varepsilon(\\lambda)ε(λ)

é desprezível.

Na prática, inicialmente será uma taxa experimental, não uma função teoricamente provada.

---

# **12\. O que significa esconder o suporte**

Precisamos separar dois objetivos.

## **Objetivo 1: esconder o documento modificado**

Distinguir:

D⋆D^\\starD⋆

de um documento natural.

Isso é segurança esteganográfica.

## **Objetivo 2: esconder quais regiões são reais**

Mesmo sabendo que o documento contém uma carga, o adversário não deve distinguir:

SKS\_KSK​

de um subconjunto admissível aleatório.

Isso é **indistinguibilidade do suporte**.

O segundo objetivo é mais específico ao mecanismo desenvolvido aqui.

---

# **13\. Jogo básico de indistinguibilidade do suporte**

Defina o jogo:

SuppIndΠ,A(λ).\\mathsf{SuppInd}\_{\\Pi,\\mathcal A}(\\lambda).SuppIndΠ,A​(λ).

O adversário A\\mathcal AA conhece:

* parâmetros públicos;  
* documento;  
* contexto;  
* enumeração das regiões;  
* algoritmo de incorporação;  
* distribuição dos estados;  
* número de regiões reais.

Ele não conhece a chave.

## **Experimento**

### **1\. Preparação**

O desafiante executa:

(K,pp)←KeyGen⁡(1λ).(K,\\mathsf{pp}) \\leftarrow \\operatorname{KeyGen}(1^\\lambda).(K,pp)←KeyGen(1λ).

O adversário escolhe:

(D,M,ctx).(D,M,\\mathsf{ctx}).(D,M,ctx).

### **2\. Dois suportes**

O desafiante calcula o suporte real:

S0=SK(D,ctx).S\_0 \= S\_K(D,\\mathsf{ctx}).S0​=SK​(D,ctx).

Depois amostra um suporte aleatório admissível:

S1←$AdmSupport⁡(D,s),S\_1 \\overset{\\$}{\\leftarrow} \\operatorname{AdmSupport}(D,s),S1​←$AdmSupport(D,s),

uniformemente entre subconjuntos admissíveis de tamanho sss.

### **3\. Bit secreto**

Amostre:

β←${0,1}.\\beta\\overset{\\$}{\\leftarrow}\\{0,1\\}.β←${0,1}.

### **4\. Documento-desafio**

Gere uma matriz:

HβH\_\\betaHβ​

com suporte em SβS\_\\betaSβ​, posto completo e a mesma distribuição estrutural pública.

Produza:

Dβ⋆←EmbedCore⁡(D,M,ctx,Hβ,Sβ).D^\\star\_\\beta \\leftarrow \\operatorname{EmbedCore} (D,M,\\mathsf{ctx},H\_\\beta,S\_\\beta).Dβ⋆​←EmbedCore(D,M,ctx,Hβ​,Sβ​).

Todas as regiões não pertencentes a SβS\_\\betaSβ​ recebem iscas da mesma distribuição marginal.

### **5\. Palpite**

Dê a A\\mathcal AA:

(D,Dβ⋆,ctx,pp).(D,D^\\star\_\\beta,\\mathsf{ctx},\\mathsf{pp}).(D,Dβ⋆​,ctx,pp).

O adversário retorna:

β^∈{0,1}.\\widehat\\beta\\in\\{0,1\\}.β​∈{0,1}.

O jogo retorna 1 se:

β^=β.\\widehat\\beta=\\beta.β​=β.

---

# **14\. Vantagem do adversário**

Defina:

Adv⁡Π,Asupp−ind(λ)=∣Pr⁡\[β^=β\]−12∣.\\operatorname{Adv}^{\\mathrm{supp-ind}}\_{\\Pi,\\mathcal A}(\\lambda) \= \\left| \\Pr\[\\widehat\\beta=\\beta\]-\\frac12 \\right|.AdvΠ,Asupp−ind​(λ)=​Pr\[β​=β\]−21​​.

## **Definição 3\. Indistinguibilidade do suporte**

O esquema possui suporte computacionalmente indistinguível se, para todo adversário probabilístico de tempo polinomial A\\mathcal AA:

Adv⁡Π,Asupp−ind(λ)≤negl⁡(λ).\\operatorname{Adv}^{\\mathrm{supp-ind}}\_{\\Pi,\\mathcal A}(\\lambda) \\le \\operatorname{negl}(\\lambda).AdvΠ,Asupp−ind​(λ)≤negl(λ).

Isto é, sem a chave, o adversário não consegue determinar se o suporte usado foi o conjunto derivado da chave ou um conjunto admissível aleatório melhor que um palpite.

---

# **15\. Problema do jogo básico**

Há uma dificuldade conceitual: se S0S\_0S0​ e S1S\_1S1​ produzem documentos com distribuições visuais diferentes, o jogo será facilmente distinguível.

Portanto, precisamos impor:

Law(Write⁡(Ri,ui)∣i∈S)≈cLaw(Write⁡(Ri,ui)∣i∉S).\\mathsf{Law} \\left( \\operatorname{Write}(R\_i,u\_i) \\mid i\\in S \\right) \\approx\_c \\mathsf{Law} \\left( \\operatorname{Write}(R\_i,u\_i) \\mid i\\notin S \\right).Law(Write(Ri​,ui​)∣i∈S)≈c​Law(Write(Ri​,ui​)∣i∈/S).

Em palavras: uma região real e uma região-isca devem ter distribuições computacionalmente indistinguíveis.

Apenas gerar um bit de isca por PRF não basta se os estados reais tiverem correlações detectáveis.

---

# **16\. Condição de homogeneidade marginal**

Seja:

UirealU\_i^{\\mathrm{real}}Uireal​

o estado de uma região real e:

UiiscaU\_i^{\\mathrm{isca}}Uiisca​

o estado de uma região-isca.

Exigimos:

Uireal≈cUiisca.U\_i^{\\mathrm{real}} \\approx\_c U\_i^{\\mathrm{isca}}.Uireal​≈c​Uiisca​.

Uma forma prática de aproximar isso é garantir:

Pr⁡\[Uireal=0\]=Pr⁡\[Uiisca=0\]=12,\\Pr\[U\_i^{\\mathrm{real}}=0\] \= \\Pr\[U\_i^{\\mathrm{isca}}=0\] \= \\frac12,Pr\[Uireal​=0\]=Pr\[Uiisca​=0\]=21​, Pr⁡\[Uireal=1\]=Pr⁡\[Uiisca=1\]=12.\\Pr\[U\_i^{\\mathrm{real}}=1\] \= \\Pr\[U\_i^{\\mathrm{isca}}=1\] \= \\frac12.Pr\[Uireal​=1\]=Pr\[Uiisca​=1\]=21​.

Entretanto, igualdade marginal não elimina correlações entre regiões. O adversário ainda pode detectar relações como:

Hu=b.Hu=b.Hu=b.

A cifragem da carga e a randomização pelo núcleo devem fazer uuu parecer o mais próximo possível de uma distribuição uniforme no espaço permitido.

---

# **17\. Resultado algébrico útil**

Seja:

H:F2s→F2qH:\\mathbb F\_2^s\\to\\mathbb F\_2^qH:F2s​→F2q​

sobrejetiva.

Para um bbb fixo, a fibra é:

Ub={u:Hu=b}.\\mathcal U\_b \= \\{u:Hu=b\\}.Ub​={u:Hu=b}.

Se:

u0u\_0u0​

é uma solução e:

v←$ker⁡H,v\\overset{\\$}{\\leftarrow}\\ker H,v←$kerH,

então:

u=u0+vu=u\_0+vu=u0​+v

é uniforme sobre Ub\\mathcal U\_bUb​.

### **Demonstração**

A aplicação:

v↦u0+vv\\mapsto u\_0+vv↦u0​+v

é uma bijeção de:

ker⁡H\\ker HkerH

para:

Ub.\\mathcal U\_b.Ub​.

Logo, uniformidade em ker⁡H\\ker HkerH implica uniformidade na fibra. □\\square□

Isso fornece randomização perfeita dentro da síndrome, mas não significa que uuu seja uniforme em todo F2s\\mathbb F\_2^sF2s​.

Se bbb também for computacionalmente indistinguível de uniforme, então a mistura sobre as fibras pode aproximar uma distribuição uniforme sobre o espaço completo.

Essa é uma razão importante para cifrar a carga antes de incorporá-la.

---

# **18\. Jogo forte com consultas adaptativas**

Um adversário real pode observar vários documentos produzidos com a mesma chave.

Defina oráculos:

OEmbed(D,M,ctx)=Embed⁡K(D,M,ctx).\\mathcal O\_{\\mathrm{Embed}}(D,M,\\mathsf{ctx}) \= \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}).OEmbed​(D,M,ctx)=EmbedK​(D,M,ctx).

O adversário pode efetuar consultas adaptativas:

(D1,M1,ctx1),…,(Dt,Mt,ctxt).(D\_1,M\_1,\\mathsf{ctx}\_1),\\ldots, (D\_t,M\_t,\\mathsf{ctx}\_t).(D1​,M1​,ctx1​),…,(Dt​,Mt​,ctxt​).

Para a consulta-desafio, deve apresentar um contexto novo:

ctx⋆∉{ctx1,…,ctxt}.\\mathsf{ctx}^\\star \\notin \\{\\mathsf{ctx}\_1,\\ldots,\\mathsf{ctx}\_t\\}.ctx⋆∈/{ctx1​,…,ctxt​}.

Isso evita que ele peça exatamente a mesma incorporação antes do desafio.

A segurança forte exige que:

Adv⁡Π,Asupp−cda(λ)\\operatorname{Adv}^{\\mathrm{supp-cda}}\_{\\Pi,\\mathcal A}(\\lambda)AdvΠ,Asupp−cda​(λ)

seja desprezível, onde CDA significa ataque de documento escolhido.

---

# **19\. Jogo de recuperação do suporte**

Indistinguibilidade não mede diretamente quantas regiões o adversário consegue identificar.

Defina o suporte real:

S⊆{1,…,m}.S\\subseteq\\{1,\\ldots,m\\}.S⊆{1,…,m}.

O adversário produz uma estimativa:

S^.\\widehat S.S.

Uma medida é:

Overlap⁡(S,S^)=∣S∩S^∣∣S∣.\\operatorname{Overlap}(S,\\widehat S) \= \\frac{|S\\cap\\widehat S|}{|S|}.Overlap(S,S)=∣S∣∣S∩S∣​.

Compare com o desempenho de seleção aleatória.

Se:

∣S∣=s|S|=s∣S∣=s

e o adversário também retorna sss regiões, uma seleção aleatória tem sobreposição esperada:

E\[∣S∩S^∣\]=s2m.\\mathbb E\[|S\\cap\\widehat S|\] \= \\frac{s^2}{m}.E\[∣S∩S∣\]=ms2​.

Logo, a vantagem de recuperação pode ser definida como:

Adv⁡Π,Arec=E\[∣S∩S^∣s\]−sm.\\operatorname{Adv}^{\\mathrm{rec}}\_{\\Pi,\\mathcal A} \= \\mathbb E\\left\[ \\frac{|S\\cap\\widehat S|}{s} \\right\] \- \\frac{s}{m}.AdvΠ,Arec​=E\[s∣S∩S∣​\]−ms​.

Essa definição será útil experimentalmente, mesmo antes de uma prova assintótica.

---

# **20\. Indistinguibilidade esteganográfica**

A indistinguibilidade do suporte não garante que o documento modificado pareça natural.

Defina uma distribuição de documentos naturais:

D←C.D\\leftarrow\\mathcal C.D←C.

O jogo esteganográfico escolhe:

β←${0,1}.\\beta\\overset{\\$}{\\leftarrow}\\{0,1\\}.β←${0,1}.

Se:

β=0,\\beta=0,β=0,

entrega um documento natural ou processado por um algoritmo de cobertura:

D0←CoverSample⁡(C).D\_0\\leftarrow\\operatorname{CoverSample}(\\mathcal C).D0​←CoverSample(C).

Se:

β=1,\\beta=1,β=1,

entrega:

D1←Embed⁡K(D,M,ctx).D\_1 \\leftarrow \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}).D1​←EmbedK​(D,M,ctx).

A vantagem é:

Adv⁡Π,Asteg=∣Pr⁡\[A(D1)=1\]−Pr⁡\[A(D0)=1\]∣.\\operatorname{Adv}^{\\mathrm{steg}}\_{\\Pi,\\mathcal A} \= \\left| \\Pr\[\\mathcal A(D\_1)=1\] \- \\Pr\[\\mathcal A(D\_0)=1\] \\right|.AdvΠ,Asteg​=∣Pr\[A(D1​)=1\]−Pr\[A(D0​)=1\]∣.

O trabalho Provably Secure Steganography formula a segurança esteganográfica em termos de indistinguibilidade computacional e também trata robustez diante de modificações do canal. [\[eprint.iacr.org\]](https://eprint.iacr.org/2002/137), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/3-540-45708-9_6.pdf)

Para reivindicar segurança esteganográfica, será necessário especificar C\\mathcal CC. Sem uma distribuição explícita de documentos normais, a afirmação “o documento é indistinguível do natural” não é matematicamente bem definida.

---

# **21\. Relação entre as propriedades**

As propriedades são independentes:

correc¸a˜o\\centernot  ⟹  suporte indistinguıˊvel;\\text{correção} \\centernot\\implies \\text{suporte indistinguível};correc¸​a˜o\\centernot⟹suporte indistinguıˊvel; suporte indistinguıˊvel\\centernot  ⟹  documento indistinguıˊvel;\\text{suporte indistinguível} \\centernot\\implies \\text{documento indistinguível};suporte indistinguıˊvel\\centernot⟹documento indistinguıˊvel; documento indistinguıˊvel\\centernot  ⟹  confidencialidade da mensagem.\\text{documento indistinguível} \\centernot\\implies \\text{confidencialidade da mensagem}.documento indistinguıˊvel\\centernot⟹confidencialidade da mensagem.

A meta completa é:

correc¸a˜o sob o canal;confidencialidade e integridade via AEAD;indistinguibilidade do suporte;indistinguibilidade esteganograˊfica;robustez contra remoc¸a˜o e reamostragem.\\boxed{ \\begin{aligned} &\\text{correção sob o canal};\\\\ &\\text{confidencialidade e integridade via AEAD};\\\\ &\\text{indistinguibilidade do suporte};\\\\ &\\text{indistinguibilidade esteganográfica};\\\\ &\\text{robustez contra remoção e reamostragem}. \\end{aligned} }​correc¸​a˜o sob o canal;confidencialidade e integridade via AEAD;indistinguibilidade do suporte;indistinguibilidade esteganograˊfica;robustez contra remoc¸​a˜o e reamostragem.​​

---

# **22\. Caminho para uma prova de segurança**

Uma futura prova por híbridos poderia seguir esta sequência.

## **Híbrido G0G\_0G0​**

Execução real:

S=SK,H=HK,u=u0+v.S=S\_K,\\qquad H=H\_K,\\qquad u=u\_0+v.S=SK​,H=HK​,u=u0​+v.

## **Híbrido G1G\_1G1​**

Substitua a KDF e a PRF por funções verdadeiramente aleatórias.

A diferença deveria ser limitada pela vantagem contra as primitivas pseudoaleatórias.

## **Híbrido G2G\_2G2​**

Substitua a carga cifrada por uma cadeia uniforme de mesmo comprimento.

A diferença deveria ser ligada à segurança da cifra autenticada.

## **Híbrido G3G\_3G3​**

Use a uniformidade nas fibras:

u=u0+v,v←ker⁡H.u=u\_0+v, \\qquad v\\leftarrow\\ker H.u=u0​+v,v←kerH.

Mostre que os estados reais têm a distribuição-alvo.

## **Híbrido G4G\_4G4​**

Substitua o suporte derivado por um suporte admissível uniforme.

## **Híbrido G5G\_5G5​**

Substitua regiões reais por iscas de mesma distribuição.

Neste ponto, a visão do adversário deveria independer do suporte.

Mas o passo G3→G4G\_3\\to G\_4G3​→G4​ é justamente a parte não demonstrada. Ele dependerá de como HHH, o suporte, as fibras e os estados topológicos são distribuídos.

---

# **23\. Definição consolidada do esquema**

Podemos resumir:

ΠTS=(KeyGen⁡,Embed⁡,Extract⁡)\\boxed{ \\Pi\_{\\mathrm{TS}} \= ( \\operatorname{KeyGen}, \\operatorname{Embed}, \\operatorname{Extract} ) }ΠTS​=(KeyGen,Embed,Extract)​

com:

KeyGen⁡:1λ→(K,pp),\\operatorname{KeyGen} : 1^\\lambda \\to (K,\\mathsf{pp}),KeyGen:1λ→(K,pp), Embed⁡:(K,D,M,ctx)→D⋆∪{⊥},\\operatorname{Embed} : (K,D,M,\\mathsf{ctx}) \\to D^\\star\\cup\\{\\bot\\},Embed:(K,D,M,ctx)→D⋆∪{⊥}, Extract⁡:(K,D⋆,ctx)→M∪{⊥}.\\operatorname{Extract} : (K,D^\\star,\\mathsf{ctx}) \\to M\\cup\\{\\bot\\}.Extract:(K,D⋆,ctx)→M∪{⊥}.

A equação central é:

Hu=b,Hu=b,Hu=b,

e a randomização é:

u=u0+v,v←ker⁡H.u=u\_0+v, \\qquad v\\leftarrow\\ker H.u=u0​+v,v←kerH.

A realização topológica é:

ui⟼\[ai,di,ui).u\_i \\longmapsto \[a\_i,d\_{i,u\_i}).ui​⟼\[ai​,di,ui​​).

O alçapão é:

TK=(SK,πK,HK,QK).T\_K=(S\_K,\\pi\_K,H\_K,Q\_K).TK​=(SK​,πK​,HK​,QK​).

A correção exige:

Pr⁡\[Extract⁡(Embed⁡(M))=M\]≥1−ε.\\Pr\[\\operatorname{Extract}(\\operatorname{Embed}(M))=M\] \\ge1-\\varepsilon.Pr\[Extract(Embed(M))=M\]≥1−ε.

A privacidade do suporte exige:

Adv⁡Π,Asupp−ind(λ)≤negl⁡(λ).\\operatorname{Adv}^{\\mathrm{supp-ind}}\_{\\Pi,\\mathcal A}(\\lambda) \\le\\operatorname{negl}(\\lambda).AdvΠ,Asupp−ind​(λ)≤negl(λ).

# **Veredicto formal**

O mecanismo já pode ser considerado uma **sintaxe criptográfica bem definida**, mas ainda não uma construção provadamente segura.

O principal ponto matemático aberto é demonstrar que:

View⁡(SK)≈cView⁡(Srand),\\operatorname{View}(S\_K) \\approx\_c \\operatorname{View}(S\_{\\mathrm{rand}}),View(SK​)≈c​View(Srand​),

mesmo após várias consultas adaptativas e considerando correlações produzidas por:

Hu=b.Hu=b.Hu=b.

Esse é o teorema central que diferenciaria um simples esquema de posições secretas de um verdadeiro **alçapão de suporte com segurança formal**.Vou integrar o **alçapão de suporte** como uma camada intermediária coerente entre a divisão da mensagem em blocos e sua realização topológica nos pixels. A arquitetura resultante separa claramente criptografia, codificação algébrica, seleção secreta do espaço portador, topologia e renderização visual.

# **Arquitetura integrada**

A cadeia completa passa a ser:

Mensagem⟶Cifragem autenticada⟶Divisa˜o em blocos⟶Codificac¸a˜o relacional⟶Alc¸apa˜o de suporte⟶Eventos topoloˊgicos locais⟶Pixels dos caracteres⟶Documento portador.\\boxed{ \\begin{aligned} \\text{Mensagem} &\\longrightarrow \\text{Cifragem autenticada}\\\\ &\\longrightarrow \\text{Divisão em blocos}\\\\ &\\longrightarrow \\text{Codificação relacional}\\\\ &\\longrightarrow \\text{Alçapão de suporte}\\\\ &\\longrightarrow \\text{Eventos topológicos locais}\\\\ &\\longrightarrow \\text{Pixels dos caracteres}\\\\ &\\longrightarrow \\text{Documento portador}. \\end{aligned} }Mensagem​⟶Cifragem autenticada⟶Divisa˜o em blocos⟶Codificac¸​a˜o relacional⟶Alc¸​apa˜o de suporte⟶Eventos topoloˊgicos locais⟶Pixels dos caracteres⟶Documento portador.​​

Em forma compacta:

M→AEADC→ECCb→Hu=bu→TKJ→WriteD⋆\\boxed{ M \\xrightarrow{\\mathrm{AEAD}} C \\xrightarrow{\\mathrm{ECC}} b \\xrightarrow{Hu=b} u \\xrightarrow{T\_K} \\mathcal J \\xrightarrow{\\mathrm{Write}} D^\\star }MAEAD​CECC​bHu=b​uTK​​JWrite​D⋆​

onde:

* MMM é a mensagem original;  
* CCC é a carga cifrada e autenticada;  
* bbb é a carga dividida e protegida por correção de erros;  
* uuu é um vetor relacional de estados;  
* TKT\_KTK​ é o alçapão de suporte;  
* J\\mathcal JJ é a coleção de eventos persistentes;  
* D⋆D^\\starD⋆ é o documento final.

A segurança esteganográfica deve ser analisada por indistinguibilidade computacional entre documentos comuns e documentos portadores, seguindo o paradigma estabelecido em Provably Secure Steganography. [\[eprint.iacr.org\]](https://eprint.iacr.org/2002/137), [\[link.springer.com\]](https://link.springer.com/content/pdf/10.1007/3-540-45708-9_6.pdf)

---

# **1\. Camada da mensagem**

A entrada é uma mensagem arbitrária:

M∈{0,1}∗.M\\in\\{0,1\\}^\\ast.M∈{0,1}∗.

Exemplo conceitual:

M=“A reunia˜o foi transferida.”M=\\text{“A reunião foi transferida.”}M=“A reunia˜o foi transferida.”

Antes de qualquer modificação visual, a mensagem recebe uma moldura:

X=Frame⁡(version⁡,length⁡(M),messageID⁡,M).X= \\operatorname{Frame} ( \\operatorname{version}, \\operatorname{length}(M), \\operatorname{messageID}, M ).X=Frame(version,length(M),messageID,M).

Essa moldura permite identificar:

* versão do protocolo;  
* comprimento da mensagem;  
* identificador da transmissão;  
* parâmetros necessários à reconstrução.

---

# **2\. Camada da codificação criptográfica**

A mensagem não deve ser escondida diretamente. Ela deve ser cifrada e autenticada:

C=AEAD.Enc⁡KE(NE,X,ctx),C= \\operatorname{AEAD.Enc}\_{K\_E} (N\_E,X,\\mathsf{ctx}),C=AEAD.EncKE​​(NE​,X,ctx),

onde:

* KEK\_EKE​ é a chave de cifra;  
* NEN\_ENE​ é um nonce único;  
* ctx\\mathsf{ctx}ctx é o contexto autenticado.

O contexto pode conter:

ctx=(docID⁡,fontID⁡,layoutHash⁡,protocolVersion⁡,ND).\\mathsf{ctx} \= ( \\operatorname{docID}, \\operatorname{fontID}, \\operatorname{layoutHash}, \\operatorname{protocolVersion}, N\_D ).ctx=(docID,fontID,layoutHash,protocolVersion,ND​).

O modo GCM, por exemplo, é especificado pelo NIST SP 800-38D como um modo de criptografia autenticada com dados associados. [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), [\[nist.gov\]](https://www.nist.gov/publications/recommendation-block-cipher-modes-operation-galoiscounter-mode-gcm-and-gmac)

Essa camada garante que a topologia não precise proteger sozinha a confidencialidade.

---

# **3\. Camada de correção de erros**

O documento pode sofrer:

* redimensionamento;  
* compressão;  
* alteração de contraste;  
* perda de caracteres;  
* erros de segmentação;  
* imprecisão na leitura dos eventos persistentes.

Por isso, aplicamos um código corretor:

b=ECC.Enc⁡(C).b= \\operatorname{ECC.Enc}(C).b=ECC.Enc(C).

A palavra resultante é:

b=(b1,…,bq)∈F2q.b=(b\_1,\\ldots,b\_q)\\in\\mathbb F\_2^q.b=(b1​,…,bq​)∈F2q​.

Essa é a carga binária que precisará ser representada pelo documento.

---

# **4\. Divisão em blocos**

A palavra bbb é dividida em blocos:

b=b(1)∥b(2)∥⋯∥b(L),b= b^{(1)}\\Vert b^{(2)}\\Vert\\cdots\\Vert b^{(L)},b=b(1)∥b(2)∥⋯∥b(L),

com:

b(ℓ)∈F2r.b^{(\\ell)}\\in\\mathbb F\_2^r.b(ℓ)∈F2r​.

Por exemplo, para r=4r=4r=4:

b=(1011)∥(0010)∥(1110)∥⋯b= (1011)\\Vert(0010)\\Vert(1110)\\Vert\\cdotsb=(1011)∥(0010)∥(1110)∥⋯

Cada bloco não será associado diretamente a um único caractere. Em vez disso, será transformado em uma relação distribuída entre várias regiões.

Essa mudança é importante:

bloco de mensagem≠caractere individual.\\boxed{ \\text{bloco de mensagem} \\ne \\text{caractere individual}. }bloco de mensagem=caractere individual.​

O bloco será uma propriedade coletiva de um grupo de caracteres.

---

# **5\. Espaço público de pixels e regiões**

Considere o documento visível:

D=(γ1,…,γN),D=(\\gamma\_1,\\ldots,\\gamma\_N),D=(γ1​,…,γN​),

onde γj\\gamma\_jγj​ é a jjj-ésima ocorrência de um caractere.

Cada caractere possui uma imagem:

gj:Ωj→\[0,1\].g\_j:\\Omega\_j\\to\[0,1\].gj​:Ωj​→\[0,1\].

Dentro de cada glifo, um algoritmo público identifica regiões admissíveis:

Rj={Rj,1,…,Rj,mj}.\\mathcal R\_j \= \\{R\_{j,1},\\ldots,R\_{j,m\_j}\\}.Rj​={Rj,1​,…,Rj,mj​​}.

O espaço total de regiões é:

R(D)=⋃j=1NRj={R1,…,Rm}.\\mathcal R(D) \= \\bigcup\_{j=1}^{N}\\mathcal R\_j \= \\{R\_1,\\ldots,R\_m\\}.R(D)=j=1⋃N​Rj​={R1​,…,Rm​}.

Chamaremos esse conjunto de **espaço portador disponível**.

Cada região deve ter um identificador canônico:

id⁡(Ri)=(docID⁡,charPosition⁡,character⁡,localRegion⁡,version⁡).\\operatorname{id}(R\_i) \= ( \\operatorname{docID}, \\operatorname{charPosition}, \\operatorname{character}, \\operatorname{localRegion}, \\operatorname{version} ).id(Ri​)=(docID,charPosition,character,localRegion,version).

---

# **6\. O alçapão de suporte**

O alçapão é a estrutura secreta:

TK=(SK,πK,HK,QK)\\boxed{ T\_K= (S\_K,\\pi\_K,H\_K,Q\_K) }TK​=(SK​,πK​,HK​,QK​)​

composta por quatro partes.

## **6.1 Suporte secreto SKS\_KSK​**

Seleciona quais regiões participam das relações reais:

SK⊆R(D).S\_K\\subseteq\\mathcal R(D).SK​⊆R(D).

## **6.2 Ordem secreta πK\\pi\_KπK​**

Determina em que ordem as regiões devem ser interpretadas:

πK:{1,…,s}→SK.\\pi\_K: \\{1,\\ldots,s\\} \\to S\_K.πK​:{1,…,s}→SK​.

## **6.3 Matriz relacional HKH\_KHK​**

Determina quais combinações entre regiões representam a carga:

HK∈F2q×m.H\_K\\in\\mathbb F\_2^{q\\times m}.HK​∈F2q×m​.

## **6.4 Quantizador topológico QKQ\_KQK​**

Determina como um intervalo persistente observado é convertido em estado binário:

QK:Dpers→{0,1,⊥}.Q\_K: \\mathcal D\_{\\mathrm{pers}} \\to \\{0,1,\\bot\\}.QK​:Dpers​→{0,1,⊥}.

Assim, possuir a chave não significa apenas saber “quais pixels ler”.

Significa saber:

1. quais regiões observar;  
2. em que ordem reuni-las;  
3. quais relações calcular;  
4. como interpretar seus eventos topológicos.

---

# **7\. Derivação das chaves**

A partir de uma chave principal:

Kmaster,K\_{\\mathrm{master}},Kmaster​,

derivamos subchaves independentes:

KE=KDF⁡(Kmaster,"encryption",ctx),K\_E \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"encryption"}, \\mathsf{ctx}),KE​=KDF(Kmaster​,"encryption",ctx), KS=KDF⁡(Kmaster,"support",ctx),K\_S \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"support"}, \\mathsf{ctx}),KS​=KDF(Kmaster​,"support",ctx), KO=KDF⁡(Kmaster,"order",ctx),K\_O \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"order"}, \\mathsf{ctx}),KO​=KDF(Kmaster​,"order",ctx), KH=KDF⁡(Kmaster,"relations",ctx),K\_H \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"relations"}, \\mathsf{ctx}),KH​=KDF(Kmaster​,"relations",ctx), KT=KDF⁡(Kmaster,"topology",ctx),K\_T \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"topology"}, \\mathsf{ctx}),KT​=KDF(Kmaster​,"topology",ctx), KD=KDF⁡(Kmaster,"decoys",ctx).K\_D \= \\operatorname{KDF} (K\_{\\mathrm{master}}, \\texttt{"decoys"}, \\mathsf{ctx}).KD​=KDF(Kmaster​,"decoys",ctx).

A NIST SP 800-108 Rev. 1 especifica a derivação de material adicional de chave por funções pseudoaleatórias, incluindo HMAC, CMAC e KMAC. A RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function especifica HKDF como uma construção de extração e expansão de material de chave. [\[nvlpubs.nist.gov\]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-108r1-upd1.pdf), [\[csrc.nist.gov\]](https://csrc.nist.gov/pubs/sp/800/108/r1/final) [\[rfc-editor.org\]](https://www.rfc-editor.org/info/rfc5869/)

---

# **8\. Seleção secreta no espaço de pixels**

Para cada região RiR\_iRi​, calcule:

σi=PRF⁡KS(ctx∥id⁡(Ri)).\\sigma\_i \= \\operatorname{PRF}\_{K\_S} \\left( \\mathsf{ctx} \\Vert \\operatorname{id}(R\_i) \\right).σi​=PRFKS​​(ctx∥id(Ri​)).

Escolha as sss regiões de menor pontuação:

SK=Smallest⁡s{(Ri,σi)}i=1m.S\_K= \\operatorname{Smallest}\_s \\left\\{ (R\_i,\\sigma\_i) \\right\\}\_{i=1}^{m}.SK​=Smallests​{(Ri​,σi​)}i=1m​.

A seleção não deve ocorrer antes da verificação de admissibilidade.

Primeiro:

Radm={Ri:E(Ri)=1},\\mathcal R\_{\\mathrm{adm}} \= \\{R\_i:E(R\_i)=1\\},Radm​={Ri​:E(Ri​)=1},

onde EEE verifica:

E(Ri)=1  ⟺  {Ri cabe no glifo;Ri estaˊ afastada do contorno;Ri admite os dois estados topoloˊgicos;Ri na˜o se sobrepo˜e indevidamente;Ri possui margem de leitura suficiente.E(R\_i)=1 \\iff \\begin{cases} R\_i\\text{ cabe no glifo};\\\\ R\_i\\text{ está afastada do contorno};\\\\ R\_i\\text{ admite os dois estados topológicos};\\\\ R\_i\\text{ não se sobrepõe indevidamente};\\\\ R\_i\\text{ possui margem de leitura suficiente}. \\end{cases}E(Ri​)=1⟺⎩⎨⎧​Ri​ cabe no glifo;Ri​ estaˊ afastada do contorno;Ri​ admite os dois estados topoloˊgicos;Ri​ na˜o se sobrepo˜e indevidamente;Ri​ possui margem de leitura suficiente.​

Depois:

SK⊆Radm.S\_K\\subseteq\\mathcal R\_{\\mathrm{adm}}.SK​⊆Radm​.

---

# **9\. Matriz relacional do alçapão**

O alçapão gera uma matriz:

HK∈F2q×m,H\_K \\in \\mathbb F\_2^{q\\times m},HK​∈F2q×m​,

com:

rank⁡(HK)=q.\\operatorname{rank}(H\_K)=q.rank(HK​)=q.

Cada linha representa uma relação entre regiões.

Se:

u=(u1,…,um)∈F2m,u=(u\_1,\\ldots,u\_m)\\in\\mathbb F\_2^m,u=(u1​,…,um​)∈F2m​,

a carga é:

b=HKu.\\boxed{ b=H\_Ku. }b=HK​u.​

A coordenada bjb\_jbj​ é:

bj=∑i=1mHj,iui(mod2).b\_j \= \\sum\_{i=1}^{m} H\_{j,i}u\_i \\pmod2.bj​=i=1∑m​Hj,i​ui​(mod2).

Portanto, o bit bjb\_jbj​ não pertence a um único pixel. Ele pertence a uma combinação de estados espalhados pelo documento.

Exemplo:

b1=u3+u17+u29(mod2),b\_1=u\_3+u\_{17}+u\_{29}\\pmod2,b1​=u3​+u17​+u29​(mod2), b2=u5+u11+u24+u38(mod2).b\_2=u\_5+u\_{11}+u\_{24}+u\_{38}\\pmod2.b2​=u5​+u11​+u24​+u38​(mod2).

O primeiro bloco pode envolver caracteres nas posições 3, 17 e 29\. O segundo pode envolver outras quatro posições.

---

# **10\. Solução e randomização dos estados**

Dada a carga:

b∈F2q,b\\in\\mathbb F\_2^q,b∈F2q​,

o codificador procura:

u0∈F2mu\_0\\in\\mathbb F\_2^mu0​∈F2m​

tal que:

HKu0=b.H\_Ku\_0=b.HK​u0​=b.

Como HKH\_KHK​ tem posto qqq, a transformação é sobrejetiva e existe solução para todo bbb.

Mas não usamos sempre a mesma solução. Amostramos:

v←$ker⁡HK.v \\overset{\\$}{\\leftarrow} \\ker H\_K.v←$kerHK​.

Depois definimos:

u=u0+v.u=u\_0+v.u=u0​+v.

Como:

HKv=0,H\_Kv=0,HK​v=0,

temos:

HKu=HK(u0+v)=HKu0+HKv=b.H\_Ku \= H\_K(u\_0+v) \= H\_Ku\_0+H\_Kv \= b.HK​u=HK​(u0​+v)=HK​u0​+HK​v=b.

O conjunto de representações da carga é:

Ub=u0+ker⁡HK.\\mathcal U\_b \= u\_0+\\ker H\_K.Ub​=u0​+kerHK​.

Portanto, a mesma mensagem possui diversas representações possíveis no espaço de pixels:

b⟼{u0+v:v∈ker⁡HK}.b \\longmapsto \\{u\_0+v:v\\in\\ker H\_K\\}.b⟼{u0​+v:v∈kerHK​}.

Essa é a primeira randomização estrutural.

---

# **11\. Regiões-isca**

As regiões fora do suporte não devem permanecer canônicas, porque isso revelaria quais posições são reais.

Para:

i∉SK,i\\notin S\_K,i∈/SK​,

defina:

uiisca=PRF⁡KD(ctx∥id⁡(Ri)) mod 2.u\_i^{\\mathrm{isca}} \= \\operatorname{PRF}\_{K\_D} \\left( \\mathsf{ctx} \\Vert \\operatorname{id}(R\_i) \\right) \\bmod2.uiisca​=PRFKD​​(ctx∥id(Ri​))mod2.

Assim, toda região admissível recebe um estado:

ui∈{0,1}.u\_i\\in\\{0,1\\}.ui​∈{0,1}.

A diferença é:

* estados reais participam das relações de HKH\_KHK​;  
* estados-isca não alteram a síndrome.

Isso pode ser implementado impondo:

col⁡i(HK)=0para i∉SK.\\operatorname{col}\_i(H\_K)=0 \\qquad \\text{para }i\\notin S\_K.coli​(HK​)=0para i∈/SK​.

Visualmente, entretanto, regiões reais e iscas devem seguir distribuições semelhantes.

---

# **12\. Transformação dos estados em topologia**

Cada estado local uiu\_iui​ é convertido em um evento persistente.

Escolha:

ai\<di,0\<di,1\<θ.a\_i\<d\_{i,0}\<d\_{i,1}\<\\theta.ai​\<di,0​\<di,1​\<θ.

Defina:

ui=0⟼Ji(0)=\[ai,di,0),u\_i=0 \\longmapsto J\_i^{(0)} \= \[a\_i,d\_{i,0}),ui​=0⟼Ji(0)​=\[ai​,di,0​), ui=1⟼Ji(1)=\[ai,di,1).u\_i=1 \\longmapsto J\_i^{(1)} \= \[a\_i,d\_{i,1}).ui​=1⟼Ji(1)​=\[ai​,di,1​).

O estado controla o instante de morte da classe local:

di=di,ui.d\_i= d\_{i,u\_i}.di​=di,ui​​.

A coleção topológica do documento é:

J(u)=(J1(u1),…,Jm(um)).\\mathcal J(u) \= \\left( J\_1^{(u\_1)}, \\ldots, J\_m^{(u\_m)} \\right).J(u)=(J1(u1​)​,…,Jm(um​)​).

A informação não está na homologia global do caractere. Ela está na evolução local da homologia durante a filtração.

---

# **13\. Transformação da topologia em pixels**

Para cada região RiR\_iRi​, escolha uma configuração cubical local.

## **Estado zero**

Li(0)=\[aiaiaiaidi,0aiaiaiai\].L\_i^{(0)} \= \\begin{bmatrix} a\_i\&a\_i\&a\_i\\\\ a\_i\&d\_{i,0}\&a\_i\\\\ a\_i\&a\_i\&a\_i \\end{bmatrix}.Li(0)​=​ai​ai​ai​​ai​di,0​ai​​ai​ai​ai​​​.

## **Estado um**

Li(1)=\[aiaiaiaidi,1aiaiaiai\].L\_i^{(1)} \= \\begin{bmatrix} a\_i\&a\_i\&a\_i\\\\ a\_i\&d\_{i,1}\&a\_i\\\\ a\_i\&a\_i\&a\_i \\end{bmatrix}.Li(1)​=​ai​ai​ai​​ai​di,1​ai​​ai​ai​ai​​​.

Na filtração:

1. o anel surge em aia\_iai​;  
2. nasce uma classe de H1H\_1H1​;  
3. o pixel central entra em di,uid\_{i,u\_i}di,ui​​;  
4. a classe morre.

Logo:

0⟶H1≅F2⟶0.0 \\longrightarrow H\_1\\cong\\mathbb F\_2 \\longrightarrow 0.0⟶H1​≅F2​⟶0.

O intervalo é:

\[ai,di,ui).\[a\_i,d\_{i,u\_i}).\[ai​,di,ui​​).

Como todos os valores permanecem dentro do limiar do glifo:

ai,di,0,di,1\<θ,a\_i,d\_{i,0},d\_{i,1}\<\\theta,ai​,di,0​,di,1​\<θ,

o suporte global permanece:

Sθ(gu)=Sθ(g0).S\_\\theta(g\_u)=S\_\\theta(g\_{\\mathbf 0}).Sθ​(gu​)=Sθ​(g0​).

Portanto:

Kθ(gu)=Kθ(g0)K\_\\theta(g\_u)=K\_\\theta(g\_{\\mathbf 0})Kθ​(gu​)=Kθ​(g0​)

e:

Hk(Kθ(gu);F2)=Hk(Kθ(g0);F2).H\_k(K\_\\theta(g\_u);\\mathbb F\_2) \= H\_k(K\_\\theta(g\_{\\mathbf0});\\mathbb F\_2).Hk​(Kθ​(gu​);F2​)=Hk​(Kθ​(g0​);F2​).

---

# **14\. Randomização dentro da fibra topológica**

O mesmo intervalo persistente pode ser realizado por diferentes configurações de pixels.

Defina:

Φi:Gi→Di,\\Phi\_i: \\mathcal G\_i \\to \\mathcal D\_i,Φi​:Gi​→Di​,

onde:

* Gi\\mathcal G\_iGi​ é o conjunto de configurações permitidas;  
* Di\\mathcal D\_iDi​ é o espaço de diagramas persistentes locais.

Para o estado uiu\_iui​, a fibra é:

Fi,ui={g∈Gi:QK(Φi(g))=ui}.\\mathcal F\_{i,u\_i} \= \\left\\{ g\\in\\mathcal G\_i: Q\_K(\\Phi\_i(g))=u\_i \\right\\}.Fi,ui​​={g∈Gi​:QK​(Φi​(g))=ui​}.

O codificador escolhe:

gi←$Fi,ui.g\_i \\overset{\\$}{\\leftarrow} \\mathcal F\_{i,u\_i}.gi​←$Fi,ui​​.

Assim:

ui≠uma uˊnica configurac¸a˜o de pixels.u\_i \\ne \\text{uma única configuração de pixels}.ui​=uma uˊnica configurac¸​a˜o de pixels.

Em vez disso:

ui⟼Fi,ui.u\_i \\longmapsto \\mathcal F\_{i,u\_i}.ui​⟼Fi,ui​​.

Isso fornece a segunda randomização.

A primeira ocorre em:

u=u0+v.u=u\_0+v.u=u0​+v.

A segunda ocorre em:

gi←Fi,ui.g\_i\\leftarrow\\mathcal F\_{i,u\_i}.gi​←Fi,ui​​.

Portanto, o mesmo bloco pode produzir documentos visualmente diferentes em duas camadas independentes.

---

# **15\. Documento final**

O documento final é:

D⋆=Render⁡(D,{gi}i=1m).D^\\star \= \\operatorname{Render} \\left( D, \\{g\_i\\}\_{i=1}^{m} \\right).D⋆=Render(D,{gi​}i=1m​).

Externamente, ele contém o texto visível normal.

Internamente, contém:

M→C→b→u→J(u)→{gi}→D⋆.M \\rightarrow C \\rightarrow b \\rightarrow u \\rightarrow \\mathcal J(u) \\rightarrow \\{g\_i\\} \\rightarrow D^\\star.M→C→b→u→J(u)→{gi​}→D⋆.

Podemos expressar sua estrutura como:

D⋆=Texto visıˊvel\[glifos\[eventos persistentes\[relac¸o˜es secretas\[carga cifrada\]\]\]\].\\boxed{ D^\\star \= \\text{Texto visível} \\left\[ \\text{glifos} \\left\[ \\text{eventos persistentes} \\left\[ \\text{relações secretas} \\left\[ \\text{carga cifrada} \\right\] \\right\] \\right\] \\right\]. }D⋆=Texto visıˊvel\[glifos\[eventos persistentes\[relac¸​o˜es secretas\[carga cifrada\]\]\]\].​

---

# **16\. Processo inverso**

O receptor executa:

D⋆⟶J^⟶u^⟶b^⟶C^⟶M^.D^\\star \\longrightarrow \\widehat{\\mathcal J} \\longrightarrow \\widehat u \\longrightarrow \\widehat b \\longrightarrow \\widehat C \\longrightarrow \\widehat M.D⋆⟶J​⟶u⟶b⟶C⟶M.

## **16.1 Reconstrução do suporte**

Usando KSK\_SKS​, o receptor recalcula:

SK.S\_K.SK​.

## **16.2 Reconstrução da ordem**

Usando KOK\_OKO​:

πK.\\pi\_K.πK​.

## **16.3 Reconstrução das relações**

Usando KHK\_HKH​:

HK.H\_K.HK​.

## **16.4 Leitura topológica**

Para cada região real:

u^i=QK(Φi(D⋆)).\\widehat u\_i \= Q\_K \\bigl( \\Phi\_i(D^\\star) \\bigr).ui​=QK​(Φi​(D⋆)).

## **16.5 Recuperação da carga**

b^=HKu^.\\widehat b \= H\_K\\widehat u.b=HK​u.

## **16.6 Correção de erros**

C^=ECC.Dec⁡(b^).\\widehat C \= \\operatorname{ECC.Dec} (\\widehat b).C=ECC.Dec(b).

## **16.7 Verificação e decifragem**

M^=AEAD.Dec⁡KE(C^,ctx).\\widehat M \= \\operatorname{AEAD.Dec}\_{K\_E} (\\widehat C,\\mathsf{ctx}).M=AEAD.DecKE​​(C,ctx).

Se a autenticação falhar:

M^=⊥.\\widehat M=\\bot.M=⊥.

---

# **17\. Algoritmos consolidados**

## **KeyGen⁡\\operatorname{KeyGen}KeyGen**

KeyGen⁡(1λ):\\operatorname{KeyGen}(1^\\lambda):KeyGen(1λ):

1. amostra KmasterK\_{\\mathrm{master}}Kmaster​;  
2. deriva KE,KS,KO,KH,KT,KDK\_E,K\_S,K\_O,K\_H,K\_T,K\_DKE​,KS​,KO​,KH​,KT​,KD​;  
3. fixa parâmetros topológicos e algébricos;  
4. retorna chave e parâmetros públicos.

## **Embed⁡\\operatorname{Embed}Embed**

Embed⁡K(D,M,ctx):\\operatorname{Embed}\_K(D,M,\\mathsf{ctx}):EmbedK​(D,M,ctx):

1. cifra e autentica MMM;  
2. aplica ECC;  
3. divide a carga em blocos;  
4. enumera regiões admissíveis;  
5. gera o suporte SKS\_KSK​;  
6. gera a ordem πK\\pi\_KπK​;  
7. constrói HKH\_KHK​;  
8. resolve HKu0=bH\_Ku\_0=bHK​u0​=b;  
9. amostra v∈ker⁡HKv\\in\\ker H\_Kv∈kerHK​;  
10. calcula u=u0+vu=u\_0+vu=u0​+v;  
11. adiciona estados-isca;  
12. converte estados em eventos persistentes;  
13. escolhe representantes das fibras topológicas;  
14. renderiza D⋆D^\\starD⋆.

## **ExtExtractract⁡\\operatorname{Extract}Extract**

## Extract⁡K(D⋆,ctx):\\operatorname{Extract}\_K(D^\\star,\\mathsf{ctx}):ExtractK​(D⋆,ctx):

1. ## identifica e alinha caracteres;

2. ## enumera regiões;

3. ## reconstrói SK,πK,HK,QKS\_K,\\pi\_K,H\_K,Q\_KSK​,πK​,HK​,QK​;

4. ## calcula diagramas persistentes locais;

5. ## estima u^\\widehat uu;

6. ## calcula b^=HKu^\\widehat b=H\_K\\widehat ub=HK​u;

7. ## corrige erros;

8. ## verifica a autenticação;

9. ## decifra;

10. ## retorna MMM ou ⊥\\bot⊥.

## ---

# **18\. Equação central da construção**

## Toda a arquitetura se concentra em:

## HKu=b\\boxed{ H\_Ku=b }HK​u=b​

## e:

## ui⟷\[ai,di,ui).\\boxed{ u\_i \\longleftrightarrow \[a\_i,d\_{i,u\_i}). }ui​⟷\[ai​,di,ui​​).​

## A primeira equação distribui a informação entre regiões.

## A segunda transforma os estados em fenômenos topológicos observáveis.

## A realização em pixels é:

## \[ai,di,ui)⟼gi∈Fi,ui.\\boxed{ \[a\_i,d\_{i,u\_i}) \\longmapsto g\_i\\in\\mathcal F\_{i,u\_i}. }\[ai​,di,ui​​)⟼gi​∈Fi,ui​​.​

---

# **19\. Onde exatamente está o alçapão**

## Sem a chave, um observador pode encontrar:

## u^1,…,u^m.\\widehat u\_1,\\ldots,\\widehat u\_m.u1​,…,um​.

## Mas ainda desconhece:

* ## quais regiões são reais;

* ## quais são iscas;

* ## qual é a ordem correta;

* ## quais combinações devem ser calculadas;

* ## qual matriz produz a síndrome;

* ## quais parâmetros definem as classes topológicas;

* ## qual parte dos dados corresponde a moldura, ECC e cifra.

## Com a chave, o receptor possui:

## TK=(SK,πK,HK,QK)T\_K=(S\_K,\\pi\_K,H\_K,Q\_K)TK​=(SK​,πK​,HK​,QK​)

## e calcula:

## b=HKQK(DπK(1),…,DπK(s)).b= H\_K Q\_K \\left( D\_{\\pi\_K(1)}, \\ldots, D\_{\\pi\_K(s)} \\right).b=HK​QK​(DπK​(1)​,…,DπK​(s)​).

## Por isso, o alçapão não é um único número. É uma **decomposição secreta do espaço de regiões e relações**.

## ---

# **20\. Correção integrada**

## No canal identidade, suponha:

## Read⁡(Write⁡(ui))=ui.\\operatorname{Read} ( \\operatorname{Write}(u\_i) ) \= u\_i.Read(Write(ui​))=ui​.

## Como:

## u=u0+vu=u\_0+vu=u0​+v

## e:

## v∈ker⁡HK,v\\in\\ker H\_K,v∈kerHK​,

## temos:

## HKu=HKu0+HKv=b.H\_Ku \= H\_Ku\_0+H\_Kv \= b.HK​u=HK​u0​+HK​v=b.

## Portanto:

## ECC.Dec⁡(b)=C\\operatorname{ECC.Dec}(b)=CECC.Dec(b)=C

## e:

## AEAD.Dec⁡KE(C)=M.\\operatorname{AEAD.Dec}\_{K\_E}(C)=M.AEAD.DecKE​​(C)=M.

## Logo:

## Extract⁡K(Embed⁡K(D,M,ctx),ctx)=M.\\boxed{ \\operatorname{Extract}\_K \\left( \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}), \\mathsf{ctx} \\right) \=M. }ExtractK​(EmbedK​(D,M,ctx),ctx)=M.​

## Sob um canal WWW, a meta é:

## Pr⁡\[Extract⁡K(W(Embed⁡K(D,M,ctx)),ctx)=M\]≥1−ε.\\Pr \\left\[ \\operatorname{Extract}\_K \\left( W( \\operatorname{Embed}\_K(D,M,\\mathsf{ctx}) ), \\mathsf{ctx} \\right) \=M \\right\] \\ge1-\\varepsilon.Pr\[ExtractK​(W(EmbedK​(D,M,ctx)),ctx)=M\]≥1−ε.

---

# **21\. Ponto conceitual mais criativo**

## A ideia original deixa de ser:

> ## esconder bits em pixels de caracteres.

## Ela passa a ser:

> ## representar uma mensagem cifrada como uma síndrome algébrica cujas variáveis são eventos de homologia persistente distribuídos entre regiões secretamente selecionadas de glifos, usando o núcleo da matriz relacional e fibras topológicas para criar múltiplas realizações visuais da mesma carga.

## Em símbolos:

## M→C→b→u0+ker⁡HK→∏iFi,ui→D⋆.\\boxed{ M \\to C \\to b \\to u\_0+\\ker H\_K \\to \\prod\_i\\mathcal F\_{i,u\_i} \\to D^\\star. }M→C→b→u0​+kerHK​→i∏​Fi,ui​​→D⋆.​

## Essa expressão reúne todas as camadas:

* ## mensagem;

* ## codificação;

* ## divisão em blocos;

* ## alçapão;

* ## topologia;

* ## pixels;

* ## espaço visual.

# **Síntese final**

## A arquitetura integrada é:

## M→AEADC→ECCb→HKu=bu→TK{ui nas regio˜es secretas}→PH{\[ai,di,ui)}→fibras{gi}→renderizac¸a˜oD⋆.\\boxed{ \\begin{aligned} M &\\xrightarrow{\\mathrm{AEAD}} C\\\\ &\\xrightarrow{\\mathrm{ECC}} b\\\\ &\\xrightarrow{H\_Ku=b} u\\\\ &\\xrightarrow{T\_K} \\{u\_i\\text{ nas regiões secretas}\\}\\\\ &\\xrightarrow{\\mathrm{PH}} \\{\[a\_i,d\_{i,u\_i})\\}\\\\ &\\xrightarrow{\\text{fibras}} \\{g\_i\\}\\\\ &\\xrightarrow{\\text{renderização}} D^\\star. \\end{aligned} }M​AEAD​CECC​bHK​u=b​uTK​​{ui​ nas regio˜es secretas}PH​{\[ai​,di,ui​​)}fibras​{gi​}renderizac¸​a˜o​D⋆.​​

## O alçapão foi inserido exatamente entre os blocos binários e a topologia. Ele decide **onde**, **em que ordem**, **por quais relações** e **com qual interpretação** os blocos serão transformados em eventos persistentes e, finalmente, em pixels.

## 

