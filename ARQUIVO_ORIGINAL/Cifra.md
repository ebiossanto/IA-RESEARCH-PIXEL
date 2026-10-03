A seguir explico o algoritmo de cifragem do **ΔH-KEM** em três níveis: visão intuitiva, sequência matemática e pseudocódigo. Trata-se de uma construção experimental: a confidencialidade vem do KEM e da cifra autenticada, enquanto a camada topológica vincula a mensagem ao contexto, à posição e ao histórico da sessão.

# **1\. Visão geral**

O algoritmo não cifra diretamente a mensagem com uma “deformação topológica”.

Ele realiza esta composição:

mensagem⟶representac¸a˜o topoloˊgica⟶transporte dependente do estado⟶serializac¸a˜o⟶cifra autenticada\\boxed{ \\text{mensagem} \\longrightarrow \\text{representação topológica} \\longrightarrow \\text{transporte dependente do estado} \\longrightarrow \\text{serialização} \\longrightarrow \\text{cifra autenticada} }mensagem⟶representac¸​a˜o topoloˊgica⟶transporte dependente do estado⟶serializac¸​a˜o⟶cifra autenticada​

A sessão começa com um segredo compartilhado obtido por ML-KEM. Desse segredo são derivadas chaves independentes para:

* cifrar a mensagem;  
* produzir o transporte topológico;  
* atualizar o estado;  
* gerar padding;  
* autenticar o contexto e o histórico.

Cada mensagem modifica o estado da sessão. Portanto, duas mensagens idênticas, enviadas em posições ou sessões diferentes, são processadas sob estados diferentes.

---

# **2\. Estado antes da cifragem**

Antes de cifrar o registro jjj, o remetente mantém:

stj−1=(Rj−1,Tj−1,Pj−1,hj−1,j−1,Φj−1).\\mathsf{st}\_{j-1} \= (R\_{j-1},T\_{j-1},P\_{j-1},h\_{j-1},j-1,\\Phi\_{j-1}).stj−1​=(Rj−1​,Tj−1​,Pj−1​,hj−1​,j−1,Φj−1​).

Os componentes são:

* Rj−1R\_{j-1}Rj−1​: chave-raiz da etapa;  
* Tj−1T\_{j-1}Tj−1​: chave usada para gerar o transporte topológico;  
* Pj−1P\_{j-1}Pj−1​: chave ou semente para a política de padding;  
* hj−1h\_{j-1}hj−1​: hash autenticado do histórico;  
* j−1j-1j−1: contador da mensagem anterior;  
* Φj−1\\Phi\_{j-1}Φj−1​: transporte acumulado até a etapa anterior.

O algoritmo de cifragem recebe:

(stj−1,mj,metadataj).(\\mathsf{st}\_{j-1},m\_j,\\mathsf{metadata}\_j).(stj−1​,mj​,metadataj​).

---

# **3\. Etapa 1: avançar o contador**

O contador é incrementado:

j←j+1.j\\leftarrow j+1.j←j+1.

Esse índice identifica a posição lógica da mensagem na sessão.

Ele é usado na derivação das chaves, do transporte, do nonce e dos dados autenticados.

---

# **4\. Etapa 2: gerar o transporte topológico**

O algoritmo calcula:

zj=PRFTj−1("transport"∥ctx∥j∥hj−1).z\_j= \\mathsf{PRF}\_{T\_{j-1}} \\left( \\texttt{"transport"} \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\right).zj​=PRFTj−1​​("transport"∥ctx∥j∥hj−1​).

Aqui:

* PRF\\mathsf{PRF}PRF é uma função pseudoaleatória;  
* ctx\\mathsf{ctx}ctx identifica o contexto da sessão;  
* jjj identifica a posição da mensagem;  
* hj−1h\_{j-1}hj−1​ vincula a transformação a todo o histórico anterior.

A saída zjz\_jzj​ seleciona uma transformação:

ϕj=Select(zj).\\phi\_j=\\mathsf{Select}(z\_j).ϕj​=Select(zj​).

Por exemplo, se houver um conjunto público de geradores

S={s1,…,sr},\\mathcal S=\\{s\_1,\\ldots,s\_r\\},S={s1​,…,sr​},

a função Select\\mathsf{Select}Select pode transformar zjz\_jzj​ em uma composição:

ϕj=si1ε1si2ε2⋯sidεd,\\phi\_j \= s\_{i\_1}^{\\varepsilon\_1} s\_{i\_2}^{\\varepsilon\_2} \\cdots s\_{i\_d}^{\\varepsilon\_d},ϕj​=si1​ε1​​si2​ε2​​⋯sid​εd​​,

com

εi∈{−1,+1}.\\varepsilon\_i\\in\\{-1,+1\\}.εi​∈{−1,+1}.

A composição acumulada é atualizada:

Φj=ϕj∘Φj−1.\\Phi\_j=\\phi\_j\\circ\\Phi\_{j-1}.Φj​=ϕj​∘Φj−1​.

Assim, o transporte da mensagem atual depende de toda a trajetória anterior.

---

# **5\. Etapa 3: codificar a mensagem como objeto topológico**

A mensagem é convertida em uma representação estrutural:

wj=Code(mj).w\_j=\\mathsf{Code}(m\_j).wj​=Code(mj​).

Na primeira versão, baseada em homologia, wjw\_jwj​ pode ser um vetor que representa uma classe de ciclo:

wj∈H1(K;Zp).w\_j\\in H\_1(K;\\mathbb Z\_p).wj​∈H1​(K;Zp​).

Em uma versão futura baseada no grupo fundamental, wjw\_jwj​ pode representar uma classe de homotopia:

wj∈π1(K,v0).w\_j\\in\\pi\_1(K,v\_0).wj​∈π1​(K,v0​).

A função Code\\mathsf{Code}Code precisa ser injetiva no domínio utilizado:

Code(m1)=Code(m2)⟹m1=m2.\\mathsf{Code}(m\_1)=\\mathsf{Code}(m\_2) \\quad\\Longrightarrow\\quad m\_1=m\_2.Code(m1​)=Code(m2​)⟹m1​=m2​.

Também precisa existir uma função inversa:

Decode(Code(m))=m.\\mathsf{Decode}(\\mathsf{Code}(m))=m.Decode(Code(m))=m.

## **Importante**

Essa codificação não é responsável pelo sigilo. Ela transforma a mensagem em um objeto sobre o qual o transporte topológico pode agir.

---

# **6\. Etapa 4: transportar a representação**

O transporte acumulado age sobre o código:

w\~j=(Φj)∗(wj).\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j).wj​=(Φj​)∗​(wj​).

O símbolo (Φj)∗(\\Phi\_j)\_\*(Φj​)∗​ representa a ação induzida de Φj\\Phi\_jΦj​ no espaço usado para codificar a mensagem.

Na versão homológica, isso pode ser uma multiplicação matricial:

w\~j=Sjwj(modp),\\widetilde w\_j=S\_jw\_j\\pmod p,wj​=Sj​wj​(modp),

onde SjS\_jSj​ representa Φj\\Phi\_jΦj​.

A matriz precisa ser invertível:

Sj−1Sj=I(modp).S\_j^{-1}S\_j=I\\pmod p.Sj−1​Sj​=I(modp).

Isso permite que o receptor execute:

wj=Sj−1w\~j(modp).w\_j=S\_j^{-1}\\widetilde w\_j\\pmod p.wj​=Sj−1​wj​(modp).

## **Exemplo simplificado**

Suponha:

wj=(101)w\_j= \\begin{pmatrix} 1\\\\ 0\\\\ 1 \\end{pmatrix}wj​=​101​​

e

Sj=(110011001)(mod2).S\_j= \\begin{pmatrix} 1&1&0\\\\ 0&1&1\\\\ 0&0&1 \\end{pmatrix} \\pmod 2.Sj​=​100​110​011​​(mod2).

Então:

w\~j=Sjwj=(111)(mod2).\\widetilde w\_j \= S\_jw\_j \= \\begin{pmatrix} 1\\\\ 1\\\\ 1 \\end{pmatrix} \\pmod 2.wj​=Sj​wj​=​111​​(mod2).

O receptor utiliza Sj−1S\_j^{-1}Sj−1​ para recuperar o vetor original.

Esse exemplo é apenas ilustrativo. Uma matriz pequena como essa não oferece segurança criptográfica.

---

# **7\. Etapa 5: serializar canonicamente**

O objeto transportado precisa ser convertido em bytes:

xj=CanonicalSerialize(w\~j).x\_j=\\mathsf{CanonicalSerialize}(\\widetilde w\_j).xj​=CanonicalSerialize(wj​).

A serialização precisa ser canônica. Isso significa que um mesmo objeto válido deve possuir uma única representação binária aceita.

Essa exigência evita que duas sequências de bytes diferentes representem o mesmo objeto.

---

# **8\. Etapa 6: aplicar padding**

O comprimento de xjx\_jxj​ pode revelar informações sobre a mensagem. O algoritmo calcula:

ℓpad=PadPolicy(Pj−1,∣xj∣,metadataj).\\ell\_{\\mathrm{pad}} \= \\mathsf{PadPolicy} (P\_{j-1},|x\_j|,\\mathsf{metadata}\_j).ℓpad​=PadPolicy(Pj−1​,∣xj​∣,metadataj​).

Em seguida constrói:

payloadj=EncodeLength(∣xj∣)∥xj∥paddingj.\\mathsf{payload}\_j \= \\mathsf{EncodeLength}(|x\_j|) \\parallel x\_j \\parallel \\mathsf{padding}\_j.payloadj​=EncodeLength(∣xj​∣)∥xj​∥paddingj​.

A política recomendada para a primeira versão é usar registros de comprimento fixo por categoria de mensagem.

Isso reduz o vazamento:

I(Mj;Lj),I(M\_j;L\_j),I(Mj​;Lj​),

onde LjL\_jLj​ é o comprimento observado pelo adversário.

---

# **9\. Etapa 7: derivar uma chave exclusiva para a mensagem**

A chave de cifragem da mensagem jjj é:

Mj=KDF(Rj−1,"message"∥ctx∥j∥hj−1).M\_j= \\mathsf{KDF} \\left( R\_{j-1}, \\texttt{"message"} \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\right).Mj​=KDF(Rj−1​,"message"∥ctx∥j∥hj−1​).

Cada etapa recebe uma chave diferente porque a entrada inclui:

* estado-raiz;  
* contexto;  
* contador;  
* histórico anterior.

A chave MjM\_jMj​ deve ser usada apenas para esse registro.

---

# **10\. Etapa 8: derivar o nonce**

O nonce é calculado de maneira determinística e vinculada à etapa:

Nj=NonceDerive(Mj,ctx,j,hj−1).N\_j= \\mathsf{NonceDerive} (M\_j,\\mathsf{ctx},j,h\_{j-1}).Nj​=NonceDerive(Mj​,ctx,j,hj−1​).

A propriedade essencial é:

(Mj,Nj)(M\_j,N\_j)(Mj​,Nj​)

não pode ser reutilizado para mensagens diferentes.

Se a AEAD exigir nonce único por chave, a política de atualização e persistência de estado deve garantir essa unicidade mesmo após reinicialização ou falha.

---

# **11\. Etapa 9: construir os dados associados**

Os dados associados não são cifrados, mas são autenticados:

ADj=params\_id∥H(ckem)∥ctx∥j∥hj−1∥metadataj.\\mathsf{AD}\_j= \\mathsf{params\\\_id} \\parallel H(c\_{\\mathrm{kem}}) \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\parallel \\mathsf{metadata}\_j.ADj​=params\_id∥H(ckem​)∥ctx∥j∥hj−1​∥metadataj​.

Esses campos vinculam o registro:

* à versão dos parâmetros;  
* ao encapsulamento ML-KEM;  
* à sessão;  
* ao contexto;  
* à posição;  
* ao histórico anterior;  
* aos metadados autorizados.

Se alguém modificar qualquer campo, a verificação da AEAD deverá falhar.

---

# **12\. Etapa 10: cifrar e autenticar**

O ciphertext do registro é:

cj=AEAD.Enc(Mj,Nj,payloadj,ADj).c\_j= \\mathsf{AEAD.Enc} \\left( M\_j, N\_j, \\mathsf{payload}\_j, \\mathsf{AD}\_j \\right).cj​=AEAD.Enc(Mj​,Nj​,payloadj​,ADj​).

Esta é a operação que efetivamente fornece confidencialidade e integridade ao conteúdo.

A transformação topológica acontece antes, mas permanece dentro da proteção da AEAD.

O adversário vê algo semelhante a:

(j,metadataj,cj),(j,\\mathsf{metadata}\_j,c\_j),(j,metadataj​,cj​),

mas não vê diretamente:

wj,w\~j,Φj,Mj.w\_j,\\qquad \\widetilde w\_j,\\qquad \\Phi\_j,\\qquad M\_j.wj​,wj​,Φj​,Mj​.

---

# **13\. Etapa 11: atualizar o hash da transcrição**

Depois de gerar cjc\_jcj​, o histórico é atualizado:

hj=H("transcript"∥hj−1∥j∥H(cj)∥H(metadataj)).h\_j= H\\left( \\texttt{"transcript"} \\parallel h\_{j-1} \\parallel j \\parallel H(c\_j) \\parallel H(\\mathsf{metadata}\_j) \\right).hj​=H("transcript"∥hj−1​∥j∥H(cj​)∥H(metadataj​)).

Isso cria uma cadeia:

h0→h1→h2→⋯h\_0\\rightarrow h\_1\\rightarrow h\_2\\rightarrow\\cdotsh0​→h1​→h2​→⋯

Cada valor depende de tudo que ocorreu anteriormente.

Por isso:

* excluir um registro altera a trajetória;  
* trocar a ordem muda os hashes seguintes;  
* duplicar um registro muda o índice esperado;  
* transportar um registro para outra sessão muda o contexto;  
* modificar metadados muda a transcrição.

---

# **14\. Etapa 12: atualizar as chaves**

As chaves da próxima etapa são derivadas:

Rj=KDF(Rj−1,"step"∥hj∥j),R\_j= \\mathsf{KDF} \\left( R\_{j-1}, \\texttt{"step"} \\parallel h\_j\\parallel j \\right),Rj​=KDF(Rj−1​,"step"∥hj​∥j), Tj=KDF(Tj−1,"transport-step"∥hj∥j),T\_j= \\mathsf{KDF} \\left( T\_{j-1}, \\texttt{"transport-step"} \\parallel h\_j\\parallel j \\right),Tj​=KDF(Tj−1​,"transport-step"∥hj​∥j), Pj=KDF(Pj−1,"pad-step"∥hj∥j).P\_j= \\mathsf{KDF} \\left( P\_{j-1}, \\texttt{"pad-step"} \\parallel h\_j\\parallel j \\right).Pj​=KDF(Pj−1​,"pad-step"∥hj​∥j).

O novo estado é:

stj=(Rj,Tj,Pj,hj,j,Φj).\\mathsf{st}\_j= (R\_j,T\_j,P\_j,h\_j,j,\\Phi\_j).stj​=(Rj​,Tj​,Pj​,hj​,j,Φj​).

As chaves anteriores e os valores temporários devem ser apagados:

Rj−1,Tj−1,Pj−1,Mj,zj.R\_{j-1},T\_{j-1},P\_{j-1},M\_j,z\_j.Rj−1​,Tj−1​,Pj−1​,Mj​,zj​.

Essa evolução pode proteger estados passados contra o comprometimento apenas do estado atual, desde que o apagamento seja efetivo. Ela não garante, sozinha, post-compromise security.

---

# **15\. Pseudocódigo consolidado**

A seguir explico o algoritmo de cifragem do **ΔH-KEM** em três níveis: visão intuitiva, sequência matemática e pseudocódigo. Trata-se de uma construção experimental: a confidencialidade vem do KEM e da cifra autenticada, enquanto a camada topológica vincula a mensagem ao contexto, à posição e ao histórico da sessão.

# **1\. Visão geral**

O algoritmo não cifra diretamente a mensagem com uma “deformação topológica”.

Ele realiza esta composição:

mensagem⟶representac¸a˜o topoloˊgica⟶transporte dependente do estado⟶serializac¸a˜o⟶cifra autenticada\\boxed{ \\text{mensagem} \\longrightarrow \\text{representação topológica} \\longrightarrow \\text{transporte dependente do estado} \\longrightarrow \\text{serialização} \\longrightarrow \\text{cifra autenticada} }mensagem⟶representac¸​a˜o topoloˊgica⟶transporte dependente do estado⟶serializac¸​a˜o⟶cifra autenticada​

A sessão começa com um segredo compartilhado obtido por ML-KEM. Desse segredo são derivadas chaves independentes para:

* cifrar a mensagem;  
* produzir o transporte topológico;  
* atualizar o estado;  
* gerar padding;  
* autenticar o contexto e o histórico.

Cada mensagem modifica o estado da sessão. Portanto, duas mensagens idênticas, enviadas em posições ou sessões diferentes, são processadas sob estados diferentes.

---

# **2\. Estado antes da cifragem**

Antes de cifrar o registro jjj, o remetente mantém:

stj−1=(Rj−1,Tj−1,Pj−1,hj−1,j−1,Φj−1).\\mathsf{st}\_{j-1} \= (R\_{j-1},T\_{j-1},P\_{j-1},h\_{j-1},j-1,\\Phi\_{j-1}).stj−1​=(Rj−1​,Tj−1​,Pj−1​,hj−1​,j−1,Φj−1​).

Os componentes são:

* Rj−1R\_{j-1}Rj−1​: chave-raiz da etapa;  
* Tj−1T\_{j-1}Tj−1​: chave usada para gerar o transporte topológico;  
* Pj−1P\_{j-1}Pj−1​: chave ou semente para a política de padding;  
* hj−1h\_{j-1}hj−1​: hash autenticado do histórico;  
* j−1j-1j−1: contador da mensagem anterior;  
* Φj−1\\Phi\_{j-1}Φj−1​: transporte acumulado até a etapa anterior.

O algoritmo de cifragem recebe:

(stj−1,mj,metadataj).(\\mathsf{st}\_{j-1},m\_j,\\mathsf{metadata}\_j).(stj−1​,mj​,metadataj​).

---

# **3\. Etapa 1: avançar o contador**

O contador é incrementado:

j←j+1.j\\leftarrow j+1.j←j+1.

Esse índice identifica a posição lógica da mensagem na sessão.

Ele é usado na derivação das chaves, do transporte, do nonce e dos dados autenticados.

---

# **4\. Etapa 2: gerar o transporte topológico**

O algoritmo calcula:

zj=PRFTj−1("transport"∥ctx∥j∥hj−1).z\_j= \\mathsf{PRF}\_{T\_{j-1}} \\left( \\texttt{"transport"} \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\right).zj​=PRFTj−1​​("transport"∥ctx∥j∥hj−1​).

Aqui:

* PRF\\mathsf{PRF}PRF é uma função pseudoaleatória;  
* ctx\\mathsf{ctx}ctx identifica o contexto da sessão;  
* jjj identifica a posição da mensagem;  
* hj−1h\_{j-1}hj−1​ vincula a transformação a todo o histórico anterior.

A saída zjz\_jzj​ seleciona uma transformação:

ϕj=Select(zj).\\phi\_j=\\mathsf{Select}(z\_j).ϕj​=Select(zj​).

Por exemplo, se houver um conjunto público de geradores

S={s1,…,sr},\\mathcal S=\\{s\_1,\\ldots,s\_r\\},S={s1​,…,sr​},

a função Select\\mathsf{Select}Select pode transformar zjz\_jzj​ em uma composição:

ϕj=si1ε1si2ε2⋯sidεd,\\phi\_j \= s\_{i\_1}^{\\varepsilon\_1} s\_{i\_2}^{\\varepsilon\_2} \\cdots s\_{i\_d}^{\\varepsilon\_d},ϕj​=si1​ε1​​si2​ε2​​⋯sid​εd​​,

com

εi∈{−1,+1}.\\varepsilon\_i\\in\\{-1,+1\\}.εi​∈{−1,+1}.

A composição acumulada é atualizada:

Φj=ϕj∘Φj−1.\\Phi\_j=\\phi\_j\\circ\\Phi\_{j-1}.Φj​=ϕj​∘Φj−1​.

Assim, o transporte da mensagem atual depende de toda a trajetória anterior.

---

# **5\. Etapa 3: codificar a mensagem como objeto topológico**

A mensagem é convertida em uma representação estrutural:

wj=Code(mj).w\_j=\\mathsf{Code}(m\_j).wj​=Code(mj​).

Na primeira versão, baseada em homologia, wjw\_jwj​ pode ser um vetor que representa uma classe de ciclo:

wj∈H1(K;Zp).w\_j\\in H\_1(K;\\mathbb Z\_p).wj​∈H1​(K;Zp​).

Em uma versão futura baseada no grupo fundamental, wjw\_jwj​ pode representar uma classe de homotopia:

wj∈π1(K,v0).w\_j\\in\\pi\_1(K,v\_0).wj​∈π1​(K,v0​).

A função Code\\mathsf{Code}Code precisa ser injetiva no domínio utilizado:

Code(m1)=Code(m2)⟹m1=m2.\\mathsf{Code}(m\_1)=\\mathsf{Code}(m\_2) \\quad\\Longrightarrow\\quad m\_1=m\_2.Code(m1​)=Code(m2​)⟹m1​=m2​.

Também precisa existir uma função inversa:

Decode(Code(m))=m.\\mathsf{Decode}(\\mathsf{Code}(m))=m.Decode(Code(m))=m.

## **Importante**

Essa codificação não é responsável pelo sigilo. Ela transforma a mensagem em um objeto sobre o qual o transporte topológico pode agir.

---

# **6\. Etapa 4: transportar a representação**

O transporte acumulado age sobre o código:

w\~j=(Φj)∗(wj).\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j).wj​=(Φj​)∗​(wj​).

O símbolo (Φj)∗(\\Phi\_j)\_\*(Φj​)∗​ representa a ação induzida de Φj\\Phi\_jΦj​ no espaço usado para codificar a mensagem.

Na versão homológica, isso pode ser uma multiplicação matricial:

w\~j=Sjwj(modp),\\widetilde w\_j=S\_jw\_j\\pmod p,wj​=Sj​wj​(modp),

onde SjS\_jSj​ representa Φj\\Phi\_jΦj​.

A matriz precisa ser invertível:

Sj−1Sj=I(modp).S\_j^{-1}S\_j=I\\pmod p.Sj−1​Sj​=I(modp).

Isso permite que o receptor execute:

wj=Sj−1w\~j(modp).w\_j=S\_j^{-1}\\widetilde w\_j\\pmod p.wj​=Sj−1​wj​(modp).

## **Exemplo simplificado**

Suponha:

wj=(101)w\_j= \\begin{pmatrix} 1\\\\ 0\\\\ 1 \\end{pmatrix}wj​=​101​​

e

Sj=(110011001)(mod2).S\_j= \\begin{pmatrix} 1&1&0\\\\ 0&1&1\\\\ 0&0&1 \\end{pmatrix} \\pmod 2.Sj​=​100​110​011​​(mod2).

Então:

w\~j=Sjwj=(111)(mod2).\\widetilde w\_j \= S\_jw\_j \= \\begin{pmatrix} 1\\\\ 1\\\\ 1 \\end{pmatrix} \\pmod 2.wj​=Sj​wj​=​111​​(mod2).

O receptor utiliza Sj−1S\_j^{-1}Sj−1​ para recuperar o vetor original.

Esse exemplo é apenas ilustrativo. Uma matriz pequena como essa não oferece segurança criptográfica.

---

# **7\. Etapa 5: serializar canonicamente**

O objeto transportado precisa ser convertido em bytes:

xj=CanonicalSerialize(w\~j).x\_j=\\mathsf{CanonicalSerialize}(\\widetilde w\_j).xj​=CanonicalSerialize(wj​).

A serialização precisa ser canônica. Isso significa que um mesmo objeto válido deve possuir uma única representação binária aceita.

Essa exigência evita que duas sequências de bytes diferentes representem o mesmo objeto.

---

# **8\. Etapa 6: aplicar padding**

O comprimento de xjx\_jxj​ pode revelar informações sobre a mensagem. O algoritmo calcula:

ℓpad=PadPolicy(Pj−1,∣xj∣,metadataj).\\ell\_{\\mathrm{pad}} \= \\mathsf{PadPolicy} (P\_{j-1},|x\_j|,\\mathsf{metadata}\_j).ℓpad​=PadPolicy(Pj−1​,∣xj​∣,metadataj​).

Em seguida constrói:

payloadj=EncodeLength(∣xj∣)∥xj∥paddingj.\\mathsf{payload}\_j \= \\mathsf{EncodeLength}(|x\_j|) \\parallel x\_j \\parallel \\mathsf{padding}\_j.payloadj​=EncodeLength(∣xj​∣)∥xj​∥paddingj​.

A política recomendada para a primeira versão é usar registros de comprimento fixo por categoria de mensagem.

Isso reduz o vazamento:

I(Mj;Lj),I(M\_j;L\_j),I(Mj​;Lj​),

onde LjL\_jLj​ é o comprimento observado pelo adversário.

---

# **9\. Etapa 7: derivar uma chave exclusiva para a mensagem**

A chave de cifragem da mensagem jjj é:

Mj=KDF(Rj−1,"message"∥ctx∥j∥hj−1).M\_j= \\mathsf{KDF} \\left( R\_{j-1}, \\texttt{"message"} \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\right).Mj​=KDF(Rj−1​,"message"∥ctx∥j∥hj−1​).

Cada etapa recebe uma chave diferente porque a entrada inclui:

* estado-raiz;  
* contexto;  
* contador;  
* histórico anterior.

A chave MjM\_jMj​ deve ser usada apenas para esse registro.

---

# **10\. Etapa 8: derivar o nonce**

O nonce é calculado de maneira determinística e vinculada à etapa:

Nj=NonceDerive(Mj,ctx,j,hj−1).N\_j= \\mathsf{NonceDerive} (M\_j,\\mathsf{ctx},j,h\_{j-1}).Nj​=NonceDerive(Mj​,ctx,j,hj−1​).

A propriedade essencial é:

(Mj,Nj)(M\_j,N\_j)(Mj​,Nj​)

não pode ser reutilizado para mensagens diferentes.

Se a AEAD exigir nonce único por chave, a política de atualização e persistência de estado deve garantir essa unicidade mesmo após reinicialização ou falha.

---

# **11\. Etapa 9: construir os dados associados**

Os dados associados não são cifrados, mas são autenticados:

ADj=params\_id∥H(ckem)∥ctx∥j∥hj−1∥metadataj.\\mathsf{AD}\_j= \\mathsf{params\\\_id} \\parallel H(c\_{\\mathrm{kem}}) \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\parallel \\mathsf{metadata}\_j.ADj​=params\_id∥H(ckem​)∥ctx∥j∥hj−1​∥metadataj​.

Esses campos vinculam o registro:

* à versão dos parâmetros;  
* ao encapsulamento ML-KEM;  
* à sessão;  
* ao contexto;  
* à posição;  
* ao histórico anterior;  
* aos metadados autorizados.

Se alguém modificar qualquer campo, a verificação da AEAD deverá falhar.

---

# **12\. Etapa 10: cifrar e autenticar**

O ciphertext do registro é:

cj=AEAD.Enc(Mj,Nj,payloadj,ADj).c\_j= \\mathsf{AEAD.Enc} \\left( M\_j, N\_j, \\mathsf{payload}\_j, \\mathsf{AD}\_j \\right).cj​=AEAD.Enc(Mj​,Nj​,payloadj​,ADj​).

Esta é a operação que efetivamente fornece confidencialidade e integridade ao conteúdo.

A transformação topológica acontece antes, mas permanece dentro da proteção da AEAD.

O adversário vê algo semelhante a:

(j,metadataj,cj),(j,\\mathsf{metadata}\_j,c\_j),(j,metadataj​,cj​),

mas não vê diretamente:

wj,w\~j,Φj,Mj.w\_j,\\qquad \\widetilde w\_j,\\qquad \\Phi\_j,\\qquad M\_j.wj​,wj​,Φj​,Mj​.

---

# **13\. Etapa 11: atualizar o hash da transcrição**

Depois de gerar cjc\_jcj​, o histórico é atualizado:

hj=H("transcript"∥hj−1∥j∥H(cj)∥H(metadataj)).h\_j= H\\left( \\texttt{"transcript"} \\parallel h\_{j-1} \\parallel j \\parallel H(c\_j) \\parallel H(\\mathsf{metadata}\_j) \\right).hj​=H("transcript"∥hj−1​∥j∥H(cj​)∥H(metadataj​)).

Isso cria uma cadeia:

h0→h1→h2→⋯h\_0\\rightarrow h\_1\\rightarrow h\_2\\rightarrow\\cdotsh0​→h1​→h2​→⋯

Cada valor depende de tudo que ocorreu anteriormente.

Por isso:

* excluir um registro altera a trajetória;  
* trocar a ordem muda os hashes seguintes;  
* duplicar um registro muda o índice esperado;  
* transportar um registro para outra sessão muda o contexto;  
* modificar metadados muda a transcrição.

---

# **14\. Etapa 12: atualizar as chaves**

As chaves da próxima etapa são derivadas:

Rj=KDF(Rj−1,"step"∥hj∥j),R\_j= \\mathsf{KDF} \\left( R\_{j-1}, \\texttt{"step"} \\parallel h\_j\\parallel j \\right),Rj​=KDF(Rj−1​,"step"∥hj​∥j), Tj=KDF(Tj−1,"transport-step"∥hj∥j),T\_j= \\mathsf{KDF} \\left( T\_{j-1}, \\texttt{"transport-step"} \\parallel h\_j\\parallel j \\right),Tj​=KDF(Tj−1​,"transport-step"∥hj​∥j), Pj=KDF(Pj−1,"pad-step"∥hj∥j).P\_j= \\mathsf{KDF} \\left( P\_{j-1}, \\texttt{"pad-step"} \\parallel h\_j\\parallel j \\right).Pj​=KDF(Pj−1​,"pad-step"∥hj​∥j).

O novo estado é:

stj=(Rj,Tj,Pj,hj,j,Φj).\\mathsf{st}\_j= (R\_j,T\_j,P\_j,h\_j,j,\\Phi\_j).stj​=(Rj​,Tj​,Pj​,hj​,j,Φj​).

As chaves anteriores e os valores temporários devem ser apagados:

Rj−1,Tj−1,Pj−1,Mj,zj.R\_{j-1},T\_{j-1},P\_{j-1},M\_j,z\_j.Rj−1​,Tj−1​,Pj−1​,Mj​,zj​.

Essa evolução pode proteger estados passados contra o comprometimento apenas do estado atual, desde que o apagamento seja efetivo. Ela não garante, sozinha, post-compromise security.

---

# **15\. Pseudocódigo consolidado**

EncryptRecord(state, message, metadata):  
2  
   
3  
interpretar state como:  
4  
(R, T, P, h, j, Phi)  
5  
   
6  
j \<- j \+ 1  
7  
   
8  
\# Transporte topológico  
9  
z \<- PRF\_T(  
10  
"transport" || ctx || j || h  
11  
)  
12  
   
13  
phi \<- Select(z)  
14  
Phi \<- Compose(phi, Phi)  
15  
   
16  
\# Codificação da mensagem  
17  
w \<- Code(message)  
18  
w\_tilde \<- Action(Phi, w)  
19  
x \<- CanonicalSerialize(w\_tilde)  
20  
   
21  
\# Proteção de comprimento  
22  
pad\_len \<- PadPolicy(P, length(x), metadata)  
23  
   
24  
payload \<-  
25  
EncodeLength(length(x))  
26  
|| x  
27  
|| RandomPadding(pad\_len)  
28  
   
29  
\# Chave exclusiva do registro  
30  
M\_j \<- KDF(  
31  
R,  
32  
"message" || ctx || j || h  
33  
)  
34  
   
35  
nonce \<- NonceDerive(  
36  
M\_j, ctx, j, h  
37  
)  
38  
   
39  
associated\_data \<-  
40  
params\_id  
41  
|| Hash(c\_kem)  
42  
|| ctx  
43  
|| j  
44  
|| h  
45  
|| metadata  
46  
   
47  
\# Cifragem autenticada  
48  
ciphertext \<- AEAD.Encrypt(  
49  
key \= M\_j,  
50  
nonce \= nonce,  
51  
plaintext \= payload,  
52  
associated\_data \= associated\_data  
53  
)  
54  
   
55  
\# Atualização da transcrição  
56  
h\_new \<- Hash(  
57  
"transcript"  
58  
|| h  
59  
|| j  
60  
|| Hash(ciphertext)  
61  
|| Hash(metadata)  
62  
)  
63  
   
64  
\# Evolução do estado  
65  
R\_new \<- KDF(R, "step" || h\_new || j)  
66  
T\_new \<- KDF(T, "transport-step" || h\_new || j)  
67  
P\_new \<- KDF(P, "pad-step" || h\_new || j)  
68  
   
69  
apagar R, T, P, M\_j, z e temporários  
70  
   
71  
new\_state \<-  
72  
(R\_new, T\_new, P\_new, h\_new, j, Phi)  
73  
   
74  
retornar ciphertext, metadata, new\_state

# **Por que o receptor consegue desfazer**

O receptor possui o mesmo segredo de sessão e o mesmo estado anterior. Consequentemente, ele deriva:

ϕj,Φj,Mj,Nj,ADj.\\phi\_j,\\quad \\Phi\_j,\\quad M\_j,\\quad N\_j,\\quad \\mathsf{AD}\_j.ϕj​,Φj​,Mj​,Nj​,ADj​.

Primeiro, verifica e decifra:

payloadj=AEAD.Dec(Mj,Nj,cj,ADj).\\mathsf{payload}\_j= \\mathsf{AEAD.Dec} (M\_j,N\_j,c\_j,\\mathsf{AD}\_j).payloadj​=AEAD.Dec(Mj​,Nj​,cj​,ADj​).

Depois recupera w\~j\\widetilde w\_jwj​ e calcula:

wj=(Φj−1)∗(w\~j).w\_j=(\\Phi\_j^{-1})\_\*(\\widetilde w\_j).wj​=(Φj−1​)∗​(wj​).

Como:

w\~j=(Φj)∗(wj),\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j),wj​=(Φj​)∗​(wj​),

temos:

(Φj−1)∗(w\~j)=(Φj−1)∗(Φj)∗(wj)=wj.(\\Phi\_j^{-1})\_\*(\\widetilde w\_j) \= (\\Phi\_j^{-1})\_\*(\\Phi\_j)\_\*(w\_j) \= w\_j.(Φj−1​)∗​(wj​)=(Φj−1​)∗​(Φj​)∗​(wj​)=wj​.

Finalmente:

mj=Decode(wj).m\_j=\\mathsf{Decode}(w\_j).mj​=Decode(wj​).

---

# **17\. O que cada camada protege**

## **ML-KEM**

Estabelece o segredo inicial da sessão.

## **KDF e PRF**

Derivam chaves independentes e transportes imprevisíveis para quem não conhece o segredo.

## **Transporte topológico**

Vincula a representação da mensagem ao estado, ao contexto, à posição e ao histórico.

## **Padding**

Reduz o vazamento de comprimento.

## **AEAD**

Fornece a confidencialidade e a integridade efetivas do registro.

## **Hash da transcrição**

Vincula os registros em uma sequência autenticada.

## **Atualização das chaves**

Evita usar indefinidamente o mesmo material criptográfico.

---

# **18\. Propriedade estrutural central**

O mesmo conteúdo mmm, enviado em duas posições diferentes, produz:

w\~j=(Φj)∗(Code(m))\\widetilde w\_j=(\\Phi\_j)\_\*(\\mathsf{Code}(m))wj​=(Φj​)∗​(Code(m))

e

w\~k=(Φk)∗(Code(m)).\\widetilde w\_k=(\\Phi\_k)\_\*(\\mathsf{Code}(m)).wk​=(Φk​)∗​(Code(m)).

Em geral:

Φj≠Φk,\\Phi\_j\\neq\\Phi\_k,Φj​=Φk​,

portanto:

w\~j≠w\~k.\\widetilde w\_j\\neq\\widetilde w\_k.wj​=wk​.

Além disso, as chaves de mensagem também diferem:

Mj≠Mk.M\_j\\neq M\_k.Mj​=Mk​.

Assim, a diferenciação ocorre em duas camadas:

1. representação estrutural;  
2. cifragem autenticada.

A primeira é uma propriedade de trajetória. A segunda é a proteção criptográfica propriamente dita.

## **Síntese**

O núcleo da cifragem pode ser resumido por:

cj=AEAD.EncMj(Serialize((Φj)∗(Code(mj)));ADj)\\boxed{ c\_j= \\mathsf{AEAD.Enc}\_{M\_j} \\left( \\mathsf{Serialize} \\left( (\\Phi\_j)\_\*(\\mathsf{Code}(m\_j)) \\right); \\mathsf{AD}\_j \\right) }cj​=AEAD.EncMj​​(Serialize((Φj​)∗​(Code(mj​)));ADj​)​

com:

Φj=ϕj∘Φj−1,\\Phi\_j=\\phi\_j\\circ\\Phi\_{j-1},Φj​=ϕj​∘Φj−1​, ϕj=Select(PRFTj−1(ctx∥j∥hj−1)),\\phi\_j= \\mathsf{Select} \\left( \\mathsf{PRF}\_{T\_{j-1}} (\\mathsf{ctx}\\parallel j\\parallel h\_{j-1}) \\right),ϕj​=Select(PRFTj−1​​(ctx∥j∥hj−1​)),

e:

Mj=KDF(Rj−1,ctx∥j∥hj−1).M\_j= \\mathsf{KDF} (R\_{j-1},\\mathsf{ctx}\\parallel j\\parallel h\_{j-1}).Mj​=KDF(Rj−1​,ctx∥j∥hj−1​).

Essa é a expressão compacta do algoritmo de cifragem ΔH-KEM.

O receptor desfaz a cifragem reconstruindo exatamente o mesmo estado criptográfico do remetente. Primeiro verifica e abre a cifra autenticada; depois aplica o transporte topológico inverso e, por fim, decodifica a classe recuperada na mensagem original.

# **1\. O que o receptor recebe**

Para cada sessão, o receptor recebe inicialmente:

ckem,c\_{\\mathrm{kem}},ckem​,

o ciphertext de encapsulamento de chave.

Para cada registro jjj, recebe:

(cj,metadataj).(c\_j,\\mathsf{metadata}\_j).(cj​,metadataj​).

O receptor também possui:

* a chave secreta de decapsulamento sksksk;  
* o contexto ctx\\mathsf{ctx}ctx;  
* os parâmetros públicos;  
* o estado da sessão anterior stj−1\\mathsf{st}\_{j-1}stj−1​.

---

# **2\. Recuperação do segredo inicial da sessão**

Na abertura da sessão, o receptor executa:

ss=KEM.Decaps(sk,ckem).ss=\\mathsf{KEM.Decaps}(sk,c\_{\\mathrm{kem}}).ss=KEM.Decaps(sk,ckem​).

Se o remetente e o receptor tiverem usado o encapsulamento correspondente, ambos obtêm o mesmo segredo compartilhado ssssss.

A partir dele, o receptor deriva o mesmo material inicial:

(R0,T0,A0,P0)=KDF(ss,H(ckem∥ctx)).(R\_0,T\_0,A\_0,P\_0) \= \\mathsf{KDF} \\left( ss, H(c\_{\\mathrm{kem}}\\parallel\\mathsf{ctx}) \\right).(R0​,T0​,A0​,P0​)=KDF(ss,H(ckem​∥ctx)).

Também calcula:

h0=H("DH-KEM/transcript/v1"∥params\_id∥ckem∥ctx).h\_0= H( \\texttt{"DH-KEM/transcript/v1"} \\parallel \\mathsf{params\\\_id} \\parallel c\_{\\mathrm{kem}} \\parallel \\mathsf{ctx} ).h0​=H("DH-KEM/transcript/v1"∥params\_id∥ckem​∥ctx).

Portanto, remetente e receptor começam com estados iguais:

st0remetente=st0receptor.\\mathsf{st}\_0^{\\mathrm{remetente}} \= \\mathsf{st}\_0^{\\mathrm{receptor}}.st0remetente​=st0receptor​.

Essa sincronização é essencial.

---

# **3\. Estado anterior do receptor**

Antes de abrir o registro jjj, o receptor conserva:

stj−1=(Rj−1,Tj−1,Pj−1,hj−1,j−1,Φj−1).\\mathsf{st}\_{j-1} \= (R\_{j-1},T\_{j-1},P\_{j-1},h\_{j-1},j-1,\\Phi\_{j-1}).stj−1​=(Rj−1​,Tj−1​,Pj−1​,hj−1​,j−1,Φj−1​).

Como essas variáveis foram geradas pelos mesmos algoritmos, elas devem coincidir com o estado usado pelo remetente.

Se os estados não coincidirem, a autenticação do registro falhará.

---

# **4\. Reconstrução do transporte topológico**

O receptor incrementa o contador:

j←j+1.j\\leftarrow j+1.j←j+1.

Em seguida, calcula:

zj=PRFTj−1("transport"∥ctx∥j∥hj−1).z\_j= \\mathsf{PRF}\_{T\_{j-1}} \\left( \\texttt{"transport"} \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\right).zj​=PRFTj−1​​("transport"∥ctx∥j∥hj−1​).

Como possui o mesmo Tj−1T\_{j-1}Tj−1​, contexto, contador e histórico, o receptor obtém o mesmo zjz\_jzj​ do remetente.

Então calcula:

ϕj=Select(zj)\\phi\_j=\\mathsf{Select}(z\_j)ϕj​=Select(zj​)

e atualiza o transporte acumulado:

Φj=ϕj∘Φj−1.\\Phi\_j=\\phi\_j\\circ\\Phi\_{j-1}.Φj​=ϕj​∘Φj−1​.

Assim, o receptor não precisa receber Φj\\Phi\_jΦj​. Ele o reconstrói de forma determinística.

---

# **5\. Derivação da chave da mensagem**

O receptor deriva:

Mj=KDF(Rj−1,"message"∥ctx∥j∥hj−1).M\_j= \\mathsf{KDF} \\left( R\_{j-1}, \\texttt{"message"} \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\right).Mj​=KDF(Rj−1​,"message"∥ctx∥j∥hj−1​).

Como os argumentos são os mesmos usados pelo remetente, a chave resultante é idêntica:

Mjreceptor=Mjremetente.M\_j^{\\mathrm{receptor}} \= M\_j^{\\mathrm{remetente}}.Mjreceptor​=Mjremetente​.

O nonce também é reconstruído:

Nj=NonceDerive(Mj,ctx,j,hj−1).N\_j= \\mathsf{NonceDerive} (M\_j,\\mathsf{ctx},j,h\_{j-1}).Nj​=NonceDerive(Mj​,ctx,j,hj−1​).

Não é necessário enviar o nonce se ele for derivado deterministicamente e sua unicidade estiver garantida.

---

# **6\. Reconstrução dos dados associados**

O receptor calcula:

ADj=params\_id∥H(ckem)∥ctx∥j∥hj−1∥metadataj.\\mathsf{AD}\_j= \\mathsf{params\\\_id} \\parallel H(c\_{\\mathrm{kem}}) \\parallel \\mathsf{ctx} \\parallel j \\parallel h\_{j-1} \\parallel \\mathsf{metadata}\_j.ADj​=params\_id∥H(ckem​)∥ctx∥j∥hj−1​∥metadataj​.

Esses dados não são secretos, mas fazem parte da autenticação.

Se um adversário modificar:

* o contexto;  
* o contador;  
* os metadados;  
* o identificador dos parâmetros;  
* o encapsulamento inicial;  
* o histórico anterior,

o valor de ADj\\mathsf{AD}\_jADj​ reconstruído pelo receptor será diferente daquele usado pelo remetente.

Nesse caso, a abertura autenticada deverá falhar.

---

# **7\. Abertura da cifra autenticada**

O receptor executa:

payloadj=AEAD.Dec(Mj,Nj,cj,ADj).\\mathsf{payload}\_j= \\mathsf{AEAD.Dec} \\left( M\_j, N\_j, c\_j, \\mathsf{AD}\_j \\right).payloadj​=AEAD.Dec(Mj​,Nj​,cj​,ADj​).

Existem dois resultados possíveis.

## **Resultado válido**

A tag é verificada e a AEAD devolve o payload original:

payloadj=EncodeLength(∣xj∣)∥xj∥paddingj.\\mathsf{payload}\_j= \\mathsf{EncodeLength}(|x\_j|) \\parallel x\_j \\parallel \\mathsf{padding}\_j.payloadj​=EncodeLength(∣xj​∣)∥xj​∥paddingj​.

## **Resultado inválido**

A AEAD rejeita o registro.

Nesse caso, o receptor deve:

1. retornar um erro uniforme;  
2. não revelar qual parte falhou;  
3. não atualizar o estado;  
4. apagar valores temporários.

Essa regra evita que mensagens inválidas dessincronizem permanentemente a sessão.

---

# **8\. Remoção do padding e desserialização**

Depois da autenticação, o receptor extrai:

(ℓj,xj,paddingj).(\\ell\_j,x\_j,\\mathsf{padding}\_j).(ℓj​,xj​,paddingj​).

Ele verifica:

ℓj=∣xj∣\\ell\_j=|x\_j|ℓj​=∣xj​∣

e valida o formato do padding.

Depois executa:

w\~j=CanonicalDeserialize(xj).\\widetilde w\_j= \\mathsf{CanonicalDeserialize}(x\_j).wj​=CanonicalDeserialize(xj​).

O objeto w\~j\\widetilde w\_jwj​ é a representação topológica transportada da mensagem.

Na cifragem, o remetente havia calculado:

w\~j=(Φj)∗(wj).\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j).wj​=(Φj​)∗​(wj​).

Agora o receptor precisa desfazer essa ação.

---

# **9\. Aplicação do transporte inverso**

O receptor calcula:

wj=(Φj−1)∗(w\~j).w\_j=(\\Phi\_j^{-1})\_\*(\\widetilde w\_j).wj​=(Φj−1​)∗​(wj​).

Isso funciona porque Φj\\Phi\_jΦj​ é invertível.

Como:

w\~j=(Φj)∗(wj),\\widetilde w\_j=(\\Phi\_j)\_\*(w\_j),wj​=(Φj​)∗​(wj​),

temos:

(Φj−1)∗(w\~j)=(Φj−1)∗((Φj)∗(wj))=(Φj−1∘Φj)∗(wj)=(id⁡)∗(wj)=wj.\\begin{aligned} (\\Phi\_j^{-1})\_\*(\\widetilde w\_j) &= (\\Phi\_j^{-1})\_\* \\left( (\\Phi\_j)\_\*(w\_j) \\right)\\\\ &= (\\Phi\_j^{-1}\\circ\\Phi\_j)\_\*(w\_j)\\\\ &= (\\operatorname{id})\_\*(w\_j)\\\\ &= w\_j. \\end{aligned}(Φj−1​)∗​(wj​)​=(Φj−1​)∗​((Φj​)∗​(wj​))=(Φj−1​∘Φj​)∗​(wj​)=(id)∗​(wj​)=wj​.​

Essa é a parte matemática que desfaz a deformação ou o transporte estrutural.

---

# **10\. Caso matricial**

Na versão baseada em homologia, o transporte pode ser representado por uma matriz invertível:

w\~j=Sjwj(modp).\\widetilde w\_j=S\_jw\_j\\pmod p.wj​=Sj​wj​(modp).

O receptor calcula:

wj=Sj−1w\~j(modp).w\_j=S\_j^{-1}\\widetilde w\_j\\pmod p.wj​=Sj−1​wj​(modp).

Substituindo o valor recebido:

Sj−1w\~j=Sj−1Sjwj=Iwj=wj(modp).\\begin{aligned} S\_j^{-1}\\widetilde w\_j &= S\_j^{-1}S\_jw\_j\\\\ &= Iw\_j\\\\ &= w\_j \\pmod p. \\end{aligned}Sj−1​wj​​=Sj−1​Sj​wj​=Iwj​=wj​(modp).​

## **Exemplo simplificado**

Considere, módulo 2:

Sj=(110011001).S\_j= \\begin{pmatrix} 1&1&0\\\\ 0&1&1\\\\ 0&0&1 \\end{pmatrix}.Sj​=​100​110​011​​.

A inversa é:

Sj−1=(111011001)(mod2).S\_j^{-1}= \\begin{pmatrix} 1&1&1\\\\ 0&1&1\\\\ 0&0&1 \\end{pmatrix} \\pmod 2.Sj−1​=​100​110​111​​(mod2).

Se o receptor recupera:

w\~j=(111),\\widetilde w\_j= \\begin{pmatrix} 1\\\\ 1\\\\ 1 \\end{pmatrix},wj​=​111​​,

então:

wj=Sj−1w\~j=(101)(mod2).w\_j= S\_j^{-1}\\widetilde w\_j \= \\begin{pmatrix} 1\\\\ 0\\\\ 1 \\end{pmatrix} \\pmod 2.wj​=Sj−1​wj​=​101​​(mod2).

Ele recupera exatamente o código original.

---

# **11\. Decodificação da mensagem**

Depois de recuperar wjw\_jwj​, o receptor executa:

mj=Decode(wj).m\_j=\\mathsf{Decode}(w\_j).mj​=Decode(wj​).

A correção da codificação exige:

Decode(Code(m))=m.\\mathsf{Decode}(\\mathsf{Code}(m))=m.Decode(Code(m))=m.

Como o remetente começou com:

wj=Code(mj),w\_j=\\mathsf{Code}(m\_j),wj​=Code(mj​),

o receptor obtém:

Decode(wj)=Decode(Code(mj))=mj.\\mathsf{Decode}(w\_j) \= \\mathsf{Decode}(\\mathsf{Code}(m\_j)) \= m\_j.Decode(wj​)=Decode(Code(mj​))=mj​.

Se wjw\_jwj​ não pertencer ao conjunto de códigos válidos, o receptor rejeita o registro.

---

# **12\. Verificação estrutural opcional**

Se a construção utilizar uma síndrome homológica interna, o payload também contém:

σj=Bj\[w\~j\](modp).\\sigma\_j=B\_j\[\\widetilde w\_j\]\\pmod p.σj​=Bj​\[wj​\](modp).

O receptor recalcula:

σj′=Bj\[w\~j\](modp)\\sigma'\_j=B\_j\[\\widetilde w\_j\]\\pmod pσj′​=Bj​\[wj​\](modp)

e verifica:

σj′=?σj.\\sigma'\_j\\stackrel{?}{=}\\sigma\_j.σj′​=?σj​.

Essa verificação pode detectar:

* corrupção interna;  
* falha de estado;  
* erro de implementação;  
* alteração causada por falha de hardware.

Ela não substitui a AEAD.

---

# **13\. Atualização da transcrição**

Depois de recuperar e validar a mensagem, o receptor calcula:

hj=H("transcript"∥hj−1∥j∥H(cj)∥H(metadataj)).h\_j= H\\left( \\texttt{"transcript"} \\parallel h\_{j-1} \\parallel j \\parallel H(c\_j) \\parallel H(\\mathsf{metadata}\_j) \\right).hj​=H("transcript"∥hj−1​∥j∥H(cj​)∥H(metadataj​)).

Esse valor deve ser exatamente igual ao calculado pelo remetente.

Se o ciphertext e os metadados forem iguais, então:

hjreceptor=hjremetente.h\_j^{\\mathrm{receptor}} \= h\_j^{\\mathrm{remetente}}.hjreceptor​=hjremetente​.

---

# **14\. Atualização das chaves**

O receptor deriva os próximos estados:

Rj=KDF(Rj−1,"step"∥hj∥j),R\_j= \\mathsf{KDF} \\left( R\_{j-1}, \\texttt{"step"} \\parallel h\_j \\parallel j \\right),Rj​=KDF(Rj−1​,"step"∥hj​∥j), Tj=KDF(Tj−1,"transport-step"∥hj∥j),T\_j= \\mathsf{KDF} \\left( T\_{j-1}, \\texttt{"transport-step"} \\parallel h\_j \\parallel j \\right),Tj​=KDF(Tj−1​,"transport-step"∥hj​∥j), Pj=KDF(Pj−1,"pad-step"∥hj∥j).P\_j= \\mathsf{KDF} \\left( P\_{j-1}, \\texttt{"pad-step"} \\parallel h\_j \\parallel j \\right).Pj​=KDF(Pj−1​,"pad-step"∥hj​∥j).

O novo estado é:

stj=(Rj,Tj,Pj,hj,j,Φj).\\mathsf{st}\_j= (R\_j,T\_j,P\_j,h\_j,j,\\Phi\_j).stj​=(Rj​,Tj​,Pj​,hj​,j,Φj​).

A partir desse ponto, remetente e receptor continuam sincronizados.

---

# **15\. Atualização transacional**

A atualização do estado deve ser atômica.

O receptor primeiro calcula um estado provisório:

stj′.\\mathsf{st}'\_j.stj′​.

Somente depois de todas as verificações terem sido bem-sucedidas ele confirma:

stj←stj′.\\mathsf{st}\_j\\leftarrow\\mathsf{st}'\_j.stj​←stj′​.

Se ocorrer falha em qualquer etapa:

stj←stj−1.\\mathsf{st}\_j\\leftarrow\\mathsf{st}\_{j-1}.stj​←stj−1​.

Isso evita que um ciphertext inválido faça o receptor avançar enquanto o remetente permanece no estado anterior.

---

# **16\. Pseudocódigo completo**

DecryptRecord(state, ciphertext, metadata):  
2  
   
3  
interpretar state como:  
4  
(R, T, P, h, j, Phi)  
5  
   
6  
j\_candidate \<- j \+ 1  
7  
   
8  
\# Reconstruir o transporte  
9  
z \<- PRF\_T(  
10  
"transport"  
11  
|| ctx  
12  
|| j\_candidate  
13  
|| h  
14  
)  
15  
   
16  
phi \<- Select(z)  
17  
Phi\_candidate \<- Compose(phi, Phi)  
18  
   
19  
\# Reconstruir a chave e o nonce  
20  
M\_j \<- KDF(  
21  
R,  
22  
"message"  
23  
|| ctx  
24  
|| j\_candidate  
25  
|| h  
26  
)  
27  
   
28  
nonce \<- NonceDerive(  
29  
M\_j,  
30  
ctx,  
31  
j\_candidate,  
32  
h  
33  
)  
34  
   
35  
associated\_data \<-  
36  
params\_id  
37  
|| Hash(c\_kem)  
38  
|| ctx  
39  
|| j\_candidate  
40  
|| h  
41  
|| metadata  
42  
   
43  
\# Autenticar e abrir  
44  
payload \<- AEAD.Decrypt(  
45  
key \= M\_j,  
46  
nonce \= nonce,  
47  
ciphertext \= ciphertext,  
48  
associated\_data \= associated\_data  
49  
)  
50  
   
51  
se AEAD falhar:  
52  
apagar temporários  
53  
retornar ERRO  
54  
não alterar state  
55  
   
56  
\# Interpretar o payload  
57  
(encoded\_length, x, padding) \<- Parse(payload)  
58  
   
59  
se formato, comprimento ou padding forem inválidos:  
60  
apagar temporários  
61  
retornar o mesmo ERRO  
62  
não alterar state  
63  
   
64  
\# Recuperar a representação transportada  
65  
w\_tilde \<- CanonicalDeserialize(x)  
66  
   
67  
se a desserialização falhar:  
68  
apagar temporários  
69  
retornar o mesmo ERRO  
70  
não alterar state  
71  
   
72  
\# Desfazer o transporte  
73  
w \<- InverseAction(Phi\_candidate, w\_tilde)  
74  
   
75  
\# Recuperar a mensagem  
76  
message \<- Decode(w)  
77  
   
78  
se Decode falhar:  
79  
apagar temporários  
80  
retornar o mesmo ERRO  
81  
não alterar state  
82  
   
83  
\# Calcular o novo histórico  
84  
h\_new \<- Hash(  
85  
"transcript"  
86  
|| h  
87  
|| j\_candidate  
88  
|| Hash(ciphertext)  
89  
|| Hash(metadata)  
90  
)  
91  
   
92  
\# Evoluir as chaves  
93  
R\_new \<- KDF(  
94  
R,  
95  
"step" || h\_new || j\_candidate  
96  
)  
97  
   
98  
T\_new \<- KDF(  
99  
T,  
100  
"transport-step" || h\_new || j\_candidate  
101  
)  
102  
   
103  
P\_new \<- KDF(  
104  
P,  
105  
"pad-step" || h\_new || j\_candidate  
106  
)  
107  
   
108  
new\_state \<-  
109  
(R\_new,  
110  
T\_new,  
111  
P\_new,  
112  
h\_new,  
113  
j\_candidate,  
114  
Phi\_candidate)  
115  
   
116  
apagar R, T, P, M\_j, z e outros temporários antigos  
117  
   
118  
confirmar new\_state atomicamente  
119  
   
120  
retornar message, new\_state

# **17\. Por que um adversário não consegue fazer o mesmo**

O adversário pode conhecer:

* o algoritmo;  
* os parâmetros;  
* o conjunto de transformações;  
* o ciphertext;  
* os metadados públicos;  
* o contexto público.

Mas não conhece o segredo compartilhado ssssss. Portanto, não consegue reconstruir corretamente:

Rj,Tj,Mj,Φj.R\_j,\\quad T\_j,\\quad M\_j,\\quad \\Phi\_j.Rj​,Tj​,Mj​,Φj​.

Sem MjM\_jMj​, não consegue abrir a AEAD.

Sem Φj−1\\Phi\_j^{-1}Φj−1​, não consegue aplicar o transporte inverso correto, mesmo que obtivesse a representação interna por algum outro meio.

Contudo, a segurança principal continua sendo atribuída ao KEM, à derivação de chaves e à AEAD. O transporte topológico deve ser entendido como uma camada estrutural adicional, não como substituto dessas primitivas.

# **18\. Expressão compacta da decifragem**

A operação completa pode ser resumida por:

mj=Decode((Φj−1)∗\[Deserialize(AEAD.DecMj(cj;ADj))\])\\boxed{ m\_j= \\mathsf{Decode} \\left( (\\Phi\_j^{-1})\_\* \\left\[ \\mathsf{Deserialize} \\left( \\mathsf{AEAD.Dec}\_{M\_j} (c\_j;\\mathsf{AD}\_j) \\right) \\right\] \\right) }mj​=Decode((Φj−1​)∗​\[Deserialize(AEAD.DecMj​​(cj​;ADj​))\])​

Em palavras:

1. reconstruir a chave;  
2. autenticar o registro;  
3. abrir a cifra;  
4. desserializar o objeto transportado;  
5. aplicar a transformação inversa;  
6. decodificar a mensagem;  
7. atualizar o estado somente se tudo estiver correto.

eptor **não precisa receber o nonce**. Ele o recalcula deterministicamente com os mesmos dados secretos e públicos usados pelo remetente: a chave exclusiva da mensagem, o contexto, o contador e o hash da transcrição anterior.

## **1\. Fórmula recomendada**

Primeiro, o receptor deriva a chave da mensagem:

Mj=KDF⁡ ⁣(Rj−1,"DeltaH/message"∥ctx∥Encode⁡(j)∥hj−1).M\_j= \\operatorname{KDF}\\\!\\left( R\_{j-1}, \\texttt{"DeltaH/message"} \\parallel \\mathsf{ctx} \\parallel \\operatorname{Encode}(j) \\parallel h\_{j-1} \\right).Mj​=KDF(Rj−1​,"DeltaH/message"∥ctx∥Encode(j)∥hj−1​).

Depois deriva o nonce:

Nj=Trunc⁡n(KDF⁡ ⁣(Mj,"DeltaH/nonce"∥sessionID∥Encode⁡(j)∥hj−1)),N\_j= \\operatorname{Trunc}\_{n} \\left( \\operatorname{KDF}\\\!\\left( M\_j, \\texttt{"DeltaH/nonce"} \\parallel \\mathsf{sessionID} \\parallel \\operatorname{Encode}(j) \\parallel h\_{j-1} \\right) \\right),Nj​=Truncn​(KDF(Mj​,"DeltaH/nonce"∥sessionID∥Encode(j)∥hj−1​)),

onde:

* MjM\_jMj​ é a chave exclusiva do registro;  
* sessionID\\mathsf{sessionID}sessionID identifica unicamente a sessão;  
* jjj é o contador do registro;  
* hj−1h\_{j-1}hj−1​ é o hash da transcrição anterior;  
* nnn é o tamanho de nonce exigido pela AEAD;  
* Trunc⁡n\\operatorname{Trunc}\_nTruncn​ seleciona exatamente nnn bytes.

Se a AEAD adotada exigir nonce de 12 bytes, por exemplo:

Nj=Trunc⁡12(⋯ ).N\_j= \\operatorname{Trunc}\_{12}(\\cdots).Nj​=Trunc12​(⋯).

## **2\. Por que os dois lados obtêm o mesmo nonce**

Antes de processar o registro jjj, remetente e receptor possuem, se estiverem sincronizados:

Rj−1(S)=Rj−1(R),R\_{j-1}^{(S)}=R\_{j-1}^{(R)},Rj−1(S)​=Rj−1(R)​, hj−1(S)=hj−1(R),h\_{j-1}^{(S)}=h\_{j-1}^{(R)},hj−1(S)​=hj−1(R)​, j(S)=j(R),j^{(S)}=j^{(R)},j(S)=j(R),

e o mesmo identificador de sessão.

Como a KDF é determinística, entradas iguais produzem saídas iguais:

Mj(S)=Mj(R)M\_j^{(S)}=M\_j^{(R)}Mj(S)​=Mj(R)​

e, consequentemente,

Nj(S)=Nj(R).N\_j^{(S)}=N\_j^{(R)}.Nj(S)​=Nj(R)​.

O receptor, portanto, consegue reconstruir o nonce sem que ele seja transmitido.

---

## **3\. Sequência executada pelo receptor**

O receptor realiza:

j\_candidate \<- contador\_atual \+ 1  
2  
   
3  
M\_j \<- KDF(  
4  
R\_anterior,  
5  
"DeltaH/message"  
6  
|| contexto  
7  
|| Encode(j\_candidate)  
8  
|| hash\_anterior  
9  
)  
10  
   
11  
nonce\_completo \<- KDF(  
12  
M\_j,  
13  
"DeltaH/nonce"  
14  
|| session\_id  
15  
|| Encode(j\_candidate)  
16  
|| hash\_anterior  
17  
)  
18  
   
19  
nonce \<- primeiros nonce\_length bytes de nonce\_completo

Em seguida, usa o nonce para abrir a cifra:  
payload \<- AEAD.Decrypt(  
2  
key \= M\_j,  
3  
nonce \= nonce,  
4  
ciphertext \= ciphertext,  
5  
associated\_data \= AD\_j  
6  
)

## **De onde vem o identificador da sessão**

Uma definição possível é:

sessionID=H("DeltaH/session/v1"∥H(ckem)∥ctx∥paramsID).\\mathsf{sessionID} \= H\\left( \\texttt{"DeltaH/session/v1"} \\parallel H(c\_{\\mathrm{kem}}) \\parallel \\mathsf{ctx} \\parallel \\mathsf{paramsID} \\right).sessionID=H("DeltaH/session/v1"∥H(ckem​)∥ctx∥paramsID).

Assim, o identificador fica ligado a:

* encapsulamento inicial;  
* contexto da comunicação;  
* versão dos parâmetros;  
* domínio específico do protocolo.

Remetente e receptor conseguem calculá-lo de forma independente.

---

## **5\. Por que incluir o contador**

O contador garante diferenciação entre registros:

j1≠j2⟹Nj1≠Nj2j\_1\\neq j\_2 \\quad\\Longrightarrow\\quad N\_{j\_1}\\neq N\_{j\_2}j1​=j2​⟹Nj1​​=Nj2​​

salvo uma colisão da função de derivação.

Mesmo que duas mensagens sejam iguais, seus contadores serão diferentes:

m1=m2,j1≠j2.m\_1=m\_2, \\qquad j\_1\\neq j\_2.m1​=m2​,j1​=j2​.

Assim, elas usam estados, chaves e nonces diferentes.

---

## **6\. Por que incluir o histórico**

O componente hj−1h\_{j-1}hj−1​ vincula o nonce à trajetória da sessão.

Considere duas sessões ou dois históricos que chegam ao mesmo contador:

j(A)=j(B),j^{(A)}=j^{(B)},j(A)=j(B),

mas:

hj−1(A)≠hj−1(B).h\_{j-1}^{(A)}\\neq h\_{j-1}^{(B)}.hj−1(A)​=hj−1(B)​.

Então os nonces derivados serão diferentes, salvo colisão:

Nj(A)≠Nj(B).N\_j^{(A)}\\neq N\_j^{(B)}.Nj(A)​=Nj(B)​.

Isso impede que o contador isolado represente toda a identidade criptográfica do registro.

---

## **7\. O nonce é secreto?**

Não necessariamente.

Em cifras autenticadas, o nonce normalmente precisa ser **único para determinada chave**, mas não precisa ser secreto. No ΔH-KEM, ele é derivado de dados secretos principalmente para que:

* não precise ser transmitido;  
* fique vinculado ao estado;  
* seja reproduzível pelo receptor;  
* não dependa de um gerador aleatório a cada registro.

O sigilo do conteúdo vem da chave MjM\_jMj​, não do segredo do nonce.

---

## **8\. Condição crítica: não reutilizar chave e nonce**

A propriedade essencial é nunca repetir:

(Mj,Nj).(M\_j,N\_j).(Mj​,Nj​).

O maior risco não é dois nonces iguais sob chaves diferentes. O risco crítico é reutilizar o mesmo nonce com a mesma chave.

Por isso, o sistema precisa impedir:

* restauração de um estado antigo;  
* reutilização do mesmo contador;  
* clonagem concorrente da sessão;  
* repetição de uma chave de mensagem;  
* atualização parcial após falha.

---

## **9\. Como evitar reutilização após falha**

O receptor deve tratar a decifragem como uma transação.

### **Antes da validação**

Calcula tudo em um estado provisório:

stjtemp.\\mathsf{st}\_{j}^{\\mathrm{temp}}.stjtemp​.

### **Se a AEAD rejeitar**

Descarta o estado provisório:

st←stj−1.\\mathsf{st}\\leftarrow\\mathsf{st}\_{j-1}.st←stj−1​.

### **Se tudo for válido**

Confirma atomicamente:

st←stj.\\mathsf{st}\\leftarrow\\mathsf{st}\_{j}.st←stj​.

O estado não pode ser parcialmente atualizado.

---

## **10\. Um detalhe importante sobre mensagens fora de ordem**

Na versão estrita, o receptor espera exatamente:

j=jatual+1.j=j\_{\\mathrm{atual}}+1.j=jatual​+1.

Se chegar uma mensagem correspondente a j+2j+2j+2, ele não deve avançar cegamente.

Uma versão com entrega fora de ordem precisaria manter uma janela de estados ou chaves candidatos:

{Mj+1,Mj+2,…,Mj+W}.\\{M\_{j+1},M\_{j+2},\\ldots,M\_{j+W}\\}.{Mj+1​,Mj+2​,…,Mj+W​}.

Isso aumenta bastante a complexidade e deve ser tratado como extensão separada.

---

## **11\. Alternativa ainda mais simples**

Como o projeto deriva uma chave diferente para cada registro, seria possível usar um nonce fixo:

Nj=0n,N\_j=0^n,Nj​=0n,

desde que fosse rigorosamente garantido que:

Mi≠Mjparai≠j.M\_i\\neq M\_j \\quad\\text{para}\\quad i\\neq j.Mi​=Mj​parai=j.

Contudo, essa alternativa torna qualquer repetição acidental de chave mais perigosa. A derivação explícita do nonce com contador, sessão e histórico oferece defesa adicional contra falhas de implementação.

## **Fórmula consolidada**

A definição mais clara para a especificação é:

Nj=Trunc⁡n\[KDF⁡(Mj,"DeltaH/nonce/v1"∥sessionID∥EncodeUInt64⁡(j)∥hj−1)\]\\boxed{ N\_j= \\operatorname{Trunc}\_{n} \\left\[ \\operatorname{KDF} \\left( M\_j, \\texttt{"DeltaH/nonce/v1"} \\parallel \\mathsf{sessionID} \\parallel \\operatorname{EncodeUInt64}(j) \\parallel h\_{j-1} \\right) \\right\] }Nj​=Truncn​\[KDF(Mj​,"DeltaH/nonce/v1"∥sessionID∥EncodeUInt64(j)∥hj−1​)\]​

O receptor calcula esse valor antes de abrir o ciphertext. Se estiver no estado correto, obterá exatamente o nonce empregado pelo remetente. Se contexto, contador, sessão ou histórico estiverem incorretos, derivará outro nonce e a autenticação da AEAD falhará.

Para garantir a segurança do nonce no ΔH-KEM, não basta gerar um valor aparentemente aleatório. É necessário provar e testar que o mesmo par **chave AEAD \+ nonce** nunca será reutilizado, inclusive após falhas, reinicializações, concorrência ou rollback.

# **1\. Invariante fundamental**

A condição central é:

i≠j⟹(Ki,Ni)≠(Kj,Nj)\\boxed{ i\\neq j \\Longrightarrow (K\_i,N\_i)\\neq(K\_j,N\_j) }i=j⟹(Ki​,Ni​)=(Kj​,Nj​)​

Ou, equivalentemente:

Ki=Kj∧i≠j⟹Ni≠Nj.K\_i=K\_j\\land i\\neq j \\Longrightarrow N\_i\\neq N\_j.Ki​=Kj​∧i=j⟹Ni​=Nj​.

Para AES-GCM, reutilizar o mesmo nonce com a mesma chave e plaintexts distintos compromete a confidencialidade e também a proteção de autenticidade e integridade daquela chave. [\[rfcinfo.com\]](https://rfcinfo.com/rfc-5116/5-1-1-nonce-reuse/)

Portanto, “nonce seguro” significa principalmente:

1. tamanho correto para a AEAD;  
2. formação sem ambiguidades;  
3. unicidade sob cada chave;  
4. resistência operacional a rollback;  
5. separação entre sessões e direções;  
6. encerramento seguro antes de overflow.

---

# **2\. Estratégia recomendada para o ΔH-KEM**

A estratégia mais segura para o protótipo é combinar:

* chave nova por registro;  
* nonce derivado deterministicamente;  
* identificador único de sessão;  
* direção separada;  
* época persistente;  
* contador monotônico;  
* hash da transcrição;  
* atualização transacional do estado.

A fórmula proposta é:

Mj=HKDF-Expand⁡(Rj−1,infojM,LM),M\_j= \\operatorname{HKDF\\text{-}Expand} \\left( R\_{j-1}, \\mathsf{info}^{M}\_j, L\_M \\right),Mj​=HKDF-Expand(Rj−1​,infojM​,LM​),

onde:

infojM=EncodeCanonical("DeltaH/message/v1",sessionID,direction,epoch,j,hj−1).\\mathsf{info}^{M}\_j= \\mathsf{EncodeCanonical} \\left( \\texttt{"DeltaH/message/v1"}, \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j, h\_{j-1} \\right).infojM​=EncodeCanonical("DeltaH/message/v1",sessionID,direction,epoch,j,hj−1​).

E o nonce:

Nj=HKDF-Expand⁡(Mj,infojN,LN)\\boxed{ N\_j= \\operatorname{HKDF\\text{-}Expand} \\left( M\_j, \\mathsf{info}^{N}\_j, L\_N \\right) }Nj​=HKDF-Expand(Mj​,infojN​,LN​)​

com:

infojN=EncodeCanonical("DeltaH/nonce/v1",sessionID,direction,epoch,j,hj−1).\\mathsf{info}^{N}\_j= \\mathsf{EncodeCanonical} \\left( \\texttt{"DeltaH/nonce/v1"}, \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j, h\_{j-1} \\right).infojN​=EncodeCanonical("DeltaH/nonce/v1",sessionID,direction,epoch,j,hj−1​).

A RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function especifica HKDF como uma KDF baseada em HMAC, organizada em etapas de extração e expansão. [\[rfc-editor.org\]](https://www.rfc-editor.org/info/rfc5869/)

## **Observação importante**

A KDF deve produzir exatamente o tamanho exigido:

∣Nj∣=LN.|N\_j|=L\_N.∣Nj​∣=LN​.

É melhor solicitar diretamente LNL\_NLN​ bytes à interface da KDF do que gerar uma saída arbitrária e truncá-la informalmente.

---

# **3\. Por que cada componente é necessário**

## **3.1 `sessionID`**

Impede colisões entre sessões:

sessionIDA≠sessionIDB.\\mathsf{sessionID}\_A\\neq\\mathsf{sessionID}\_B.sessionIDA​=sessionIDB​.

Uma definição apropriada é:

sessionID=H(EncodeCanonical("DeltaH/session/v1",suiteID,H(pkR),H(ckem),ctx,initiatorID,responderID)).\\mathsf{sessionID} \= H\\left( \\mathsf{EncodeCanonical} \\left( \\texttt{"DeltaH/session/v1"}, \\mathsf{suiteID}, H(pk\_R), H(c\_{\\mathrm{kem}}), \\mathsf{ctx}, \\mathsf{initiatorID}, \\mathsf{responderID} \\right) \\right).sessionID=H(EncodeCanonical("DeltaH/session/v1",suiteID,H(pkR​),H(ckem​),ctx,initiatorID,responderID)).

Mesmo que duas sessões usem o mesmo contador, terão identificadores diferentes.

## **3.2 Direção**

Devem existir domínios separados:

direction=0paraS→R,\\mathsf{direction}=0 \\quad\\text{para}\\quad S\\to R,direction=0paraS→R, direction=1paraR→S.\\mathsf{direction}=1 \\quad\\text{para}\\quad R\\to S.direction=1paraR→S.

Isso impede que o registro 10 enviado e o registro 10 recebido usem o mesmo material.

As cadeias de chaves também devem ser distintas:

R0S→R≠R0R→S.R\_0^{S\\to R}\\neq R\_0^{R\\to S}.R0S→R​=R0R→S​.

## **3.3 Época**

A época identifica uma geração da sessão:

epoch=0,1,2,…\\mathsf{epoch}=0,1,2,\\ldotsepoch=0,1,2,…

Ela deve mudar quando:

* houver novo encapsulamento;  
* a sessão for restaurada de forma não confiável;  
* o contador estiver próximo do limite;  
* o sistema não puder garantir a continuidade do estado;  
* houver renovação deliberada das chaves.

## **3.4 Contador**

O contador identifica a posição dentro da época:

j=0,1,2,…j=0,1,2,\\ldotsj=0,1,2,…

Ele deve:

* aumentar monotonicamente;  
* nunca ser reutilizado na mesma época;  
* possuir largura fixa;  
* provocar encerramento antes de overflow.

## **3.5 Hash da transcrição**

O valor:

hj−1h\_{j-1}hj−1​

vincula o nonce à história anterior da sessão. Isso faz duas trajetórias diferentes produzirem derivações diferentes, mesmo que cheguem ao mesmo número de sequência.

---

# **4\. Não dependa apenas de aleatoriedade**

Gerar um nonce aleatório em cada mensagem parece simples, mas obriga o sistema a controlar a probabilidade de colisão e os limites da AEAD.

Para um protocolo stateful como o ΔH-KEM, é preferível uma formação determinística a partir de campos que o sistema consegue controlar:

Nj=F(sessionID,direction,epoch,j,hj−1).N\_j=F(\\mathsf{sessionID},\\mathsf{direction},\\mathsf{epoch},j,h\_{j-1}).Nj​=F(sessionID,direction,epoch,j,hj−1​).

A RFC 5116: An Interface and Algorithms for Authenticated Encryption inclui requisitos para geração de nonces e uma formação recomendada de nonce. [\[rfc-editor.org\]](https://www.rfc-editor.org/info/rfc5116/)

Entretanto, a formação exata precisa respeitar a AEAD escolhida. Não se deve assumir que as regras de uma AEAD valem automaticamente para outra.

---

# **5\. O verdadeiro risco: rollback**

Mesmo uma fórmula matematicamente injetiva falha se o dispositivo restaurar um estado antigo.

Considere um estado salvo:

(R41,epoch=3,j=41,h41).(R\_{41},\\mathsf{epoch}=3,j=41,h\_{41}).(R41​,epoch=3,j=41,h41​).

O sistema cifra o registro 42 e avança. Depois ocorre uma falha e o armazenamento volta ao estado 41\.

Na próxima operação, ele poderá recalcular:

M42M\_{42}M42​

e:

N42.N\_{42}.N42​.

Nesse caso, haverá repetição completa:

(M42,N42).(M\_{42},N\_{42}).(M42​,N42​).

Portanto, o principal problema não está na fórmula. Está na persistência do estado.

---

# **6\. Reserva transacional do contador**

O processo de envio deve ser transacional:

1\. carregar estado confirmado;  
2  
2\. reservar atomicamente o próximo contador;  
3  
3\. marcar o contador como consumido;  
4  
4\. derivar chave e nonce;  
5  
5\. cifrar;  
6  
6\. persistir ciphertext ou um identificador dele;  
7  
7\. confirmar o novo estado;  
8  
8\. apagar chave e estado anteriores.  
Mostrar mais linhas

## **Regra conservadora**

Depois que um contador foi reservado para cifragem, ele deve ser considerado consumido, mesmo se não houver certeza de que o ciphertext foi transmitido.

É mais seguro perder um número de sequência do que reutilizar um par chave-nonce.

---

# **7\. Persistência antes da transmissão**

A ordem segura é:

reservar→cifrar→persistir→transmitir.\\text{reservar} \\to \\text{cifrar} \\to \\text{persistir} \\to \\text{transmitir}.reservar→cifrar→persistir→transmitir.

Não:

cifrar→transmitir→persistir.\\text{cifrar} \\to \\text{transmitir} \\to \\text{persistir}.cifrar→transmitir→persistir.

Na segunda ordem, uma queda depois da transmissão e antes da persistência faz o dispositivo esquecer que o nonce já foi usado.

Uma estratégia ainda mais forte confirma em uma única transação:

(novo estado,H(cj),callIDj).(\\mathsf{novo\\ estado},H(c\_j),\\mathsf{callID}\_j).(novo estado,H(cj​),callIDj​).

---

# **8\. Identificador único de invocação**

Defina:

callIDj=H(suiteID∥sessionID∥direction∥epoch∥j).\\mathsf{callID}\_j= H\\left( \\mathsf{suiteID} \\parallel \\mathsf{sessionID} \\parallel \\mathsf{direction} \\parallel \\mathsf{epoch} \\parallel j \\right).callIDj​=H(suiteID∥sessionID∥direction∥epoch∥j).

O armazenamento deve garantir:

callIDi=callIDj⟹i=j.\\mathsf{callID}\_i=\\mathsf{callID}\_j \\Longrightarrow i=j.callIDi​=callIDj​⟹i=j.

Antes de cifrar, o sistema verifica se o `callID` já foi consumido.

Isso não substitui a unicidade do nonce, mas ajuda a detectar erros de estado.

---

# **9\. Proteção externa contra rollback**

Se o adversário puder restaurar uma imagem completa do dispositivo, inclusive banco de dados, contador e lista de `callID`, a máquina local não terá como saber que voltou no tempo.

É necessário pelo menos um mecanismo externo:

* contador monotônico protegido por hardware;  
* armazenamento antirrollback;  
* log remoto autenticado;  
* checkpoint assinado;  
* testemunha externa;  
* renovação da época após reinicialização insegura.

Conclusão importante:

seguranc¸a do nonce eˊ parcialmente uma propriedade do sistema\\boxed{ \\text{segurança do nonce é parcialmente uma propriedade do sistema} }seguranc¸​a do nonce eˊ parcialmente uma propriedade do sistema​

e não apenas da criptografia.

---

# **10\. Concorrência**

Duas threads não podem ler simultaneamente:

j=100j=100j=100

e ambas decidir usar:

j+1=101.j+1=101.j+1=101.

A reserva precisa ser atômica:

Plain Text  
1  
BEGIN TRANSACTION  
2  
   
3  
estado \<- carregar\_para\_atualizacao(session\_id, direction)  
4  
   
5  
novo\_contador \<- estado.contador \+ 1  
6  
   
7  
se novo\_contador excede o limite:  
8  
abortar época  
Mostrar mais linhas

A operação necessita de exclusão mútua, compare-and-swap ou transação equivalente.

---

# **11\. Overflow**

Se jjj for um inteiro de 64 bits, o sistema não deve permitir retorno a zero.

Antes do limite:

Plain Text  
1  
se sequence \== MAX\_SEQUENCE:  
2  
encerrar época  
3  
realizar novo encapsulamento  
4  
derivar nova sessionID ou nova epoch  
Mostrar mais linhas

A mesma regra vale para `epoch`.

Nunca:

Plain Text  
1  
sequence \<- (sequence \+ 1\) mod 2^64  
Mostrar mais linhas

Esse comportamento produziria reutilização futura.

---

# **12\. Separação de domínio**

Não use a mesma chamada de KDF para chave, nonce e transporte.

Use rótulos distintos:

Plain Text  
1  
"DeltaH/message/v1"  
2  
"DeltaH/nonce/v1"  
3  
"DeltaH/transport/v1"  
4  
"DeltaH/padding/v1"  
5  
"DeltaH/root/S-to-R/v1"  
6  
"DeltaH/root/R-to-S/v1"  
Mostrar mais linhas

Assim, mesmo com os mesmos demais campos:

Expand(K,"message"∥X)≠Expand(K,"nonce"∥X)\\mathsf{Expand}(K,\\texttt{"message"}\\parallel X) \\neq \\mathsf{Expand}(K,\\texttt{"nonce"}\\parallel X)Expand(K,"message"∥X)=Expand(K,"nonce"∥X)

salvo colisão criptograficamente desprezível na modelagem adotada.

---

# **13\. Codificação canônica**

Não monte a entrada da KDF por concatenação ambígua.

Errado:

Plain Text  
1  
info \= context || epoch || sequence  
Mostrar mais linhas

Melhor:

Plain Text  
1  
info \=  
2  
label\_com\_tamanho  
3  
|| context\_com\_tamanho  
4  
|| uint32\_be(epoch)  
5  
|| uint64\_be(sequence)  
6  
|| transcript\_hash\_fixo  
Mostrar mais linhas

Cada campo deve ter:

* tipo;  
* comprimento;  
* ordem;  
* endianess;  
* faixa válida;  
* regra de rejeição.

---

# **14\. Nonce transmitido ou implícito?**

## **Nonce implícito**

O receptor o reconstrói.

Vantagens:

* reduz o registro;  
* vincula o nonce ao estado;  
* impede que o emissor aceite um nonce arbitrário da rede.

Desvantagem:

* perda de sincronização impede a abertura.

## **Nonce explícito**

É incluído no cabeçalho autenticado.

Vantagens:

* facilita diagnóstico e entrega fora de ordem.

Desvantagem:

* ainda precisa ser verificado contra sessão, época e contador;  
* não elimina o risco de reutilização pelo emissor.

Para o primeiro protótipo estrito, o nonce implícito é coerente com a máquina de estados.

---

# **15\. Defesa adicional com AEAD resistente a mau uso**

Uma AEAD resistente a reutilização de nonce pode reduzir a gravidade de uma falha operacional. A RFC 8452: AES-GCM-SIV: Nonce Misuse-Resistant Authenticated Encryption especifica algoritmos resistentes a mau uso de nonce, descritos como não falhando catastroficamente quando um nonce é repetido. O próprio documento é Informational e afirma que seus resultados podem não ser adequados para implantação em todos os contextos. [\[rfc-editor.org\]](https://www.rfc-editor.org/info/rfc8452/)

Isso deve ser entendido como defesa em profundidade, não autorização para repetir nonces.

Mesmo com resistência a mau uso:

* repetições podem revelar igualdade de mensagens ou outros padrões, conforme a construção;  
* disponibilidade e compatibilidade da biblioteca precisam ser avaliadas;  
* a política de unicidade continua obrigatória;  
* os limites específicos do algoritmo continuam valendo.

---

# **16\. Testes obrigatórios**

## **Teste de unicidade**

Gerar muitos registros de laboratório e verificar:

Plain Text  
1  
assert len(set(key\_id, nonce)) \== total\_de\_registros  
Mostrar mais linhas

Esse teste detecta colisões na execução testada, mas não substitui a prova estrutural.

## **Teste de concorrência**

Executar vários emissores concorrentes sobre a mesma sessão e confirmar:

Plain Text  
1  
todos os sequence são distintos  
2  
todos os callID são distintos  
3  
todos os pares (key\_id, nonce) são distintos  
Mostrar mais linhas

## **Teste de falha**

Injetar queda após cada etapa:

1. após reservar;  
2. após derivar;  
3. após cifrar;  
4. após persistir;  
5. após transmitir;  
6. antes de confirmar.

Em nenhuma recuperação o par anterior pode reaparecer.

## **Teste de rollback**

Restaurar snapshots antigos e verificar se o sistema:

* detecta o retrocesso;  
* inicia nova época;  
* ou se recusa a cifrar.

## **Teste de direções**

Para mesmos `epoch` e `sequence`:

NjS→R≠NjR→SN\_j^{S\\to R}\\neq N\_j^{R\\to S}NjS→R​=NjR→S​

ou, pelo menos:

KjS→R≠KjR→S.K\_j^{S\\to R}\\neq K\_j^{R\\to S}.KjS→R​=KjR→S​.

## **Teste de sessão**

Duas sessões com a mesma mensagem e contador devem ter:

sessionIDA≠sessionIDB\\mathsf{sessionID}\_A\\neq\\mathsf{sessionID}\_BsessionIDA​=sessionIDB​

e, consequentemente, materiais derivados diferentes.

---

# **17\. Pseudocódigo recomendado**

ReserveAndEncrypt(state\_store, message, metadata):  
2  
   
3  
tx \<- state\_store.begin\_transaction()  
4  
   
5  
state \<- tx.load\_for\_update(  
6  
session\_id,  
7  
direction  
8  
)  
9  
   
10  
if state.sequence \== MAX\_SEQUENCE:  
11  
tx.abort()  
12  
return REKEY\_REQUIRED  
13  
   
14  
sequence \<- state.sequence \+ 1  
15  
   
16  
call\_id \<- Hash(  
17  
suite\_id  
18  
|| session\_id  
19  
|| direction  
20  
|| EncodeUInt32(state.epoch)  
21  
|| EncodeUInt64(sequence)  
22  
)  
23  
   
24  
if tx.was\_consumed(call\_id):  
25  
tx.abort()  
26  
return STATE\_ROLLBACK  
27  
   
28  
tx.mark\_consumed(call\_id)  
29  
   
30  
message\_key \<- HKDF\_Expand(  
31  
state.root\_key,  
32  
EncodeCanonical(  
33  
"DeltaH/message/v1",  
34  
session\_id,  
35  
direction,  
36  
state.epoch,  
37  
sequence,  
38  
state.transcript\_hash  
39  
),  
40  
AEAD\_KEY\_LENGTH  
41  
)  
42  
   
43  
nonce \<- HKDF\_Expand(  
44  
message\_key,  
45  
EncodeCanonical(  
46  
"DeltaH/nonce/v1",  
47  
session\_id,  
48  
direction,  
49  
state.epoch,  
50  
sequence,  
51  
state.transcript\_hash  
52  
),  
53  
AEAD\_NONCE\_LENGTH  
54  
)  
55  
   
56  
associated\_data \<- EncodeCanonical(  
57  
version,  
58  
Hash(suite\_id),  
59  
session\_id,  
60  
direction,  
61  
state.epoch,  
62  
sequence,  
63  
state.transcript\_hash,  
64  
Hash(metadata),  
65  
Hash(kem\_ciphertext)  
66  
)  
67  
   
68  
ciphertext \<- AEAD\_Encrypt(  
69  
message\_key,  
70  
nonce,  
71  
message,  
72  
associated\_data  
73  
)  
74  
   
75  
next\_state \<- AdvanceState(  
76  
state,  
77  
sequence,  
78  
ciphertext,  
79  
metadata  
80  
)  
81  
   
82  
tx.store\_output\_hash(  
83  
call\_id,  
84  
Hash(ciphertext)  
85  
)  
86  
   
87  
tx.store\_next\_state(next\_state)  
88  
tx.commit()  
89  
   
90  
erase(message\_key)  
91  
erase(nonce)  
92  
   
93  
transmit(  
94  
header,  
95  
metadata,  
96  
ciphertext  
97  
)

# **18\. Propriedade que deve ser provada**

A especificação precisa demonstrar o seguinte lema.

## **Lema de unicidade de invocação**

Suponha que:

1. `sessionID` seja único entre sessões;  
2. as direções usem domínios distintos;  
3. `epoch` nunca diminua dentro da mesma sessão;  
4. `sequence` seja estritamente crescente dentro de cada época;  
5. a codificação seja injetiva;  
6. as reservas persistam atomicamente;  
7. não ocorra rollback não detectado.

Então duas operações distintas não usam a mesma entrada completa de derivação.

Consequentemente, sob o comportamento esperado da KDF:

(Mi,Ni)≠(Mj,Nj)(M\_i,N\_i)\\neq(M\_j,N\_j)(Mi​,Ni​)=(Mj​,Nj​)

para operações distintas.

## **Limitação**

O item 7 não é garantido apenas por matemática. Ele depende do armazenamento e do ambiente de execução.

# **Conclusão**

A segurança do nonce no ΔH-KEM deve ser construída em quatro camadas:

derivac¸a˜o canoˆnica+separac¸a˜o de domıˊnios+contador transacional+protec¸a˜o contra rollback\\boxed{ \\text{derivação canônica} \+ \\text{separação de domínios} \+ \\text{contador transacional} \+ \\text{proteção contra rollback} }derivac¸​a˜o canoˆnica+separac¸​a˜o de domıˊnios+contador transacional+protec¸​a˜o contra rollback​

A fórmula criptográfica é apenas a primeira parte. A garantia real surge quando o sistema também assegura que sessão, direção, época e contador nunca retornem a uma combinação já consumida.

A reserva transacional deve garantir que cada número de sequência seja atribuído **uma única vez e gravado em armazenamento durável antes da cifragem**. A solução mais segura não mantém uma transação aberta durante a operação criptográfica: primeiro reserva e confirma o contador, depois cifra, e finalmente registra o resultado em uma segunda transação.

O PostgreSQL: Transactions descreve transações como operações atômicas, nas quais todas as alterações acontecem ou nenhuma acontece, e afirma que uma transação concluída é registrada em armazenamento permanente antes de ser reportada como concluída. [\[postgresql.org\]](https://www.postgresql.org/docs/current/tutorial-transactions.html)

# **1\. Modelo de estados da reserva**

Cada número de sequência passa por estes estados:

Plain Text  
1  
DISPONÍVEL  
2  
|  
3  
v  
4  
RESERVADO  
5  
|  
6  
\+--------\> ABANDONADO  
7  
|  
8  
v  
9  
   
Mostrar mais linhas

A regra crítica é:

RESERVADO nunca volta a DISPONIˊVEL\\boxed{ \\text{RESERVADO nunca volta a DISPONÍVEL} }RESERVADO nunca volta a DISPONIˊVEL​

Se o processo cair depois da reserva, o número é perdido, mas nunca reutilizado.

Uma lacuna na sequência é segura. A reutilização de nonce não é.

---

# **2\. Estrutura recomendada do banco**

## **2.1 Estado da direção**

SQL  
1  
CREATE TABLE delta\_session\_direction (  
2  
session\_id BYTEA NOT NULL,  
3  
direction SMALLINT NOT NULL,  
4  
epoch INTEGER NOT NULL,  
5  
next\_sequence BIGINT NOT NULL,  
6  
state\_version BIGINT NOT NULL,  
7  
transcript\_hash BYTEA NOT NULL,  
8  
encrypted\_state BYTEA NOT NULL,  
9  
status TEXT NOT NULL,  
10  
updated\_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT\_TIMESTAMP,  
11  
   
12  
PRIMARY KEY (session\_id, direction),  
13  
   
14  
CHECK (direction IN (0, 1)),  
15  
CHECK (epoch \>= 0),  
16  
CHECK (next\_sequence \>= 0),  
17  
CHECK (state\_version \>= 0),  
18  
CHECK (status IN ('ACTIVE', 'REKEY\_REQUIRED', 'CLOSED'))  
19  
);  
20  
\`\`  
Mostrar mais linhas

Interpretação:

* `next_sequence`: próximo número ainda não reservado;  
* `state_version`: versão monotônica para detectar atualizações concorrentes;  
* `encrypted_state`: estado criptográfico protegido em repouso;  
* `direction`: separa envio e recebimento.

## **2.2 Registro de reservas**

SQL  
1  
CREATE TABLE delta\_counter\_reservation (  
2  
reservation\_id UUID PRIMARY KEY,  
3  
session\_id BYTEA NOT NULL,  
4  
direction SMALLINT NOT NULL,  
5  
epoch INTEGER NOT NULL,  
6  
sequence\_number BIGINT NOT NULL,  
7  
state\_version BIGINT NOT NULL,  
8  
status TEXT NOT NULL,  
9  
ciphertext\_hash BYTEA,  
10  
error\_code TEXT,  
11  
reserved\_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT\_TIMESTAMP,  
12  
completed\_at TIMESTAMPTZ,  
13  
   
14  
UNIQUE (  
15  
session\_id,  
16  
direction,  
17  
epoch,  
18  
sequence\_number  
19  
),  
20  
   
21  
CHECK (direction IN (0, 1)),  
22  
CHECK (  
23  
status IN (  
24  
'RESERVED',  
25  
'ENCRYPTED',  
26  
'SENT',  
27  
'ABANDONED'  
28  
)  
29  
)  
30  
);  
Mostrar mais linhas

A restrição:

SQL  
1  
UNIQUE (  
2  
session\_id,  
3  
direction,  
4  
epoch,  
5  
sequence\_number  
6  
)  
Mostrar mais linhas

é uma segunda barreira contra atribuições duplicadas.

---

# **3\. Reserva em uma única transação**

A reserva deve executar duas operações atômicas:

1. incrementar o contador da sessão;  
2. inserir o registro `RESERVED`.

## **Implementação em PostgreSQL**

SQL  
1  
BEGIN;  
2  
   
3  
WITH advanced AS (  
4  
UPDATE delta\_session\_direction  
5  
SET next\_sequence \= next\_sequence \+ 1,  
6  
state\_version \= state\_version \+ 1,  
7  
updated\_at \= CURRENT\_TIMESTAMP  
8  
WHERE session\_id \= :session\_id  
9  
AND direction \= :direction  
10  
AND status \= 'ACTIVE'  
11  
AND next\_sequence \< :max\_sequence  
12  
RETURNING  
13  
epoch,  
14  
next\_sequence \- 1 AS reserved\_sequence,  
15  
state\_version,  
16  
transcript\_hash,  
17  
encrypted\_state  
18  
)  
19  
INSERT INTO delta\_counter\_reservation (  
20  
reservation\_id,  
21  
session\_id,  
22  
direction,  
23  
epoch,  
24  
sequence\_number,  
25  
state\_version,  
26  
status  
27  
)  
28  
SELECT  
29  
:reservation\_id,  
30  
:session\_id,  
31  
:direction,  
32  
epoch,  
33  
reserved\_sequence,  
34  
state\_version,  
35  
'RESERVED'  
36  
FROM advanced  
37  
RETURNING  
38  
reservation\_id,  
39  
epoch,  
40  
sequence\_number,  
41  
state\_version;  
42  
   
43  
COMMIT;  
Mostrar mais linhas

O comando `UPDATE ... RETURNING` retorna valores calculados a partir da linha efetivamente atualizada, usando os valores posteriores à atualização. [\[postgresql.org\]](https://www.postgresql.org/docs/17//sql-update.html)

## **Por que essa consulta é adequada**

A própria instrução `UPDATE`:

* localiza a linha da direção;  
* obtém o bloqueio necessário para modificá-la;  
* incrementa o contador;  
* retorna o número reservado.

Duas transações concorrentes não devem realizar uma sequência separada de:

Plain Text  
1  
SELECT contador  
2  
UPDATE contador  
Mostrar mais linhas

A reserva é feita pelo próprio `UPDATE`.

---

# **4\. Convenção para `next_sequence`**

É necessário fixar uma convenção sem ambiguidade.

Neste modelo:

Plain Text  
1  
next\_sequence \= próximo número ainda disponível  
2  
   
Mostrar mais linhas

Se antes da operação:

Plain Text  
1  
next\_sequence \= 42  
Mostrar mais linhas

a consulta executa:

Plain Text  
1  
next\_sequence \= 43  
Mostrar mais linhas

e retorna:

Plain Text  
1  
reserved\_sequence \= 42  
Mostrar mais linhas

Depois do `COMMIT`, o número 42 está consumido permanentemente.

---

# **5\. Não manter a transação aberta durante a cifragem**

Depois do primeiro `COMMIT`, a aplicação executa fora da transação:

1. deriva a chave MjM\_jMj​;  
2. deriva o nonce NjN\_jNj​;  
3. calcula o transporte topológico;  
4. cifra a mensagem;  
5. obtém o hash do ciphertext.

Isso evita manter bloqueios de banco durante operações criptográficas, serialização ou comunicação de rede.

O fluxo fica:

Plain Text  
1  
TRANSAÇÃO A  
2  
reservar contador  
3  
inserir RESERVED  
4  
COMMIT  
5  
   
6  
FORA DA TRANSAÇÃO  
7  
derivar chave e nonce  
8  
cifrar  
9  
apagar temporários  
10  
   
11  
TRANSAÇÃO B  
12  
registrar ciphertext  
13  
atualizar estado criptográfico  
14  
marcar ENCRYPTED  
15  
COMMIT  
16  
   
17  
TRANSMITIR  
18  
   
19  
TRANSAÇÃO C  
20  
marcar SENT  
21  
COMMIT  
Mostrar mais linhas  
---

# **6\. Derivação após a reserva**

A aplicação recebe:

Plain Text  
1  
session\_id  
2  
direction  
3  
epoch  
4  
sequence\_number  
5  
state\_version  
6  
transcript\_hash  
Mostrar mais linhas

Então calcula:

Mj=KDF⁡(R,EncodeCanonical⁡("DeltaH/message/v1",sessionID,direction,epoch,j,hj−1)),M\_j= \\operatorname{KDF} \\left( R, \\operatorname{EncodeCanonical} \\left( \\texttt{"DeltaH/message/v1"}, \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j, h\_{j-1} \\right) \\right),Mj​=KDF(R,EncodeCanonical("DeltaH/message/v1",sessionID,direction,epoch,j,hj−1​)),

e:

Nj=KDF⁡(Mj,EncodeCanonical⁡("DeltaH/nonce/v1",sessionID,direction,epoch,j,hj−1),LN).N\_j= \\operatorname{KDF} \\left( M\_j, \\operatorname{EncodeCanonical} \\left( \\texttt{"DeltaH/nonce/v1"}, \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j, h\_{j-1} \\right), L\_N \\right).Nj​=KDF(Mj​,EncodeCanonical("DeltaH/nonce/v1",sessionID,direction,epoch,j,hj−1​),LN​).

O nonce só é calculado depois que:

(sessionID,direction,epoch,j)(\\mathsf{sessionID},\\mathsf{direction},\\mathsf{epoch},j)(sessionID,direction,epoch,j)

foi reservado duravelmente.

---

# **7\. Confirmação da cifragem**

Depois de produzir o ciphertext, abra uma segunda transação:

SQL  
1  
BEGIN;  
2  
   
3  
UPDATE delta\_counter\_reservation  
4  
SET status \= 'ENCRYPTED',  
5  
ciphertext\_hash \= :ciphertext\_hash,  
6  
completed\_at \= CURRENT\_TIMESTAMP  
7  
WHERE reservation\_id \= :reservation\_id  
8  
AND session\_id \= :session\_id  
9  
AND direction \= :direction  
10  
AND epoch \= :epoch  
11  
AND sequence\_number \= :sequence  
12  
AND status \= 'RESERVED';  
13  
   
14  
\-- Exigir exatamente uma linha atualizada.  
15  
   
16  
UPDATE delta\_session\_direction  
17  
SET transcript\_hash \= :new\_transcript\_hash,  
18  
encrypted\_state \= :new\_encrypted\_state,  
19  
updated\_at \= CURRENT\_TIMESTAMP  
20  
WHERE session\_id \= :session\_id  
21  
AND direction \= :direction  
22  
AND state\_version \= :reserved\_state\_version  
23  
AND status \= 'ACTIVE';  
24  
   
25  
\-- Exigir exatamente uma linha atualizada.  
26  
   
27  
COMMIT;  
Mostrar mais linhas

As duas atualizações devem afetar exatamente uma linha cada.

Se a segunda afetar zero linhas, ocorreu uma destas situações:

* estado concorrente alterado;  
* versão incorreta;  
* sessão encerrada;  
* sessão renovada;  
* tentativa de confirmar uma reserva obsoleta.

Nesse caso:

SQL  
1  
ROLLBACK;  
Mostrar mais linhas

e a reserva deve ser posteriormente marcada como `ABANDONED`.

---

# **8\. Controle otimista pela versão**

O campo:

Plain Text  
1  
state\_version  
Mostrar mais linhas

permite detectar se outra operação avançou o estado entre a reserva e a confirmação.

A atualização contém:

SQL  
1  
WHERE state\_version \= :reserved\_state\_version  
Mostrar mais linhas

Se outra transação já modificou a sessão, o número de linhas afetadas será zero.

Isso é um compare-and-swap persistente:

atualize somente se versa˜o atual \= versa˜o esperada.\\text{atualize somente se versão atual \= versão esperada}.atualize somente se versa˜o atual \= versa˜o esperada.

Entretanto, se a lógica do protocolo exige processamento estritamente sequencial, é ainda melhor permitir apenas **uma reserva pendente por direção**.

---

# **9\. Perfil estrito: apenas uma reserva pendente**

Para o primeiro protótipo do ΔH-KEM, recomendo esta restrição adicional:

SQL  
1  
CREATE UNIQUE INDEX delta\_one\_pending\_reservation  
2  
ON delta\_counter\_reservation (  
3  
session\_id,  
4  
direction,  
5  
epoch  
6  
)  
7  
WHERE status \= 'RESERVED';  
Mostrar mais linhas

Assim, uma sessão não pode ter duas cifras simultaneamente em preparação na mesma direção.

Isso simplifica:

* o transporte acumulado;  
* o hash da transcrição;  
* a atualização das chaves;  
* a prova de sincronização;  
* a recuperação após falhas.

Depois que o protocolo estrito estiver validado, poderá ser estudado um modelo com janela ou múltiplas reservas.

---

# **10\. Registro do ciphertext com padrão outbox**

Para impedir a situação “banco confirmou, mas o processo caiu antes de transmitir”, pode-se gravar o ciphertext em uma tabela de saída.

SQL  
1  
CREATE TABLE delta\_outbox (  
2  
reservation\_id UUID PRIMARY KEY,  
3  
session\_id BYTEA NOT NULL,  
4  
direction SMALLINT NOT NULL,  
5  
epoch INTEGER NOT NULL,  
6  
sequence\_number BIGINT NOT NULL,  
7  
frame\_bytes BYTEA NOT NULL,  
8  
frame\_hash BYTEA NOT NULL,  
9  
status TEXT NOT NULL,  
10  
created\_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT\_TIMESTAMP,  
11  
sent\_at TIMESTAMPTZ,  
12  
   
13  
CHECK (status IN ('PENDING', '  
Mostrar mais linhas

Na transação de confirmação:

SQL  
1  
BEGIN;  
2  
   
3  
UPDATE delta\_counter\_reservation  
4  
SET status \= 'ENCRYPTED',  
5  
ciphertext\_hash \= :frame\_hash,  
6  
completed\_at \= CURRENT\_TIMESTAMP  
7  
WHERE reservation\_id \= :reservation\_id  
8  
AND status \= 'RESERVED';  
9  
   
10  
INSERT INTO delta\_outbox (  
11  
reservation\_id,  
12  
session\_id,  
13  
direction,  
14  
epoch,  
15  
sequence\_number,  
16  
frame\_bytes,  
17  
frame\_hash,  
18  
status  
19  
)  
20  
VALUES (  
21  
:reservation\_id,  
22  
:session\_id,  
23  
:direction,  
24  
:epoch,  
25  
:sequence,  
26  
:frame\_bytes,  
27  
:frame\_hash,  
28  
'PENDING'  
29  
);  
30  
   
31  
UPDATE delta\_session\_direction  
32  
SET transcript\_hash \= :new\_transcript\_hash,  
33  
encrypted\_state \= :new\_encrypted\_state,  
34  
updated\_at \= CURRENT\_TIMESTAMP  
35  
WHERE session\_id \= :session\_id  
36  
AND direction \= :direction  
37  
AND state\_version \= :reserved\_state\_version;  
38  
   
39  
COMMIT;  
Mostrar mais linhas

Um trabalhador separado transmite os registros `PENDING`.

Se o processo cair, o ciphertext já está persistido e pode ser retransmitido. Não é necessário cifrar novamente com o mesmo nonce.

# **11\. Idempotência da retransmissão**

A retransmissão do **mesmo ciphertext** não reutiliza o nonce em uma nova operação de cifragem. Ela apenas envia novamente os mesmos bytes.

O receptor deve identificar duplicatas por:

(sessionID,direction,epoch,j)(\\mathsf{sessionID},\\mathsf{direction},\\mathsf{epoch},j)(sessionID,direction,epoch,j)

e tratar assim:

* se o identificador já foi aceito e o hash é igual, reconhecer como duplicata;  
* se o identificador já foi aceito e o hash é diferente, rejeitar como conflito;  
* nunca processar novamente o plaintext na aplicação.

Tabela possível:

SQL

1

CREATE TABLE delta\_received\_record (

2

session\_id BYTEA NOT NULL,

3

direction SMALLINT NOT NULL,

4

epoch INTEGER NOT NULL,

5

sequence\_number BIGINT NOT NULL,

6

ciphertext\_hash BYTEA NOT NULL,

7

 

8

PRIMARY KEY (

9

session\_id,

10

direction,

11

epoch,

12

sequence\_number

13

)

14

);

Mostrar mais linhas

---

# **12\. Recuperação após falha**

## **Caso A: falha antes do `COMMIT` da reserva**

A transação é desfeita. O contador não foi reservado.

Pode-se tentar novamente.

## **Caso B: falha depois do `COMMIT`, mas antes da cifragem**

A reserva existe como `RESERVED`.

O número não pode ser reutilizado.

Duas políticas são possíveis:

### **Política conservadora**

Marcar como abandonado:

SQL

1

UPDATE delta\_counter\_reservation

2

SET status \= 'ABANDONED',

3

error\_code \= 'CRASH\_BEFORE\_ENCRYPTION',

4

completed\_at \= CURRENT\_TIMESTAMP

5

WHERE reservation\_id \= :reservation\_id

6

AND status \= 'RESERVED';

Mostrar mais linhas

Em seguida, avançar para outro número.

### **Política de retomada**

Só é aceitável se todo o estado necessário para reproduzir exatamente a mesma operação estiver protegido e a aplicação puder demonstrar que nenhum ciphertext foi emitido anteriormente.

Para a primeira versão, recomendo **não retomar**. Marque como abandonado.

## **Caso C: falha após cifrar, mas antes de persistir**

Esse é o ponto mais delicado.

O sistema não sabe se os bytes chegaram à rede. Portanto:

* não cifrar novamente com aquela reserva;  
* marcar a reserva como abandonada;  
* iniciar novo número;  
* se houver possibilidade de transmissão anterior, o receptor deve tolerar uma lacuna ou registro tardio conforme o perfil.

## **Caso D: falha depois de gravar na outbox**

O trabalhador retransmite os mesmos `frame_bytes`.

Não refaz a cifragem.

## **Caso E: falha depois de transmitir, antes de marcar `SENT`**

O trabalhador pode retransmitir o mesmo frame. O receptor usa idempotência.

---

# **13\. Pseudocódigo da reserva**

Python

1

def reserve\_counter(db, session\_id, direction, max\_sequence):

2

reservation\_id \= new\_uuid()

3

 

4

with db.transaction() as tx:

5

row \= tx.fetch\_one(

6

"""

7

WITH advanced AS (

8

UPDATE delta\_session\_direction

9

SET next\_sequence \= next\_sequence \+ 1,

10

state\_version \= state\_version \+ 1,

11

updated\_at \= CURRENT\_TIMESTAMP

12

WHERE session\_id \= %(session\_id)s

13

AND direction \= %(direction)s

14

AND status \= 'ACTIVE'

15

AND next\_sequence \< %(max\_sequence)s

16

RETURNING

17

epoch,

18

next\_sequence \- 1 AS reserved\_sequence,

19

state\_version,

20

transcript\_hash,

21

encrypted\_state

22

)

23

INSERT INTO delta\_counter\_reservation (

24

reservation\_id,

25

session\_id,

26

direction,

27

epoch,

28

sequence\_number,

29

state\_version,

30

status

31

)

32

SELECT

33

%(reservation\_id)s,

34

%(session\_id)s,

35

%(direction)s,

36

epoch,

37

reserved\_sequence,

38

state\_version,

39

'RESERVED'

40

FROM advanced

41

RETURNING

42

reservation\_id,

43

epoch,

44

sequence\_number,

45

state\_version

46

""",

47

{

48

"reservation\_id": reservation\_id,

49

"session\_id": session\_id,

50

"direction": direction,

51

"max\_sequence": max\_sequence,

52

},

53

)

54

 

55

if row is None:

56

raise RekeyRequiredOrSessionUnavailable

Mostrar mais linhas

---

# **14\. Pseudocódigo do processo completo**

Python

1

def encrypt\_and\_enqueue(db, session\_id, direction, message, metadata):

2

reservation \= reserve\_counter(

3

db,

4

session\_id,

5

direction,

6

MAX\_SEQUENCE,

7

)

8

 

9

try:

10

state \= load\_reserved\_crypto\_state(

11

db,

12

reservation,

13

)

14

 

15

message\_key \= derive\_message\_key(

16

state,

17

reservation.epoch,

18

reservation.sequence\_number,

19

)

20

 

21

nonce \= derive\_nonce(

22

message\_key,

23

session\_id,

24

direction,

25

reservation.epoch,

26

reservation.sequence\_number,

27

state.transcript\_hash,

28

)

29

 

30

frame \= encrypt\_record(

31

state,

32

message\_key,

33

nonce,

34

message,

35

metadata,

36

)

37

 

38

next\_state \= advance\_state(

39

state,

40

frame,

41

metadata,

42

)

43

 

44

persist\_encrypted\_frame(

45

db,

46

reservation,

47

frame,

48

next\_state,

49

)

50

 

51

return reservation.reservation\_id

52

 

53

except Exception:

54

securely\_erase\_local\_secrets()

55

 

56

abandon\_reservation\_if\_safe(

57

db,

58

reservation.reservation\_id,

59

)

60

 

61

raise

62

 

63

finally:

64

securely\_erase\_local\_secrets()

Mostrar mais linhas

A função `abandon_reservation_if_safe` nunca devolve o número ao conjunto disponível.

---

# **15\. Uso de `SELECT ... FOR UPDATE`**

Outra implementação possível começa com:

SQL

1

BEGIN;

2

 

3

SELECT \*

4

FROM delta\_session\_direction

5

WHERE session\_id \= :session\_id

6

AND direction \= :direction

7

FOR UPDATE;

Mostrar mais linhas

Depois incrementa o contador e insere a reserva.

O PostgreSQL: Explicit Locking documenta mecanismos de bloqueio explícito e diferentes modos para controlar acesso concorrente aos dados. [\[postgresql.org\]](https://www.postgresql.org/docs/current/explicit-locking.html)

Entretanto, para reservar um contador simples, prefiro:

SQL

1

UPDATE ... RETURNING

Mostrar mais linhas

porque a leitura e o incremento ficam concentrados em uma operação de modificação.

Não use `SELECT FOR UPDATE` sobre um conjunto vazio esperando que ele bloqueie futuras inserções. Esse padrão pode não proteger a condição pretendida, porque não existe uma linha concreta para bloquear. A linha de estado da sessão deve existir previamente e ser a unidade de serialização.

---

# **16\. Variante com bloqueio consultivo**

Se o recurso não corresponder naturalmente a uma linha, PostgreSQL: Explicit Locking também documenta advisory locks para bloqueios com significado definido pela aplicação. [\[postgresql.org\]](https://www.postgresql.org/docs/current/explicit-locking.html)

Para ΔH-KEM, porém, há uma linha natural:

Plain Text

1

(session\_id, direction)

Mostrar mais linhas

Por isso, o bloqueio de linha ou `UPDATE ... RETURNING` é preferível. Advisory lock acrescentaria outra disciplina que todas as partes da aplicação precisariam respeitar.

---

# **17\. Implementação em SQLite**

Para protótipo local, use:

SQL

1

BEGIN IMMEDIATE;

Mostrar mais linhas

Depois:

SQL

1

SELECT

2

epoch,

3

next\_sequence,

4

state\_version,

5

transcript\_hash,

6

encrypted\_state

7

FROM delta\_session\_direction

8

WHERE session\_id \= ?

9

AND direction \= ?;

Mostrar mais linhas

Em seguida:

SQL

1

UPDATE delta\_session\_direction

2

SET next\_sequence \= next\_sequence \+ 1,

3

state\_version \= state\_version \+ 1

4

WHERE session\_id \= ?

5

AND direction \= ?;

Mostrar mais linhas

E insira a reserva antes do `COMMIT`.

A documentação de SQLite: Transaction afirma que `BEGIN IMMEDIATE` inicia uma transação de escrita imediatamente; ela também informa que o SQLite admite múltiplas transações de leitura simultâneas, mas somente uma transação de escrita simultânea. [\[sqlite.org\]](https://sqlite.org/lang_transaction.html)

Exemplo:

SQL

1

BEGIN IMMEDIATE;

2

 

3

UPDATE delta\_session\_direction

4

SET next\_sequence \= next\_sequence \+ 1,

5

state\_version \= state\_version \+ 1

6

WHERE session\_id \= :session\_id

7

AND direction \= :direction

8

AND status \= 'ACTIVE'

9

AND next\_sequence \< :max\_sequence

10

RETURNING

11

epoch,

12

next\_sequence \- 1 AS reserved\_sequence,

13

state\_version,

14

transcript\_hash,

15

encrypted\_state;

16

 

17

INSERT INTO delta\_counter\_reservation (

18

reservation\_id,

19

session\_id,

20

direction,

21

epoch,

22

sequence\_number,

23

state\_version,

24

status

25

)

26

VALUES (

27

:reservation\_id,

28

:session\_id,

29

:direction,

30

:epoch,

31

:reserved\_sequence,

32

:state\_version,

33

'RESERVED'

34

);

35

 

36

COMMIT;

Mostrar mais linhas

---

# **18\. Proteção contra rollback completo**

A transação impede concorrência e falhas parciais no banco, mas não impede que alguém restaure um backup antigo de todo o banco.

Para detectar rollback integral, mantenha fora do mesmo domínio restaurável:

CmonoC\_{\\mathrm{mono}}Cmono​

um contador monotônico ou checkpoint.

Cada estado contém:

checkpointj=H(sessionID∥direction∥epoch∥j∥hj).\\mathsf{checkpoint}\_j \= H( \\mathsf{sessionID} \\parallel \\mathsf{direction} \\parallel \\mathsf{epoch} \\parallel j \\parallel h\_j ).checkpointj​=H(sessionID∥direction∥epoch∥j∥hj​).

Uma cópia comprometida do banco não deve poder reduzir CmonoC\_{\\mathrm{mono}}Cmono​.

Sem esse mecanismo externo, a reserva transacional protege contra concorrência e quedas comuns, mas não contra um adversário capaz de restaurar todo o armazenamento para uma imagem antiga.

---

# **19\. Invariantes que os testes devem verificar**

## **Unicidade**

Plain Text

1

não existem duas reservas com a mesma

2

(session\_id, direction, epoch, sequence\_number)

Mostrar mais linhas

## **Monotonicidade**

Plain Text

1

next\_sequence nunca diminui

Mostrar mais linhas

## **Não reciclagem**

Plain Text

1

ABANDONED nunca volta a RESERVED

Mostrar mais linhas

## **Finalização única**

Plain Text

1

RESERVED pode ir para ENCRYPTED ou ABANDONED,

2

mas nunca para ambos

Mostrar mais linhas

## **Cifragem única**

Plain Text

1

cada reservation\_id possui no máximo um ciphertext\_hash

Mostrar mais linhas

## **Idempotência de transmissão**

Plain Text

1

todas as retransmissões de uma reservation\_id

2

usam exatamente os mesmos frame\_bytes

Mostrar mais linhas

## **Falha sem reutilização**

Plain Text

1

depois de qualquer falha simulada,

2

o próximo sequence é maior que todos os já reservados

Mostrar mais linhas

# **Recomendação final**

Para a primeira implementação do ΔH-KEM, use este padrão:

UPDATE atoˆmico→COMMIT da reserva→cifragem→outbox transacional→transmissa˜o idempotente\\boxed{ \\text{UPDATE atômico} \\to \\text{COMMIT da reserva} \\to \\text{cifragem} \\to \\text{outbox transacional} \\to \\text{transmissão idempotente} }UPDATE atoˆmico→COMMIT da reserva→cifragem→outbox transacional→transmissa˜o idempotente​

A decisão mais importante é confirmar a reserva **antes** da cifragem. Se algo falhar depois, queime o número de sequência ou retransmita exatamente o mesmo ciphertext persistido. Nunca recalcule outro ciphertext reutilizando a mesma reserva.

Para garantir idempotência na retransmissão, o emissor deve reenviar **exatamente o mesmo frame criptográfico**, e o receptor deve reconhecer o identificador já processado sem decifrar ou aplicar novamente seus efeitos. A regra é: **retransmitir bytes, nunca recifrar a mensagem**.

# **1\. Definição operacional**

Se o frame correspondente ao registro jjj for:

Fj=Headerj∥Metadataj∥Cj,F\_j= \\mathsf{Header}\_j \\parallel \\mathsf{Metadata}\_j \\parallel C\_j,Fj​=Headerj​∥Metadataj​∥Cj​,

então toda retransmissão deve satisfazer:

Fj(1)=Fj(2)=⋯=Fj\\boxed{ F\_j^{(1)}=F\_j^{(2)}=\\cdots=F\_j }Fj(1)​=Fj(2)​=⋯=Fj​​

Não apenas semanticamente iguais. Devem ser os mesmos bytes.

Consequentemente:

H(Fj(1))=H(Fj(2)).H(F\_j^{(1)})=H(F\_j^{(2)}).H(Fj(1)​)=H(Fj(2)​).

A retransmissão não executa novamente:

AEAD.Enc(Kj,Nj,⋯ ).\\mathsf{AEAD.Enc}(K\_j,N\_j,\\cdots).AEAD.Enc(Kj​,Nj​,⋯).

Ela apenas recupera FjF\_jFj​ da outbox e o envia novamente.

---

# **2\. Identidade única do registro**

Cada frame deve possuir uma chave lógica:

RecordIDj=(sessionID,direction,epoch,j).\\mathsf{RecordID}\_j= ( \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j ).RecordIDj​=(sessionID,direction,epoch,j).

Opcionalmente, derive uma representação compacta:

recordHashIDj=H(EncodeCanonical(sessionID,direction,epoch,j)).\\mathsf{recordHashID}\_j= H\\left( \\mathsf{EncodeCanonical} ( \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j ) \\right).recordHashIDj​=H(EncodeCanonical(sessionID,direction,epoch,j)).

O `RecordID` identifica a posição lógica. O hash do frame identifica o conteúdo exato:

dj=H(Fj).d\_j=H(F\_j).dj​=H(Fj​).

Os dois cumprem funções diferentes:

* `RecordID`: “qual registro é este?”;  
* `frame_hash`: “quais bytes foram enviados?”.

---

# **3\. Outbox imutável no emissor**

O emissor deve salvar o frame completo antes da transmissão:

SQL

1

CREATE TABLE delta\_outbox (

2

session\_id BYTEA NOT NULL,

3

direction SMALLINT NOT NULL,

4

epoch INTEGER NOT NULL,

5

sequence\_number BIGINT NOT NULL,

6

frame\_bytes BYTEA NOT NULL,

7

frame\_hash BYTEA NOT NULL,

8

delivery\_status TEXT NOT NULL,

9

attempt\_count INTEGER NOT NULL DEFAULT 0,

10

created\_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT\_TIMESTAMP,

11

sent\_at TIMESTAMPTZ,

12

 

13

PRIMARY KEY (

14

session\_id,

15

direction,

16

epoch,

17

sequence\_number

18

),

19

 

20

CHECK (

21

delivery\_status IN (

22

'PENDING',

23

'IN\_FLIGHT',

24

'ACKNOWLEDGED',

25

'DEAD\_LETTER'

26

)

27

)

28

);

Mostrar mais linhas

O padrão transactional outbox busca evitar a inconsistência entre salvar o estado local e publicar uma mensagem em outro sistema. A documentação do Transactional Outbox Pattern da Microsoft descreve esse padrão como mecanismo de mensageria confiável e suporte ao processamento idempotente. [\[learn.microsoft.com\]](https://learn.microsoft.com/en-us/azure/architecture/databases/guide/transactional-out-box-cosmos)

## **Regra de imutabilidade**

Depois de inserido, estes campos não podem mudar:

Plain Text

1

session\_id

2

direction

3

epoch

4

sequence\_number

5

frame\_bytes

6

frame\_hash

Mostrar mais linhas

Somente o estado operacional pode mudar:

Plain Text

1

delivery\_status

2

attempt\_count

3

sent\_at

Mostrar mais linhas

---

# **4\. Gravação atômica**

A confirmação do novo estado criptográfico e a inserção na outbox devem ocorrer na mesma transação:

SQL

1

BEGIN;

2

 

3

UPDATE delta\_counter\_reservation

4

SET status \= 'ENCRYPTED',

5

ciphertext\_hash \= :frame\_hash,

6

completed\_at \= CURRENT\_TIMESTAMP

7

WHERE reservation\_id \= :reservation\_id

8

AND status \= 'RESERVED';

9

 

10

\-- Exigir exatamente uma linha alterada.

11

 

12

INSERT INTO delta\_outbox (

13

session\_id,

14

direction,

15

epoch,

16

sequence\_number,

17

frame\_bytes,

18

frame\_hash,

19

delivery\_status

20

)

21

VALUES (

22

:session\_id,

23

:direction,

24

:epoch,

25

:sequence,

26

:frame\_bytes,

27

:frame\_hash,

28

'PENDING'

29

);

30

 

31

UPDATE delta\_session\_direction

32

SET transcript\_hash \= :new\_transcript\_hash,

33

encrypted\_state \= :new\_encrypted\_state,

34

updated\_at \= CURRENT\_TIMESTAMP

35

WHERE session\_id \= :session\_id

36

AND direction \= :direction

37

AND state\_version \= :expected\_state\_version;

38

 

39

\-- Exigir exatamente uma linha alterada.

40

 

41

COMMIT;

Mostrar mais linhas

Uma transação reúne várias etapas em uma operação tudo ou nada, e estados intermediários não são visíveis a outras transações concorrentes. [\[postgresql.org\]](https://www.postgresql.org/docs/current/tutorial-transactions.html)

---

# **5\. Nunca usar `UPSERT` para substituir o frame**

A chave primária da outbox impede dois frames para o mesmo `RecordID`.

Na primeira inserção, prefira:

SQL

1

INSERT INTO delta\_outbox (...)

2

VALUES (...)

3

ON CONFLICT (

4

session\_id,

5

direction,

6

epoch,

7

sequence\_number

8

)

9

DO NOTHING;

Mostrar mais linhas

O PostgreSQL: INSERT documenta `ON CONFLICT` como alternativa a um erro provocado por restrição única ou de exclusão. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-insert.html)

Depois, leia o registro existente e compare os hashes:

SQL

1

SELECT frame\_hash

2

FROM delta\_outbox

3

WHERE session\_id \= :session\_id

4

AND direction \= :direction

5

AND epoch \= :epoch

6

AND sequence\_number \= :sequence;

Mostrar mais linhas

A regra deve ser:

Plain Text

1

se não existe:

2

inserir frame

3

 

4

se existe e hash\_existente \== hash\_novo:

5

tratar como mesma operação

6

 

7

se existe e hash\_existente \!= hash\_novo:

8

ERRO CRÍTICO DE CONSISTÊNCIA

Mostrar mais linhas

Não faça isto:

SQL

1

ON CONFLICT (...) DO UPDATE

2

SET frame\_bytes \= EXCLUDED.frame\_bytes;

Mostrar mais linhas

Isso permitiria substituir os bytes criptográficos associados a um identificador já reservado.

---

# **6\. Trabalhador de retransmissão**

O trabalhador seleciona registros pendentes:

SQL

1

BEGIN;

2

 

3

SELECT

4

session\_id,

5

direction,

6

epoch,

7

sequence\_number,

8

frame\_bytes,

9

frame\_hash

10

FROM delta\_outbox

11

WHERE delivery\_status \= 'PENDING'

12

ORDER BY created\_at

13

FOR UPDATE SKIP LOCKED

14

LIMIT 1;

15

 

16

UPDATE delta\_outbox

17

SET delivery\_status \= 'IN\_FLIGHT',

18

attempt\_count \= attempt\_count \+ 1

19

WHERE session\_id \= :session\_id

20

AND direction \= :direction

21

AND epoch \= :epoch

22

AND sequence\_number \= :sequence;

23

 

24

COMMIT;

Mostrar mais linhas

Depois envia exatamente:

Plain Text

1

frame\_bytes

Mostrar mais linhas

Não chama novamente:

Plain Text

1

derive\_message\_key()

2

derive\_nonce()

3

topological\_transport()

4

AEAD.Encrypt()

Mostrar mais linhas

---

# **7\. O que fazer quando não chega confirmação**

Se o emissor não receber confirmação, ele não sabe se:

1. o frame não chegou;  
2. o frame chegou, mas a confirmação se perdeu;  
3. o receptor processou o frame e caiu antes de confirmar.

Então o emissor retransmite os mesmos bytes:

Python

1

def retry(outbox\_record, transport):

2

frame \= outbox\_record.frame\_bytes

3

 

4

assert hash\_bytes(frame) \== outbox\_record.frame\_hash

5

 

6

transport.send(frame)

Mostrar mais linhas

A entrega duplicada é uma ocorrência esperável em sistemas distribuídos; consumidores não idempotentes podem aplicar efeitos repetidos e deixar o sistema inconsistente. [\[lydtechcon...ulting.com\]](https://www.lydtechconsulting.com/blog/kafka-idempotent-consumer-transactional-outbox)

---

# **8\. Deduplicação no receptor**

O receptor mantém uma tabela de registros aceitos:

SQL

1

CREATE TABLE delta\_received\_record (

2

session\_id BYTEA NOT NULL,

3

direction SMALLINT NOT NULL,

4

epoch INTEGER NOT NULL,

5

sequence\_number BIGINT NOT NULL,

6

frame\_hash BYTEA NOT NULL,

7

result\_code TEXT NOT NULL,

8

received\_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT\_TIMESTAMP,

9

 

10

PRIMARY KEY (

11

session\_id,

12

direction,

13

epoch,

14

sequence\_number

15

)

16

);

Mostrar mais linhas

Quando recebe FjF\_jFj​, calcula:

dj=H(Fj).d\_j=H(F\_j).dj​=H(Fj​).

Depois verifica:

SQL

1

SELECT frame\_hash, result\_code

2

FROM delta\_received\_record

3

WHERE session\_id \= :session\_id

4

AND direction \= :direction

5

AND epoch \= :epoch

6

AND sequence\_number \= :sequence;

Mostrar mais linhas

Há três casos.

## **Caso 1: identificador desconhecido**

O receptor:

1. verifica e decifra;  
2. valida a representação topológica;  
3. atualiza o estado;  
4. registra o identificador e o hash;  
5. aplica o efeito local;  
6. confirma.

## **Caso 2: identificador conhecido e hash igual**

RecordIDrecebido=RecordIDarmazenado\\mathsf{RecordID}\_{recebido} \= \\mathsf{RecordID}\_{armazenado}RecordIDrecebido​=RecordIDarmazenado​

e:

H(Frecebido)=H(Farmazenado).H(F\_{recebido})=H(F\_{armazenado}).H(Frecebido​)=H(Farmazenado​).

Trata-se da retransmissão do mesmo frame.

O receptor:

* não decifra novamente;  
* não atualiza o estado;  
* não entrega novamente à aplicação;  
* devolve a mesma confirmação lógica.

## **Caso 3: identificador conhecido e hash diferente**

RecordIDrecebido=RecordIDarmazenado,\\mathsf{RecordID}\_{recebido} \= \\mathsf{RecordID}\_{armazenado},RecordIDrecebido​=RecordIDarmazenado​,

mas:

H(Frecebido)≠H(Farmazenado).H(F\_{recebido})\\neq H(F\_{armazenado}).H(Frecebido​)=H(Farmazenado​).

Isso é um conflito crítico.

O receptor deve:

* rejeitar;  
* não avançar o estado;  
* não substituir o hash armazenado;  
* registrar um evento de segurança sem plaintext ou chaves;  
* possivelmente encerrar a sessão.

---

# **9\. Transação de recepção**

O processamento precisa ser atômico:

SQL

1

BEGIN;

2

 

3

INSERT INTO delta\_received\_record (

4

session\_id,

5

direction,

6

epoch,

7

sequence\_number,

8

frame\_hash,

9

result\_code

10

)

11

VALUES (

12

:session\_id,

13

:direction,

14

:epoch,

15

:sequence,

16

:frame\_hash,

17

'PROCESSING'

18

)

19

ON CONFLICT (

20

session\_id,

21

direction,

22

epoch,

23

sequence\_number

24

)

25

DO NOTHING;

Mostrar mais linhas

Depois verifique se a linha foi realmente inserida.

### **Se foi inserida**

Processe o registro, atualize o estado e confirme:

SQL

1

UPDATE delta\_session\_direction

2

SET transcript\_hash \= :new\_transcript\_hash,

3

encrypted\_state \= :new\_encrypted\_state,

4

state\_version \= state\_version \+ 1

5

WHERE session\_id \= :session\_id

6

AND direction \= :direction

7

AND state\_version \= :expected\_version;

8

 

9

INSERT INTO delta\_application\_inbox (

10

session\_id,

11

direction,

12

epoch,

13

sequence\_number,

14

plaintext\_encrypted\_at\_rest,

15

processing\_status

16

)

17

VALUES (

18

:session\_id,

19

:direction,

20

:epoch,

21

:sequence,

22

:protected\_plaintext,

23

'PENDING'

24

);

25

 

26

UPDATE delta\_received\_record

27

SET result\_code \= 'ACCEPTED'

28

WHERE session\_id \= :session\_id

29

AND direction \= :direction

30

AND epoch \= :epoch

31

AND sequence\_number \= :sequence;

32

 

33

COMMIT;

Mostrar mais linhas

### **Se já existia**

Leia o hash existente:

SQL

1

SELECT frame\_hash, result\_code

2

FROM delta\_received\_record

3

WHERE session\_id \= :session\_id

4

AND direction \= :direction

5

AND epoch \= :epoch

6

AND sequence\_number \= :sequence;

Mostrar mais linhas

Então:

Plain Text

1

hash igual:

2

ROLLBACK ou COMMIT sem alteração

3

devolver ACK anterior

4

 

5

hash diferente:

6

ROLLBACK

7

rejeitar conflito

Mostrar mais linhas

---

# **10\. Efeito da aplicação também precisa ser idempotente**

Evitar a segunda decifragem não é suficiente. A aplicação também não pode:

* registrar duas vezes a mesma operação;  
* emitir duas notificações;  
* executar duas transferências;  
* alterar duas vezes o mesmo documento;  
* disparar duas chamadas externas irreversíveis.

Use uma chave de idempotência derivada do significado da operação:

idempotencyKey=H(applicationDomain∥sessionID∥direction∥epoch∥j∥operationType).\\mathsf{idempotencyKey} \= H( \\mathsf{applicationDomain} \\parallel \\mathsf{sessionID} \\parallel \\mathsf{direction} \\parallel \\mathsf{epoch} \\parallel j \\parallel \\mathsf{operationType} ).idempotencyKey=H(applicationDomain∥sessionID∥direction∥epoch∥j∥operationType).

A tabela da aplicação utiliza:

SQL

1

UNIQUE (idempotency\_key)

Mostrar mais linhas

Para efeitos fora do banco, uma garantia absoluta de “exatamente uma vez” geralmente não decorre apenas da outbox local. Se o processo executar o efeito externo e cair antes de confirmar localmente, uma nova tentativa pode repeti-lo. O sistema deve preferir APIs externas que aceitem sua própria chave de idempotência ou definir compensação. Esse limite é discutido explicitamente em uma implementação de referência de consumidor idempotente: confirmar antes pode causar perda, enquanto agir antes e cair antes da confirmação pode causar duplicação. [\[github.com\]](https://github.com/dkansh/idempotent-consumer)

---

# **11\. ACK idempotente**

A confirmação deve identificar exatamente o registro:

ACKj=EncodeCanonical(sessionID,direction,epoch,j,H(Fj),resultCode).\\mathsf{ACK}\_j= \\mathsf{EncodeCanonical} ( \\mathsf{sessionID}, \\mathsf{direction}, \\mathsf{epoch}, j, H(F\_j), \\mathsf{resultCode} ).ACKj​=EncodeCanonical(sessionID,direction,epoch,j,H(Fj​),resultCode).

Se o ACK for autenticado no protocolo, sua autenticação deve cobrir todos esses campos.

Receber o mesmo ACK duas vezes não causa nova alteração:

SQL

1

UPDATE delta\_outbox

2

SET delivery\_status \= 'ACKNOWLEDGED',

3

sent\_at \= CURRENT\_TIMESTAMP

4

WHERE session\_id \= :session\_id

5

AND direction \= :direction

6

AND epoch \= :epoch

7

AND sequence\_number \= :sequence

8

AND frame\_hash \= :ack\_frame\_hash

9

AND delivery\_status IN ('PENDING', 'IN\_FLIGHT');

Mostrar mais linhas

Se o registro já estiver `ACKNOWLEDGED`, o ACK repetido é ignorado.

---

# **12\. Máquina de estados do emissor**

Transições permitidas:

Plain Text

1

PENDING \-\> IN\_FLIGHT

2

IN\_FLIGHT \-\> IN\_FLIGHT \# retransmissão

3

IN\_FLIGHT \-\> ACKNOWLEDGED

4

PENDING \-\> DEAD\_LETTER

5

IN\_FLIGHT \-\> DEAD\_LETTER

Mostrar mais linhas

Transições proibidas:

Plain Text

1

ACKNOWLEDGED \-\> PENDING

2

ACKNOWLEDGED \-\> IN\_FLIGHT

3

DEAD\_LETTER \-\> PENDING

Mostrar mais linhas

Um registro confirmado não volta à fila comum.

---

# **13\. Máquina de estados do receptor**

Plain Text

1

DESCONHECIDO

2

|

3

v

4

PROCESSING

5

|

6

\+------\> REJECTED

7

|

8

v

9

ACCEPTED

Mostrar mais linhas

Para duplicatas:

Plain Text

1

ACCEPTED \+ mesmo hash \-\> devolver mesmo resultado

2

ACCEPTED \+ hash diferente \-\> conflito

3

REJECTED \+ mesmo hash \-\> devolver mesma rejeição

4

PROCESSING \-\> aguardar, responder "em processamento"

5

ou aplicar política de lease

Mostrar mais linhas

---

# **14\. Exclusão segura da tabela de deduplicação**

Não se deve apagar imediatamente os identificadores recebidos. Se forem removidos cedo demais, uma retransmissão antiga poderá parecer nova.

A política de retenção deve ser vinculada a:

* encerramento definitivo da sessão;  
* expiração criptográfica da época;  
* limite máximo de retransmissão;  
* confirmação bilateral do fechamento;  
* política documentada de arquivo.

A versão inicial pode conservar permanentemente, dentro da sessão, os hashes dos registros processados. Uma otimização posterior poderá usar intervalos confirmados e estruturas compactas, mas isso precisará preservar a detecção de conflitos.

---

# **15\. Invariantes a testar**

## **Imutabilidade do frame**

Plain Text

1

para cada RecordID existe no máximo um frame\_hash

Mostrar mais linhas

## **Reenvio exato**

Plain Text

1

toda tentativa de envio do mesmo RecordID usa os mesmos frame\_bytes

Mostrar mais linhas

## **Aplicação única**

Plain Text

1

cada idempotency\_key produz no máximo um efeito confirmado

Mostrar mais linhas

## **Duplicata inofensiva**

Plain Text

1

receber duas vezes o mesmo RecordID e frame\_hash

2

produz o mesmo estado final que receber uma vez

Mostrar mais linhas

Formalmente:

δ(δ(S,Fj),Fj)=δ(S,Fj).\\delta(\\delta(S,F\_j),F\_j)=\\delta(S,F\_j).δ(δ(S,Fj​),Fj​)=δ(S,Fj​).

## **Conflito detectável**

Plain Text

1

mesmo RecordID com frame\_hash diferente nunca é aceito

Mostrar mais linhas

## **Estado estável após ACK duplicado**

Plain Text

1

Ack(Ack(S, ack\_j), ack\_j) \= Ack(S, ack\_j)

Mostrar mais linhas

---

# **16\. Testes de falha obrigatórios**

Simule queda:

1. antes de inserir na outbox;  
2. após inserir e antes de transmitir;  
3. durante a transmissão;  
4. depois de transmitir e antes do ACK;  
5. depois do ACK recebido e antes de atualizar a outbox;  
6. no receptor após decifrar e antes de confirmar;  
7. depois de confirmar e antes de enviar o ACK;  
8. durante efeito externo da aplicação.

Em todos os casos, verifique:

Plain Text

1

nenhuma recifragem com a mesma reserva

2

nenhum frame diferente com o mesmo RecordID

3

nenhuma segunda entrega à aplicação

4

nenhum avanço duplo do estado criptográfico

Mostrar mais linhas

# **Síntese**

A garantia de idempotência exige três camadas:

outbox imutaˊvel no emissor+deduplicac¸a˜o atoˆmica no receptor+idempoteˆncia do efeito de negoˊcio\\boxed{ \\text{outbox imutável no emissor} \+ \\text{deduplicação atômica no receptor} \+ \\text{idempotência do efeito de negócio} }outbox imutaˊvel no emissor+deduplicac¸​a˜o atoˆmica no receptor+idempoteˆncia do efeito de negoˊcio​

A regra prática mais importante é:

retransmita o ciphertext persistido, nunca recifre\\boxed{ \\text{retransmita o ciphertext persistido, nunca recifre} }retransmita o ciphertext persistido, nunca recifre​

Assim, uma falha de rede pode causar várias transmissões, mas todas carregam o mesmo `RecordID`, o mesmo hash e exatamente os mesmos bytes. O receptor reconhece a duplicata e devolve o resultado anterior sem repetir a operação.

A tabela `delta_outbox` deve armazenar o **frame criptográfico final e imutável**, controlar tentativas de transmissão e impedir que dois workers reivindiquem simultaneamente a mesma mensagem. A implementação abaixo usa PostgreSQL, com chave lógica única, hash verificável, máquina de estados restrita e reivindicação concorrente por `FOR UPDATE SKIP LOCKED`, cláusula disponível na sintaxe oficial de `SELECT`. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-select.html)

# **1\. Extensão para cálculo do hash**

Se o hash for calculado no banco, habilite `pgcrypto`:

SQL

1

CREATE EXTENSION IF NOT EXISTS pgcrypto;

2

 

Mostrar mais linhas

O módulo `pgcrypto` fornece a função `digest(data, type)`, que calcula um hash binário e suporta algoritmos como SHA-256. [\[postgresql.org\]](https://www.postgresql.org/docs/current/pgcrypto.html)

Minha recomendação é calcular o hash na aplicação e fazer o banco verificá-lo. Assim, duas implementações confirmam independentemente os mesmos bytes.

---

# **2\. Tipo enumerado para os estados**

SQL

1

CREATE TYPE delta\_outbox\_status AS ENUM (

2

'PENDING',

3

'IN\_FLIGHT',

4

'ACKNOWLEDGED',

5

'DEAD\_LETTER'

6

);

Mostrar mais linhas

A máquina de estados pretendida é:

Plain Text

1

PENDING \-\> IN\_FLIGHT

2

IN\_FLIGHT \-\> IN\_FLIGHT

3

IN\_FLIGHT \-\> ACKNOWLEDGED

4

PENDING \-\> DEAD\_LETTER

5

IN\_FLIGHT \-\> DEAD\_LETTER

Mostrar mais linhas

O retorno de `ACKNOWLEDGED` para `PENDING` deve ser proibido.

---

# **3\. Tabela completa**

SQL

1

CREATE TABLE delta\_outbox (

2

outbox\_id UUID PRIMARY KEY,

3

 

4

\-- Identidade criptográfica do registro

5

session\_id BYTEA NOT NULL,

6

direction SMALLINT NOT NULL,

7

epoch INTEGER NOT NULL,

8

sequence\_number BIGINT NOT NULL,

9

 

10

\-- Versão do protocolo

11

protocol\_version SMALLINT NOT NULL,

12

suite\_id\_hash BYTEA NOT NULL,

13

 

14

\-- Frame final, pronto para transmissão

15

frame\_bytes BYTEA NOT NULL,

16

frame\_hash BYTEA NOT NULL,

17

 

18

\-- Estado operacional

19

delivery\_status delta\_outbox\_status

20

NOT NULL DEFAULT 'PENDING',

21

 

22

attempt\_count INTEGER NOT NULL DEFAULT 0,

23

 

24

\-- Lease do worker

25

worker\_id TEXT,

26

lease\_token UUID,

27

lease\_expires\_at TIMESTAMPTZ,

28

 

29

\-- Diagnóstico operacional

30

last\_error\_code TEXT,

31

last\_error\_at TIMESTAMPTZ,

32

 

33

\-- Datas

34

created\_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT\_TIMESTAMP,

35

first\_attempt\_at TIMESTAMPTZ,

36

last\_attempt\_at TIMESTAMPTZ,

37

acknowledged\_at TIMESTAMPTZ,

38

dead\_lettered\_at TIMESTAMPTZ,

39

 

40

\-- Identidade lógica única

41

CONSTRAINT delta\_outbox\_record\_unique

42

UNIQUE (

43

session\_id,

44

direction,

45

epoch,

46

sequence\_number

47

),

48

 

49

\-- Validações básicas

50

CONSTRAINT delta\_outbox\_direction\_check

51

CHECK (direction IN (0, 1)),

52

 

53

CONSTRAINT delta\_outbox\_epoch\_check

54

CHECK (epoch \>= 0),

55

 

56

CONSTRAINT delta\_outbox\_sequence\_check

57

CHECK (sequence\_number \>= 0),

58

 

59

CONSTRAINT delta\_outbox\_attempt\_check

60

CHECK (attempt\_count \>= 0),

61

 

62

CONSTRAINT delta\_outbox\_frame\_nonempty

63

CHECK (octet\_length(frame\_bytes) \> 0),

64

 

65

CONSTRAINT delta\_outbox\_hash\_length

66

CHECK (octet\_length(frame\_hash) \= 32),

67

 

68

CONSTRAINT delta\_outbox\_suite\_hash\_length

69

CHECK (octet\_length(suite\_id\_hash) \= 32),

70

 

71

CONSTRAINT delta\_outbox\_session\_id\_nonempty

72

CHECK (octet\_length(session\_id) \> 0),

73

 

74

\-- Verifica SHA-256 dos bytes armazenados

75

CONSTRAINT delta\_outbox\_frame\_hash\_valid

76

CHECK (frame\_hash \= digest(frame\_bytes, 'sha256')),

77

 

78

\-- Coerência do lease

79

CONSTRAINT delta\_outbox\_lease\_fields

80

CHECK (

81

(

82

delivery\_status \= 'IN\_FLIGHT'

83

AND worker\_id IS NOT NULL

84

AND lease\_token IS NOT NULL

85

AND lease\_expires\_at IS NOT NULL

86

)

87

OR

88

(

89

delivery\_status \<\> 'IN\_FLIGHT'

90

)

91

),

92

 

93

\-- Coerência do reconhecimento

94

CONSTRAINT delta\_outbox\_ack\_fields

95

CHECK (

96

delivery\_status \<\> 'ACKNOWLEDGED'

97

OR acknowledged\_at IS NOT NULL

98

),

99

 

100

\-- Coerência da dead letter

101

CONSTRAINT delta\_outbox\_dead\_letter\_fields

102

CHECK (

103

delivery\_status \<\> 'DEAD\_LETTER'

104

OR dead\_lettered\_at IS NOT NULL

105

)

106

);

Mostrar mais linhas

## **Decisões importantes**

### **`frame_bytes`**

Contém o frame completo e final:

Plain Text

1

cabeçalho canônico

2

|| metadados autenticados

3

|| ciphertext

4

|| tag da AEAD

Mostrar mais linhas

A retransmissão lê esses bytes. Ela não executa novamente a cifragem.

### **`frame_hash`**

É o SHA-256 dos bytes completos:

frameHash=H(frameBytes).\\mathsf{frameHash}=H(\\mathsf{frameBytes}).frameHash=H(frameBytes).

Serve para:

* verificar integridade no armazenamento;  
* identificar retransmissão exata;  
* detectar conflito para o mesmo `RecordID`;  
* vincular o ACK ao frame correto.

### **Identidade lógica**

A restrição única garante que exista no máximo uma linha para:

(sessionID,direction,epoch,j).(\\mathsf{sessionID},\\mathsf{direction},\\mathsf{epoch},j).(sessionID,direction,epoch,j).

Restrições únicas também podem ser utilizadas pelo `ON CONFLICT` do comando `INSERT`. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-insert.html)

---

# **4\. Índices operacionais**

## **Buscar registros pendentes**

SQL

1

CREATE INDEX delta\_outbox\_pending\_idx

2

ON delta\_outbox (

3

created\_at,

4

outbox\_id

5

)

6

WHERE delivery\_status \= 'PENDING';

Mostrar mais linhas

## **Recuperar leases expirados**

SQL

1

CREATE INDEX delta\_outbox\_expired\_lease\_idx

2

ON delta\_outbox (

3

lease\_expires\_at,

4

outbox\_id

5

)

6

WHERE delivery\_status \= 'IN\_FLIGHT';

Mostrar mais linhas

## **Consultar registros por sessão**

SQL

1

CREATE INDEX delta\_outbox\_session\_idx

2

ON delta\_outbox (

3

session\_id,

4

direction,

5

epoch,

6

sequence\_number

7

);

Mostrar mais linhas

A restrição `UNIQUE` já cria suporte indexado para a chave lógica. O índice adicional por sessão pode ser dispensado após examinar o plano de consultas real.

---

# **5\. Inserção segura e idempotente**

O frame deve ser inserido na mesma transação que confirma o novo estado criptográfico.

SQL

1

BEGIN;

2

 

3

INSERT INTO delta\_outbox (

4

outbox\_id,

5

session\_id,

6

direction,

7

epoch,

8

sequence\_number,

9

protocol\_version,

10

suite\_id\_hash,

11

frame\_bytes,

12

frame\_hash,

13

delivery\_status

14

)

15

VALUES (

16

:outbox\_id,

17

:session\_id,

18

:direction,

19

:epoch,

20

:sequence\_number,

21

:protocol\_version,

22

:suite\_id\_hash,

23

:frame\_bytes,

24

:frame\_hash,

25

'PENDING'

26

)

27

ON CONFLICT (

28

session\_id,

29

direction,

30

epoch,

31

sequence\_number

32

)

33

DO NOTHING;

34

 

35

UPDATE delta\_session\_direction

36

SET transcript\_hash \= :new\_transcript\_hash,

37

encrypted\_state \= :new\_encrypted\_state,

38

state\_version \= state\_version \+ 1,

39

updated\_at \= CURRENT\_TIMESTAMP

40

WHERE session\_id \= :session\_id

41

AND direction \= :direction

42

AND state\_version \= :expected\_state\_version;

43

 

44

COMMIT;

Mostrar mais linhas

O `ON CONFLICT` de PostgreSQL permite definir uma ação alternativa quando uma inserção encontra uma restrição única ou de exclusão. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-insert.html)

## **Verificação obrigatória depois do conflito**

Se a inserção não criar uma linha, leia a existente:

SQL

1

SELECT

2

outbox\_id,

3

frame\_hash,

4

delivery\_status

5

FROM delta\_outbox

6

WHERE session\_id \= :session\_id

7

AND direction \= :direction

8

AND epoch \= :epoch

9

AND sequence\_number \= :sequence\_number;

Mostrar mais linhas

A lógica deve ser:

Plain Text

1

hash existente \== hash proposto:

2

mesma operação, resultado idempotente

3

 

4

hash existente \!= hash proposto:

5

conflito criptográfico crítico

6

não substituir o frame

7

interromper a sessão

Mostrar mais linhas

Nunca use:

SQL

1

ON CONFLICT (...) DO UPDATE

2

SET frame\_bytes \= EXCLUDED.frame\_bytes;

Mostrar mais linhas

Isso permitiria substituir o frame já associado àquela identidade lógica.

---

# **6\. Tornar o conteúdo criptográfico imutável**

Use um trigger para impedir alterações posteriores de identidade, hash ou bytes.

SQL

1

CREATE OR REPLACE FUNCTION delta\_outbox\_protect\_immutable()

2

RETURNS TRIGGER

3

LANGUAGE plpgsql

4

AS $

5

BEGIN

6

IF NEW.session\_id IS DISTINCT FROM OLD.session\_id

7

OR NEW.direction IS DISTINCT FROM OLD.direction

8

OR NEW.epoch IS DISTINCT FROM OLD.epoch

9

OR NEW.sequence\_number IS DISTINCT FROM OLD.sequence\_number

10

OR NEW.protocol\_version IS DISTINCT FROM OLD.protocol\_version

11

OR NEW.suite\_id\_hash IS DISTINCT FROM OLD.suite\_id\_hash

12

OR NEW.frame\_bytes IS DISTINCT FROM OLD.frame\_bytes

13

OR NEW.frame\_hash IS DISTINCT FROM OLD.frame\_hash

14

OR NEW.created\_at IS DISTINCT FROM OLD.created\_at

15

THEN

16

RAISE EXCEPTION

17

'Tentativa de alterar campos imutáveis da delta\_outbox: %',

18

OLD.outbox\_id;

19

END IF;

20

 

21

RETURN NEW;

22

END;

23

$;

Mostrar mais linhas

Associe o trigger:

SQL

1

CREATE TRIGGER delta\_outbox\_immutable\_trigger

2

BEFORE UPDATE ON delta\_outbox

3

FOR EACH ROW

4

EXECUTE FUNCTION delta\_outbox\_protect\_immutable();

Mostrar mais linhas

A partir daí, somente campos operacionais poderão mudar.

---

# **7\. Validar transições de estado**

SQL

1

CREATE OR REPLACE FUNCTION delta\_outbox\_validate\_transition()

2

RETURNS TRIGGER

3

LANGUAGE plpgsql

4

AS $

5

BEGIN

6

IF NEW.delivery\_status \= OLD.delivery\_status THEN

7

RETURN NEW;

8

END IF;

9

 

10

IF OLD.delivery\_status \= 'PENDING'

11

AND NEW.delivery\_status IN ('IN\_FLIGHT', 'DEAD\_LETTER')

12

THEN

13

RETURN NEW;

14

END IF;

15

 

16

IF OLD.delivery\_status \= 'IN\_FLIGHT'

17

AND NEW.delivery\_status IN (

18

'PENDING',

19

'ACKNOWLEDGED',

20

'DEAD\_LETTER'

21

)

22

THEN

23

RETURN NEW;

24

END IF;

25

 

26

RAISE EXCEPTION

27

'Transição inválida da delta\_outbox: % \-\> %',

28

OLD.delivery\_status,

29

NEW.delivery\_status;

30

END;

31

$;

Mostrar mais linhas

Trigger:

SQL

1

CREATE TRIGGER delta\_outbox\_transition\_trigger

2

BEFORE UPDATE OF delivery\_status ON delta\_outbox

3

FOR EACH ROW

4

EXECUTE FUNCTION delta\_outbox\_validate\_transition();

Mostrar mais linhas

O retorno `IN_FLIGHT → PENDING` é permitido apenas para recuperação de lease expirado. O frame permanece inalterado.

---

# **8\. Reivindicação atômica por um worker**

Cada worker precisa selecionar uma linha e marcá-la como `IN_FLIGHT` na mesma transação.

SQL

1

BEGIN;

2

 

3

WITH candidate AS (

4

SELECT outbox\_id

5

FROM delta\_outbox

6

WHERE delivery\_status \= 'PENDING'

7

ORDER BY created\_at, outbox\_id

8

FOR UPDATE SKIP LOCKED

9

LIMIT 1

10

)

11

UPDATE delta\_outbox AS o

12

SET delivery\_status \= 'IN\_FLIGHT',

13

worker\_id \= :worker\_id,

14

lease\_token \= :lease\_token,

15

lease\_expires\_at \= :lease\_expires\_at,

16

attempt\_count \= attempt\_count \+ 1,

17

first\_attempt\_at \= COALESCE(

18

first\_attempt\_at,

19

CURRENT\_TIMESTAMP

20

),

21

last\_attempt\_at \= CURRENT\_TIMESTAMP

22

FROM candidate

23

WHERE o.outbox\_id \= candidate.outbox\_id

24

RETURNING

25

o.outbox\_id,

26

o.session\_id,

27

o.direction,

28

o.epoch,

29

o.sequence\_number,

30

o.frame\_bytes,

31

o.frame\_hash,

32

o.attempt\_count,

33

o.lease\_token;

34

 

35

COMMIT;

Mostrar mais linhas

A sintaxe oficial de `SELECT` de PostgreSQL inclui bloqueios `FOR UPDATE` com as opções `NOWAIT` e `SKIP LOCKED`. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-select.html)

O worker deve transmitir exclusivamente o `frame_bytes` retornado.

---

# **9\. Verificação antes do envio**

Na aplicação:

Python

1

frame \= row.frame\_bytes

2

stored\_hash \= row.frame\_hash

3

 

4

calculated\_hash \= sha256(frame).digest()

5

 

6

if not constant\_time\_equal(calculated\_hash, stored\_hash):

7

move\_to\_dead\_letter(

8

outbox\_id=row.outbox\_id,

9

lease\_token=row.lease\_token,

10

error\_code="FRAME\_HASH\_MISMATCH",

11

)

12

raise StoredFrameCorrupted()

13

 

14

transport.send(frame)

Mostrar mais linhas

Essa verificação não recifra nada. Apenas confirma que os bytes persistidos ainda correspondem ao hash registrado.

---

# **10\. Confirmação do ACK**

O ACK deve conter ou autenticar:

Plain Text

1

session\_id

2

direction

3

epoch

4

sequence\_number

5

frame\_hash

6

result\_code

Mostrar mais linhas

Atualização:

SQL

1

UPDATE delta\_outbox

2

SET delivery\_status \= 'ACKNOWLEDGED',

3

acknowledged\_at \= CURRENT\_TIMESTAMP,

4

worker\_id \= NULL,

5

lease\_token \= NULL,

6

lease\_expires\_at \= NULL,

7

last\_error\_code \= NULL,

8

last\_error\_at \= NULL

9

WHERE outbox\_id \= :outbox\_id

10

AND delivery\_status \= 'IN\_FLIGHT'

11

AND lease\_token \= :lease\_token

12

AND frame\_hash \= :ack\_frame\_hash

13

RETURNING outbox\_id;

Mostrar mais linhas

O `lease_token` impede que um worker antigo confirme um registro que já foi reivindicado novamente.

Se nenhuma linha for retornada, não trate automaticamente como falha. Consulte o registro:

SQL

1

SELECT delivery\_status, frame\_hash

2

FROM delta\_outbox

3

WHERE outbox\_id \= :outbox\_id;

Mostrar mais linhas

Se já estiver `ACKNOWLEDGED` e o hash coincidir, o ACK é duplicado e idempotente.

---

# **11\. Recuperar leases expirados**

Um worker pode cair após mudar o estado para `IN_FLIGHT`. Nesse caso, outro processo precisa devolver o item para `PENDING`.

SQL

1

UPDATE delta\_outbox

2

SET delivery\_status \= 'PENDING',

3

worker\_id \= NULL,

4

lease\_token \= NULL,

5

lease\_expires\_at \= NULL,

6

last\_error\_code \= 'LEASE\_EXPIRED',

7

last\_error\_at \= CURRENT\_TIMESTAMP

8

WHERE delivery\_status \= 'IN\_FLIGHT'

9

AND lease\_expires\_at \< CURRENT\_TIMESTAMP

10

RETURNING outbox\_id;

Mostrar mais linhas

Essa operação não altera:

* `frame_bytes`;  
* `frame_hash`;  
* identidade lógica;  
* número de sequência;  
* material criptográfico.

A próxima tentativa retransmitirá exatamente o mesmo frame.

---

# **12\. Marcar como dead letter**

SQL

1

UPDATE delta\_outbox

2

SET delivery\_status \= 'DEAD\_LETTER',

3

dead\_lettered\_at \= CURRENT\_TIMESTAMP,

4

last\_error\_code \= :error\_code,

5

last\_error\_at \= CURRENT\_TIMESTAMP,

6

worker\_id \= NULL,

7

lease\_token \= NULL,

8

lease\_expires\_at \= NULL

9

WHERE outbox\_id \= :outbox\_id

10

AND delivery\_status IN ('PENDING', 'IN\_FLIGHT')

11

RETURNING outbox\_id;

Mostrar mais linhas

Possíveis motivos:

Plain Text

1

MAX\_ATTEMPTS\_EXCEEDED

2

FRAME\_HASH\_MISMATCH

3

UNSUPPORTED\_PROTOCOL\_VERSION

4

REMOTE\_SESSION\_CLOSED

5

PERMANENT\_TRANSPORT\_ERROR

Mostrar mais linhas

Não registre chaves, nonce derivado ou plaintext no `last_error_code`.

---

# **13\. Permissões mínimas**

Sugestão de papéis:

SQL

1

CREATE ROLE delta\_outbox\_writer NOLOGIN;

2

CREATE ROLE delta\_outbox\_worker NOLOGIN;

3

CREATE ROLE delta\_outbox\_reader NOLOGIN;

Mostrar mais linhas

Writer:

SQL

1

GRANT INSERT, SELECT

2

ON delta\_outbox

3

TO delta\_outbox\_writer;

Mostrar mais linhas

Worker:

SQL

1

GRANT SELECT ON delta\_outbox TO delta\_outbox\_worker;

2

 

3

GRANT UPDATE (

4

delivery\_status,

5

attempt\_count,

6

worker\_id,

7

lease\_token,

8

lease\_expires\_at,

9

first\_attempt\_at,

10

last\_attempt\_at,

11

acknowledged\_at,

12

dead\_lettered\_at,

13

last\_error\_code,

14

last\_error\_at

15

)

16

ON delta\_outbox

17

TO delta\_outbox\_worker;

Mostrar mais linhas

Evite conceder ao worker permissão para atualizar:

Plain Text

1

frame\_bytes

2

frame\_hash

3

session\_id

4

epoch

5

sequence\_number

Mostrar mais linhas

O trigger continua sendo uma defesa adicional.

---

# **14\. Política de exclusão**

Registros `PENDING` e `IN_FLIGHT` não devem ser excluídos.

Registros `ACKNOWLEDGED` só devem ser removidos depois de:

* encerramento ou expiração definitiva da época;  
* fim do período de retransmissão;  
* ausência de necessidade de auditoria;  
* confirmação de que o receptor ainda consegue detectar duplicatas antigas.

Exemplo de exclusão por política:

SQL

1

DELETE FROM delta\_outbox

2

WHERE delivery\_status \= 'ACKNOWLEDGED'

3

AND acknowledged\_at \< :retention\_cutoff;

Mostrar mais linhas

O valor de `retention_cutoff` deve ser definido pelo protocolo e pela política de operação. Não há um período universal seguro.

---

# **15\. Consulta de monitoramento**

SQL

1

SELECT

2

delivery\_status,

3

COUNT(\*) AS quantity,

4

MIN(created\_at) AS oldest\_created\_at,

5

MAX(attempt\_count) AS maximum\_attempts

6

FROM delta\_outbox

7

GROUP BY delivery\_status

8

ORDER BY delivery\_status;

Mostrar mais linhas

Registros úteis para alerta:

SQL

1

SELECT

2

outbox\_id,

3

session\_id,

4

direction,

5

epoch,

6

sequence\_number,

7

attempt\_count,

8

last\_error\_code,

9

last\_attempt\_at

10

FROM delta\_outbox

11

WHERE delivery\_status IN ('PENDING', 'IN\_FLIGHT')

12

AND attempt\_count \>= :warning\_threshold

13

ORDER BY attempt\_count DESC;

Mostrar mais linhas

---

# **16\. Invariantes que a tabela assegura**

A implementação deve manter:

∀r1,r2:RecordID⁡(r1)=RecordID⁡(r2)⇒r1=r2.\\forall r\_1,r\_2: \\operatorname{RecordID}(r\_1)=\\operatorname{RecordID}(r\_2) \\Rightarrow r\_1=r\_2.∀r1​,r2​:RecordID(r1​)=RecordID(r2​)⇒r1​=r2​. ∀r:H(r.frameBytes)=r.frameHash.\\forall r: H(r.\\mathsf{frameBytes})=r.\\mathsf{frameHash}.∀r:H(r.frameBytes)=r.frameHash. ACKNOWLEDGED↛PENDING.\\mathsf{ACKNOWLEDGED} \\not\\rightarrow \\mathsf{PENDING}.ACKNOWLEDGED→PENDING. retransmissa˜o(r)=send⁡(r.frameBytes).\\text{retransmissão}(r) \= \\operatorname{send}(r.\\mathsf{frameBytes}).retransmissa˜o(r)=send(r.frameBytes).

E, principalmente:

nenhuma retransmissa˜o chama novamente a AEAD\\boxed{ \\text{nenhuma retransmissão chama novamente a AEAD} }nenhuma retransmissa˜o chama novamente a AEAD​

## **Implementação mínima recomendada**

Para o primeiro protótipo:

1. use a tabela completa;  
2. grave o frame e o novo estado na mesma transação;  
3. proteja os campos criptográficos com trigger;  
4. reivindique com `FOR UPDATE SKIP LOCKED`;  
5. use lease com token exclusivo;  
6. valide o hash antes de cada envio;  
7. retransmita os mesmos bytes;  
8. reconheça o ACK por `RecordID + frame_hash`;  
9. mantenha a deduplicação correspondente no receptor.

A implementação mais robusta usa um trigger `BEFORE UPDATE FOR EACH ROW`. Ele compara os valores `OLD` e `NEW` e rejeita qualquer tentativa de alterar a identidade lógica ou os bytes criptográficos já persistidos. No PostgreSQL, funções de trigger de alteração de dados são declaradas sem argumentos, retornam `trigger` e recebem automaticamente os registros `OLD` e `NEW`. [\[postgresql.org\]](https://www.postgresql.org/docs/current/plpgsql-trigger.html)

# **1\. Trigger recomendado**

A função abaixo protege os campos imutáveis da `delta_outbox`:

SQL

1

CREATE OR REPLACE FUNCTION delta\_outbox\_protect\_immutable()

2

RETURNS TRIGGER

3

LANGUAGE plpgsql

4

SECURITY INVOKER

5

SET search\_path \= pg\_catalog, public

6

AS $function$

7

DECLARE

8

changed\_fields TEXT\[\] := ARRAY\[\\\]::TEXT\[\];

9

BEGIN

10

/\*

11

\* Identidade primária.

12

\*/

13

IF NEW.outbox\_id IS DISTINCT FROM OLD.outbox\_id THEN

14

changed\_fields := array\_append(

15

changed\_fields,

16

'outbox\_id'

17

);

18

END IF;

19

 

20

/\*

21

\* Identidade lógica do registro criptográfico.

22

\*/

23

IF NEW.session\_id IS DISTINCT FROM OLD.session\_id THEN

24

changed\_fields := array\_append(

25

changed\_fields,

26

'session\_id'

27

);

28

END IF;

29

 

30

IF NEW.direction IS DISTINCT FROM OLD.direction THEN

31

hanged\_fields := array\_append(

32

changed\_fields,

33

'direction'

34

);

35

END IF;

36

 

37

IF NEW.epoch IS DISTINCT FROM OLD.epoch THEN

38

changed\_fields := array\_append(

39

changed\_fields,

40

'epoch'

41

);

42

END IF;

43

 

44

IF NEW.sequence\_number IS DISTINCT FROM OLD.sequence\_number THEN

45

changed\_fields := array\_append(

46

changed\_fields,

47

'sequence\_number'

48

);

49

END IF;

50

 

51

/\*

52

\* Identidade do protocolo.

53

\*/

54

IF NEW.protocol\_version IS DISTINCT FROM OLD.protocol\_version THEN

55

changed\_fields := array\_append(

56

changed\_fields,

57

'protocol\_version'

58

);

59

END IF;

60

 

61

IF NEW.suite\_id\_hash IS DISTINCT FROM OLD.suite\_id\_hash THEN

62

changed\_fields := array\_append(

63

changed\_fields,

64

'suite\_id\_hash'

65

);

66

END IF;

67

 

68

/\*

69

\* Conteúdo criptográfico final.

70

\*/

71

IF NEW.frame\_bytes IS DISTINCT FROM OLD.frame\_bytes THEN

72

changed\_fields := array\_append(

73

changed\_fields,

74

'frame\_bytes'

75

);

76

END IF;

77

 

78

IF NEW.frame\_hash IS DISTINCT FROM OLD.frame\_hash THEN

79

changed\_fields := array\_append(

80

changed\_fields,

81

'frame\_hash'

82

);

83

END IF;

84

 

85

/\*

86

\* Data de criação original.

87

\*/

88

IF NEW.created\_at IS DISTINCT FROM OLD.created\_at THEN

89

changed\_fields := array\_append(

90

changed\_fields,

91

'created\_at'

92

);

93

END IF;

94

 

95

/\*

96

\* Rejeitar a atualização caso algum campo protegido

97

\* tenha sido alterado.

98

\*/

99

IF cardinality(changed\_fields) \> 0 THEN

100

RAISE EXCEPTION

101

USING

102

ERRCODE \= 'integrity\_constraint\_violation',

103

MESSAGE \= format(

104

'Tentativa de alterar campos imutáveis da delta\_outbox: %s',

105

array\_to\_string(changed\_fields, ', ')

106

),

107

DETAIL \= format(

108

'outbox\_id=%s; tabela=%I.%I',

109

OLD.outbox\_id,

110

TG\_TABLE\_SCHEMA,

111

TG\_TABLE\_NAME

112

),

113

HINT \=

114

'Crie um novo registro. Não altere a identidade ou o frame criptográfico já persistido.';

115

END IF;

116

 

117

RETURN NEW;

118

END;

119

$function$;

Mostrar mais linhas

`IS DISTINCT FROM` é preferível a `<>` porque trata `NULL` como um valor comparável. Assim, uma transição de `NULL` para algum valor, ou o inverso, é detectada corretamente. [\[postgresql.org\]](https://www.postgresql.org/docs/current/functions-comparison.html)

---

# **2\. Associar a função à tabela**

SQL

1

CREATE TRIGGER delta\_outbox\_protect\_immutable\_trg

2

BEFORE UPDATE ON delta\_outbox

3

FOR EACH ROW

4

EXECUTE FUNCTION delta\_outbox\_protect\_immutable();

Mostrar mais linhas

Um trigger `BEFORE` é executado antes que a atualização da linha seja tentada. Um trigger `FOR EACH ROW` é chamado separadamente para cada linha modificada. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-createtrigger.html)

Se uma instrução tentar alterar cem linhas, a função será executada para cada uma delas.

---

# **3\. Versão mais compacta**

Quando não for necessário informar exatamente quais colunas foram alteradas, a função pode ser reduzida:

SQL

1

CREATE OR REPLACE FUNCTION delta\_outbox\_protect\_immutable()

2

RETURNS TRIGGER

3

LANGUAGE plpgsql

4

SECURITY INVOKER

5

SET search\_path \= pg\_catalog, public

6

AS $function$

7

BEGIN

8

IF ROW(

9

NEW.outbox\_id,

10

NEW.session\_id,

11

NEW.direction,

12

NEW.epoch,

13

NEW.sequence\_number,

14

NEW.protocol\_version,

15

NEW.suite\_id\_hash,

16

NEW.frame\_bytes,

17

NEW.frame\_hash,

18

NEW.created\_at

19

)

20

IS DISTINCT FROM

21

ROW(

22

OLD.outbox\_id,

23

OLD.session\_id,

24

OLD.direction,

25

OLD.epoch,

26

OLD.sequence\_number,

27

OLD.protocol\_version,

28

OLD.suite\_id\_hash,

29

OLD.frame\_bytes,

30

OLD.frame\_hash,

31

OLD.created\_at

32

)

33

THEN

34

RAISE EXCEPTION

35

USING

36

ERRCODE \= 'integrity\_constraint\_violation',

37

MESSAGE \=

38

'Tentativa de alterar campos imutáveis da delta\_outbox',

39

DETAIL \= format(

40

'outbox\_id=%s',

41

OLD.outbox\_id

42

);

43

END IF;

44

 

45

RETURN NEW;

46

END;

47

$function$;

Mostrar mais linhas

Essa versão é menor, mas dificulta identificar qual campo provocou a rejeição.

Para o desenvolvimento do ΔH-KEM, recomendo a primeira versão, porque ela facilita testes, auditoria e diagnóstico.

---

# **4\. Limitar o trigger apenas às colunas protegidas**

Também é possível declarar o trigger para disparar somente quando as colunas imutáveis aparecem no comando `UPDATE`:

SQL

1

CREATE TRIGGER delta\_outbox\_protect\_immutable\_trg

2

BEFORE UPDATE OF

3

outbox\_id,

4

session\_id,

5

direction,

6

epoch,

7

sequence\_number,

8

protocol\_version,

9

suite\_id\_hash,

10

frame\_bytes,

11

frame\_hash,

12

created\_at

13

ON delta\_outbox

14

FOR EACH ROW

15

EXECUTE FUNCTION delta\_outbox\_protect\_immutable();

Mostrar mais linhas

A sintaxe de `CREATE TRIGGER` permite especificar `UPDATE OF coluna1, coluna2, ...`. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-createtrigger.html)

Entretanto, para proteção defensiva, prefiro:

SQL

1

BEFORE UPDATE ON delta\_outbox

Mostrar mais linhas

Isso permite que a função valide a linha em toda atualização operacional, inclusive após futuras alterações no esquema.

---

# **5\. Campos que podem continuar mutáveis**

O trigger não bloqueia campos operacionais como:

Plain Text

1

delivery\_status

2

attempt\_count

3

worker\_id

4

lease\_token

5

lease\_expires\_at

6

last\_error\_code

7

last\_error\_at

8

first\_attempt\_at

9

last\_attempt\_at

10

acknowledged\_at

11

dead\_lettered\_at

Mostrar mais linhas

Por exemplo, esta atualização permanece válida:

SQL

1

UPDATE delta\_outbox

2

SET delivery\_status \= 'IN\_FLIGHT',

3

attempt\_count \= attempt\_count \+ 1,

4

worker\_id \= 'worker-03',

5

lease\_token \= gen\_random\_uuid(),

6

lease\_expires\_at \= CURRENT\_TIMESTAMP \+ INTERVAL '30 seconds',

7

last\_attempt\_at \= CURRENT\_TIMESTAMP

8

WHERE outbox\_id \= :outbox\_id;

Mostrar mais linhas

Esta atualização deve falhar:

SQL

1

UPDATE delta\_outbox

2

SET frame\_bytes \= :different\_frame

3

WHERE outbox\_id \= :outbox\_id;

Mostrar mais linhas

O mesmo vale para:

SQL

1

UPDATE delta\_outbox

2

SET sequence\_number \= sequence\_number \+ 1

3

WHERE outbox\_id \= :outbox\_id;

Mostrar mais linhas

Depois de persistido, um frame não pode ser transferido para outro número de sequência.

---

# **6\. Testes do trigger**

## **6.1 Preparar um registro**

SQL

1

INSERT INTO delta\_outbox (

2

outbox\_id,

3

session\_id,

4

direction,

5

epoch,

6

sequence\_number,

7

protocol\_version,

8

suite\_id\_hash,

9

frame\_bytes,

10

frame\_hash,

11

delivery\_status

12

)

13

VALUES (

14

'11111111-1111-1111-1111-111111111111',

15

decode('aabbccdd', 'hex'),

16

0,

17

0,

18

1,

19

1,

20

digest('suite-v1', 'sha256'),

21

convert\_to('frame original', 'UTF8'),

22

digest(

23

convert\_to('frame original', 'UTF8'),

24

'sha256'

25

),

26

'PENDING'

27

);

Mostrar mais linhas

## **6.2 Atualização operacional permitida**

SQL

1

UPDATE delta\_outbox

2

SET delivery\_status \= 'IN\_FLIGHT',

3

attempt\_count \= 1,

4

worker\_id \= 'worker-test',

5

lease\_token \= '22222222-2222-2222-2222-222222222222',

6

lease\_expires\_at \= CURRENT\_TIMESTAMP \+ INTERVAL '30 seconds'

7

WHERE outbox\_id \=

8

'11111111-1111-1111-1111-111111111111';

Mostrar mais linhas

Resultado esperado:

Plain Text

1

UPDATE 1

Mostrar mais linhas

## **6.3 Alteração do frame proibida**

SQL

1

UPDATE delta\_outbox

2

SET frame\_bytes \= convert\_to('frame alterado', 'UTF8')

3

WHERE outbox\_id \=

4

'11111111-1111-1111-1111-111111111111';

Mostrar mais linhas

Resultado esperado:

Plain Text

1

ERROR:

2

Tentativa de alterar campos imutáveis da delta\_outbox:

3

frame\_bytes

Mostrar mais linhas

## **6.4 Alteração simultânea do frame e do hash**

Mesmo que alguém tente tornar o novo hash coerente:

SQL

1

UPDATE delta\_outbox

2

SET frame\_bytes \= convert\_to('frame alterado', 'UTF8'),

3

frame\_hash \= digest(

4

convert\_to('frame alterado', 'UTF8'),

5

'sha256'

6

)

7

WHERE outbox\_id \=

8

'11111111-1111-1111-1111-111111111111';

Mostrar mais linhas

o trigger deve rejeitar:

Plain Text

1

frame\_bytes, frame\_hash

Mostrar mais linhas

Isso demonstra por que apenas o `CHECK`:

SQL

1

frame\_hash \= digest(frame\_bytes, 'sha256')

Mostrar mais linhas

não basta. O `CHECK` verificaria consistência entre os novos valores, mas não impediria a substituição simultânea de ambos.

---

# **7\. Teste transacional automatizado**

SQL

1

DO $test$

2

DECLARE

3

immutable\_change\_rejected BOOLEAN := FALSE;

4

BEGIN

5

BEGIN

6

UPDATE delta\_outbox

7

SET epoch \= epoch \+ 1

8

WHERE outbox\_id \=

9

'11111111-1111-1111-1111-111111111111';

10

 

11

EXCEPTION

12

WHEN integrity\_constraint\_violation THEN

13

immutable\_change\_rejected := TRUE;

14

END;

15

 

16

IF NOT immutable\_change\_rejected THEN

17

RAISE EXCEPTION

18

'TESTE FALHOU: alteração imutável foi aceita';

19

END IF;

20

 

21

RAISE NOTICE

22

'TESTE PASSOU: alteração imutável rejeitada';

23

END;

24

$test$;

Mostrar mais linhas

---

# **8\. Proibir exclusões acidentais**

Imutabilidade de campos não impede `DELETE`. Se a política determinar que registros não confirmados não podem ser apagados, crie outro trigger:

SQL

1

CREATE OR REPLACE FUNCTION delta\_outbox\_protect\_delete()

2

RETURNS TRIGGER

3

LANGUAGE plpgsql

4

SECURITY INVOKER

5

SET search\_path \= pg\_catalog, public

6

AS $function$

7

BEGIN

8

IF OLD.delivery\_status \<\> 'ACKNOWLEDGED' THEN

9

RAISE EXCEPTION

10

USING

11

ERRCODE \= 'integrity\_constraint\_violation',

12

MESSAGE \=

13

'Registro não confirmado não pode ser excluído',

14

DETAIL \= format(

15

'outbox\_id=%s; status=%s',

16

OLD.outbox\_id,

17

OLD.delivery\_status

18

);

19

END IF;

20

 

21

RETURN OLD;

22

END;

23

$function$;

Mostrar mais linhas

Associe:

SQL

1

CREATE TRIGGER delta\_outbox\_protect\_delete\_trg

2

BEFORE DELETE ON delta\_outbox

3

FOR EACH ROW

4

EXECUTE FUNCTION delta\_outbox\_protect\_delete();

Mostrar mais linhas

O `OLD` está disponível em triggers de `UPDATE` e `DELETE`, enquanto `NEW` está disponível em triggers de `INSERT` e `UPDATE`. [\[postgresql.org\]](https://www.postgresql.org/docs/current/plpgsql-trigger.html)

---

# **9\. Evitar bypass por `TRUNCATE`**

Triggers de linha não impedem necessariamente:

SQL

1

TRUNCATE delta\_outbox;

Mostrar mais linhas

Para ambientes mais controlados:

1. não conceda privilégio `TRUNCATE` ao usuário da aplicação;  
2. não torne a aplicação proprietária da tabela;  
3. conceda apenas os privilégios necessários;  
4. considere um trigger de instrução específico para `TRUNCATE` se a política exigir defesa adicional.

Exemplo:

SQL

1

REVOKE TRUNCATE ON delta\_outbox FROM PUBLIC;

2

REVOKE TRUNCATE ON delta\_outbox FROM delta\_outbox\_worker;

3

REVOKE DELETE ON delta\_outbox FROM delta\_outbox\_worker;

Mostrar mais linhas

A sintaxe oficial permite triggers para o evento `TRUNCATE`, mas somente no nível de instrução. [\[postgresql.org\]](https://www.postgresql.org/docs/current/sql-createtrigger.html)

---

# **10\. Permissões continuam necessárias**

O trigger é defesa adicional, não substituto da autorização por colunas.

O worker deveria receber apenas:

SQL

1

GRANT UPDATE (

2

delivery\_status,

3

attempt\_count,

4

worker\_id,

5

lease\_token,

6

lease\_expires\_at,

7

first\_attempt\_at,

8

last\_attempt\_at,

9

acknowledged\_at,

10

dead\_lettered\_at,

11

last\_error\_code,

12

last\_error\_at

13

)

14

ON delta\_outbox

15

TO delta\_outbox\_worker;

Mostrar mais linhas

Não conceda permissão de atualização para:

Plain Text

1

session\_id

2

direction

3

epoch

4

sequence\_number

5

frame\_bytes

6

frame\_hash

7

suite\_id\_hash

8

protocol\_version

9

created\_at

Mostrar mais linhas

Assim, há duas camadas:

restric¸a˜o de privileˊgios+trigger de imutabilidade\\boxed{ \\text{restrição de privilégios} \+ \\text{trigger de imutabilidade} }restric¸​a˜o de privileˊgios+trigger de imutabilidade​

---

# **11\. Cuidado com o proprietário e administradores**

Um proprietário da tabela ou administrador com privilégios suficientes pode desabilitar triggers, alterar funções ou modificar diretamente o esquema. Portanto, esse trigger protege contra:

* defeitos da aplicação;  
* consultas operacionais erradas;  
* atualizações acidentais;  
* workers com permissões limitadas.

Ele não protege contra um administrador do banco deliberadamente malicioso.

Para evidência contra alterações administrativas, seria necessário acrescentar mecanismos externos, como:

* log append-only independente;  
* checkpoint assinado;  
* replicação de auditoria;  
* hash ancorado fora do mesmo banco.

# **Implementação recomendada**

Use conjuntamente:

Plain Text

1

CHECK do hash

2

\+ UNIQUE do RecordID

3

\+ trigger de imutabilidade

4

\+ privilégios por coluna

5

\+ proteção contra DELETE/TRUNCATE

6

\+ auditoria externa quando necessária

Mostrar mais linhas

O trigger impede que a retransmissão deixe de ser idempotente por alteração posterior do frame. Depois que os bytes são inseridos, o único comportamento permitido é mudar o estado operacional e retransmitir exatamente o conteúdo originalmente persistido.

