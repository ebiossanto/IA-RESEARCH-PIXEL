# ΔH-KEM: Encapsulamento Pós-Quântico com Transporte Homotópico, Estado Topológico e Orçamento de Informação Estrutural

**Documento de continuidade técnica**  
**Autor da linha de pesquisa:** Euzebio Soares Dos Santos  
**Versão:** 0.2, programa de pesquisa e especificação preliminar  
**Data:** 20 de setembro de 2026  
**Status:** construção experimental não auditada, não indicada para uso em produção

---

## Resumo

Este documento consolida e desenvolve uma proposta de criptografia pós-quântica denominada **ΔH-KEM**. A construção combina quatro elementos:

1. um mecanismo de encapsulamento de chaves baseado em Module-LWE, inicialmente ML-KEM;
2. uma máquina de estados topológica discreta;
3. codificação de estados semânticos por classes de homotopia ou por ciclos de um complexo celular;
4. uma medida explícita de vazamento denominada **orçamento de informação estrutural**.

A proposta corrige uma intuição inicial que atribuía segurança a deformações caóticas ou fractais. Uma deformação pública, bijetiva e eficientemente invertível é apenas uma mudança de representação e não acrescenta segurança. Por isso, a confidencialidade de ΔH-KEM não é atribuída à topologia. Ela é reduzida aos componentes criptográficos convencionais. A topologia é usada para vincular conteúdo, contexto, ordem, histórico e evolução de estado.

A contribuição candidata a originalidade é a combinação formal de:

\[
\text{Module-LWE}
+\text{ transporte homotópico dependente de estado}
+\text{ histórico autenticado}
+\text{ orçamento }\Delta I.
\]

O documento apresenta definições, resultados negativos, construção formal, pseudocódigo, provas de correção, esboço de segurança por jogos, métricas informacionais, modelo de ameaças, ataques obrigatórios, experimentos reproduzíveis, critérios de falsificação e um roteiro para continuidade. Nenhuma afirmação de ineditismo ou segurança final é feita sem revisão bibliográfica e criptoanálise independentes.

---

## 1. Objetivo e escopo

O objetivo não é substituir ML-KEM por uma hipótese topológica ainda não validada. O objetivo é construir um protocolo stateful no qual uma chave pós-quântica estabeleça uma trajetória secreta por um espaço combinatório, e no qual cada mensagem seja autenticada não apenas pelo conteúdo, mas também por sua posição nessa trajetória.

O protocolo pretende oferecer, em diferentes níveis de maturidade:

- confidencialidade ancorada em um KEM pós-quântico;
- integridade de conteúdo e de sequência;
- vinculação a contexto e transcrição;
- detecção de exclusão, inserção, reordenação e rollback;
- separação criptográfica entre sessões;
- evolução de chaves com apagamento de estados anteriores;
- mensuração formal do vazamento estrutural;
- invariantes topológicos internos para verificação de consistência.

Não se afirma, nesta versão:

- que decompor os transportes seja um novo problema difícil;
- que a topologia aumente os bits de segurança fornecidos por ML-KEM;
- que haja forward secrecy completa apenas por atualizar chaves com hash;
- que haja post-compromise security sem introdução posterior de entropia desconhecida pelo atacante;
- que a construção esteja pronta para implementação operacional.

---

## 2. Princípios de projeto

### 2.1 Separação entre fundamento de segurança e mecanismo estrutural

A confidencialidade primária deve permanecer ligada a uma hipótese estudada. A camada topológica deve ter funções claramente identificáveis e testáveis.

### 2.2 Discretização exata

Difeomorfismos contínuos arbitrários são inadequados como primitiva de implementação porque introduzem precisão numérica, ausência de representação canônica e dificuldades de inversão exata. O sistema usa automorfismos combinatórios de um complexo celular finito, ou ações exatas sobre cadeias, ciclos ou apresentações finitas de grupos.

### 2.3 Nenhuma segurança por obscuridade geométrica

Montanhas, vales, caos e fractais podem servir como metáforas, mas não como demonstração de segurança.

### 2.4 Toda camada deve admitir teste de falsificação

Para cada propriedade, deve existir um ataque ou experimento que possa refutá-la.

### 2.5 Domínios criptográficos separados

Chaves para AEAD, transporte, derivação de estado, padding e invariantes devem ser derivadas com rótulos distintos.

---

## 3. Base criptográfica

### 3.1 KEM

Seja

\[
\mathsf{KEM}=(\mathsf{KeyGen},\mathsf{Encaps},\mathsf{Decaps}).
\]

O protótipo deve usar uma implementação validada de ML-KEM, não uma reimplementação artesanal. O padrão FIPS 203 especifica ML-KEM e relaciona sua segurança à dificuldade de Module-LWE. O NIST registra também uma nota de planejamento de 17 de novembro de 2025 sobre uma correção futura, portanto uma implementação deve acompanhar a versão e as erratas oficiais.

### 3.2 KDF, PRF, hash e AEAD

Assumimos primitivas:

\[
\mathsf{KDF},\quad \mathsf{PRF},\quad H,\quad \mathsf{AEAD}.
\]

A especificação final deverá fixar algoritmos, tamanhos, limites de uso, formato de nonces e política de erros. Nesta fase, tratamos essas primitivas abstratamente.

### 3.3 Segurança desejada do KEM

Para composição robusta, a meta é IND-CCA. O KEM serve para estabelecer um segredo de sessão; a proteção de mensagens é realizada por AEAD usando chaves derivadas.

---

## 4. Base topológica e combinatória

### 4.1 Complexo celular finito

Seja \(K\) um complexo celular finito e conexo. Seus grupos de cadeias sobre \(\mathbb Z_p\) são

\[
C_k(K;\mathbb Z_p),
\]

com operadores de bordo

\[
\partial_k:C_k\to C_{k-1}
\]

satisfazendo

\[
\partial_{k-1}\partial_k=0.
\]

Definem-se:

\[
Z_k=\ker\partial_k,\qquad
B_k=\operatorname{im}\partial_{k+1},\qquad
H_k=Z_k/B_k.
\]

A homologia celular oferece uma representação computável por matrizes de bordo.

### 4.2 Grupo fundamental

Escolhido um vértice-base \(v_0\), o grupo fundamental \(\pi_1(K,v_0)\) é formado por classes de homotopia de laços baseados em \(v_0\), com produto dado por concatenação.

### 4.3 Superfície de gênero pelo menos dois

Uma instância conceitualmente rica usa uma superfície orientável fechada \(\Sigma_g\), \(g\ge 2\), com apresentação

\[
\pi_1(\Sigma_g)=
\left\langle
a_1,b_1,\ldots,a_g,b_g
\;\middle|\;
\prod_{i=1}^{g}[a_i,b_i]=1
\right\rangle.
\]

Esse grupo é não abeliano. Isso evita a trivialização imediata do toro, cujo grupo fundamental é \(\mathbb Z^n\).

### 4.4 Duas representações paralelas

A pesquisa deve manter duas versões:

- **versão H1**, baseada em homologia, eficiente e linearizável;
- **versão π1**, baseada no grupo fundamental, mais expressiva e mais difícil de implementar corretamente.

A versão H1 deve ser o primeiro protótipo. A versão π1 só deve avançar após forma normal, codificação injetiva e verificação de equivalência bem definidas.

---

## 5. Resultados negativos fundamentais

### 5.1 Deformação pública não aumenta a segurança

**Proposição 1.** Seja \(F:X\to X\) uma bijeção pública, eficientemente computável e com inversa eficientemente computável. Se

\[
\mathsf{Enc}^F_{pk}(m;r)=F(\mathsf{Enc}_{pk}(m;r)),
\]

então qualquer adversário contra o sistema deformado induz um adversário de igual vantagem contra o sistema original, desconsiderado o custo de avaliar \(F\).

**Prova.** Recebido um desafio \(c^\star\) do sistema original, a redução calcula \(F(c^\star)\) e o entrega ao adversário do sistema deformado. A distribuição é exatamente a esperada por esse adversário. Sua resposta é reutilizada sem alteração. Logo, as vantagens são iguais. \(\square\)

**Consequência.** Deformação geométrica pública é codificação, não segurança adicional.

### 5.2 O toro não fornece não linearidade topológica suficiente

Para \(\mathbb T^n=\mathbb R^n/\mathbb Z^n\),

\[
\pi_1(\mathbb T^n)\cong\mathbb Z^n.
\]

Um automorfismo induzido atua por uma matriz de \(GL(n,\mathbb Z)\). Portanto, mensagens representadas apenas por classes de laços no toro tornam-se vetores inteiros submetidos a transformações lineares.

### 5.3 A órbita não mede automaticamente segurança

Uma órbita grande pode ser fácil de reconhecer, enumerar ou distinguir por invariantes. Assim,

\[
\log_2|\operatorname{Orb}(x)|
\]

não deve ser chamada de “bits de segurança”. É somente uma medida combinatória.

### 5.4 Dificuldade de decomposição não basta

Mesmo que seja difícil recuperar a sequência exata de transformações, pode ser fácil recuperar uma sequência equivalente, a ação final, um invariante suficiente ou diretamente a mensagem. O problema de segurança deve ser definido pela meta do atacante, não pela dificuldade estética do problema escolhido pelo projetista.

---

## 6. Visão geral de ΔH-KEM

### 6.1 Estado de sessão

Na etapa \(j\), o estado local é

\[
\mathsf{st}_j=(R_j,T_j,h_j,j,\mathcal W_j),
\]

onde:

- \(R_j\) é a chave raiz;
- \(T_j\) é a chave de transporte;
- \(h_j\) é o hash da transcrição;
- \(j\) é o contador;
- \(\mathcal W_j\) contém a informação mínima para mensagens fora de ordem, se essa funcionalidade for habilitada.

### 6.2 Trajetória

A transformação elementar é

\[
\phi_j=\mathsf{Select}(\mathsf{PRF}_{T_j}(\mathsf{ctx}\|j\|h_{j-1})).
\]

O transporte acumulado é

\[
\Phi_j=\phi_j\circ\Phi_{j-1},\qquad \Phi_0=\mathrm{id}.
\]

### 6.3 Mensagem como classe

Uma mensagem \(m_j\) é codificada como

\[
w_j=\mathsf{Code}(m_j).
\]

A representação transportada é

\[
\widetilde w_j=(\Phi_j)_*(w_j).
\]

O valor serializado de \(\widetilde w_j\) permanece dentro da AEAD. A representação topológica não deve ficar exposta até que experimentos demonstrem ausência de distinguishers úteis.

---

## 7. Algoritmos formais

### 7.1 Inicialização do receptor

```text
Setup(1^lambda):
    (pk, sk) <- KEM.KeyGen(1^lambda)
    publicar pk e parâmetros públicos P
    manter sk em armazenamento protegido
    retornar (pk, sk, P)
```

### 7.2 Abertura pelo remetente

```text
OpenSender(pk, ctx):
    (c_kem, ss) <- KEM.Encaps(pk)
    salt <- H("DH-KEM/salt" || c_kem || ctx)
    material <- KDF(ss, salt,
                    "DH-KEM/root|transport|header|pad")
    separar material em R_0, T_0, A_0, P_0
    h_0 <- H("DH-KEM/transcript/v1" || params_id || c_kem || ctx)
    state <- (R_0, T_0, A_0, P_0, h_0, 0, id)
    apagar ss e material temporário
    retornar (c_kem, state)
```

### 7.3 Abertura pelo receptor

```text
OpenReceiver(sk, c_kem, ctx):
    ss <- KEM.Decaps(sk, c_kem)
    derivar o mesmo estado inicial do remetente
    se Decaps sinalizar falha segundo a API adotada, rejeitar
    apagar ss e material temporário
    retornar state
```

### 7.4 Cifragem de um registro

```text
EncryptRecord(state, message, metadata):
    parse state as (R, T, A, P, h, j, Phi)
    j <- j + 1

    z <- PRF_T("transport" || ctx || j || h)
    phi <- Select(z)
    Phi <- Compose(phi, Phi)

    w <- Code(message)
    w_tilde <- Action(Phi, w)
    x <- CanonicalSerialize(w_tilde)

    pad_len <- PadPolicy(P, len(x), metadata)
    payload <- EncodeLength(len(x)) || x || RandomPadding(pad_len)

    M_j <- KDF(R, "message" || ctx || j || h)
    nonce <- NonceDerive(M_j, ctx, j, h)
    ad <- params_id || c_kem_hash || ctx || j || h || metadata
    c <- AEAD.Enc(M_j, nonce, payload, ad)

    h_new <- H("transcript" || h || j || H(c) || H(metadata))
    R_new <- KDF(R, "step" || h_new || j)
    T_new <- KDF(T, "transport-step" || h_new || j)
    A_new <- KDF(A, "auth-step" || h_new || j)
    P_new <- KDF(P, "pad-step" || h_new || j)

    apagar R, T, A, P, M_j, z, phi e temporários
    new_state <- (R_new, T_new, A_new, P_new, h_new, j, Phi)
    retornar (c, metadata, new_state)
```

### 7.5 Decifragem de um registro

```text
DecryptRecord(state, c, metadata):
    derivar j, phi, Phi, M_j, nonce e ad como no remetente
    payload <- AEAD.Dec(M_j, nonce, c, ad)
    se falhar, retornar um único erro uniforme e não alterar o estado

    (ell, x, pad) <- Parse(payload)
    validar formato e padding em tempo tão uniforme quanto possível
    w_tilde <- CanonicalDeserialize(x)
    w <- InverseAction(Phi, w_tilde)
    message <- Decode(w)
    se Decode falhar, retornar o mesmo erro uniforme

    atualizar h, R, T, A e P no mesmo padrão
    apagar chaves e temporários antigos
    retornar (message, new_state)
```

### 7.6 Regra transacional

O estado só pode ser confirmado depois de autenticação, parsing, inversão e decodificação bem-sucedidos. Em caso de falha, nenhuma atualização parcial deve persistir.

---

## 8. Seleção de transportes

### 8.1 Família finita de geradores

Seja

\[
\mathcal S=\{s_1,\ldots,s_r\}
\]

um conjunto público de automorfismos celulares invertíveis. A função Select interpreta a saída pseudoaleatória como uma palavra curta:

\[
\phi_j=s_{i_1}^{\epsilon_1}\cdots s_{i_d}^{\epsilon_d},
\qquad \epsilon_k\in\{-1,+1\}.
\]

### 8.2 Condição de mapa de cadeia

Se \(S_k\) representa a ação em \(C_k\), deve valer

\[
\partial_k S_k=S_{k-1}\partial_k.
\]

Essa identidade deve ser verificada exatamente para cada gerador no carregamento dos parâmetros.

### 8.3 Invertibilidade

Cada matriz \(S_k\) deve ser invertível no anel ou corpo escolhido. Sobre \(\mathbb Z_p\), exige-se determinante não nulo módulo \(p\).

### 8.4 Evitar colapso algébrico

Se todas as ações comutarem ou forem simultaneamente diagonalizáveis de maneira útil, a trajetória poderá ser reduzida a estatísticas simples. Deve-se medir:

- ordem dos geradores;
- tamanho do subgrupo gerado;
- centralizadores;
- estabilizadores de códigos;
- espectro das matrizes;
- dimensões de subespaços invariantes;
- colisões entre palavras de geradores.

---

## 9. Codificação de mensagens

### 9.1 Requisitos

A função

\[
\mathsf{Code}:\mathcal M\to\mathcal C
\]

deve ser:

- injetiva no domínio declarado;
- canônica;
- eficiente;
- com comprimento controlado;
- resistente a ambiguidades de parsing;
- compatível com a ação e sua inversa.

### 9.2 Codificação homológica inicial

Para um protótipo, escolha uma base de \(H_1(K;\mathbb Z_p)\) e codifique blocos em vetores:

\[
\mathsf{Code}(m)=Gm+r(m),
\]

onde \(G\) é uma matriz geradora pública e \(r(m)\) adiciona redundância determinística de detecção. Essa codificação não fornece sigilo e não deve ser confundida com código corretor de erros seguro.

### 9.3 Codificação no grupo fundamental

Para a versão π1, uma opção é construir um prefix code de palavras reduzidas em geradores, excluindo formas que possam colidir pelas relações do grupo. A injetividade deve ser provada para o subconjunto escolhido, não apenas testada em amostras.

### 9.4 Padding

Sem padding, o comprimento de \(\mathsf{Serialize}(\widetilde w)\) pode revelar a mensagem. Recomenda-se uma das políticas:

- comprimento fixo por tipo de registro;
- buckets públicos de tamanho;
- padding probabilístico com limite explícito de vazamento.

Defina \(L\) como o comprimento observado. O vazamento de comprimento é

\[
\varepsilon_{\rm len}\ 
\text{ou, informacionalmente,}\ I(M;L).
\]

---

## 10. Correção

### Teorema 1

Suponha:

1. correção do KEM;
2. correção da AEAD;
3. \(\Phi_j\) invertível;
4. serialização e desserialização inversas no domínio válido;
5. \(\mathsf{Decode}(\mathsf{Code}(m))=m\).

Então, na ausência de corrupção, \(\mathsf{DecryptRecord}\) recupera \(m_j\).

### Prova

A cifra autenticada devolve exatamente o payload produzido. Logo, o receptor recupera \(\widetilde w_j\). Como

\[
\widetilde w_j=(\Phi_j)_*(w_j),
\]

e \(\Phi_j\) é invertível,

\[
(\Phi_j^{-1})_*(\widetilde w_j)=w_j.
\]

Finalmente,

\[
\mathsf{Decode}(w_j)=
\mathsf{Decode}(\mathsf{Code}(m_j))=m_j.
\]

\(\square\)

### Observação sobre sincronização

A prova pressupõe estados sincronizados. Perda, duplicação ou entrega fora de ordem exige um mecanismo adicional.

---

## 11. Modelos de entrega

### 11.1 Perfil estrito

Mensagens devem chegar em ordem e sem lacunas. É a primeira versão a implementar e analisar.

### 11.2 Perfil com janela

Mantém-se uma janela de chaves derivadas para índices futuros:

\[
\mathcal W_j=\{(i,M_i,\Phi_i):j<i\le j+W\}.
\]

Isso aumenta:

- superfície de memória;
- risco de reutilização;
- complexidade de rollback;
- dificuldade da prova.

### 11.3 Regra de consumo único

Cada chave de mensagem e estado de transporte deve ser marcado como consumido exatamente uma vez. A persistência deve resistir a reinício do processo.

---

## 12. Informação estrutural ΔI

### 12.1 Variáveis

Sejam:

- \(S_j\): estado estrutural secreto;
- \(V_{j-1}\): visão do adversário antes do registro;
- \(C_j\): nova observação;
- \(V_j=(V_{j-1},C_j)\).

### 12.2 Vazamento incremental de Shannon

Defina

\[
\Delta I_j
=H(S_j\mid V_{j-1})-H(S_j\mid V_j).
\]

Pela identidade da informação mútua condicional,

\[
\boxed{\Delta I_j=I(S_j;C_j\mid V_{j-1}).}
\]

Logo,

\[
\Delta I_j\ge 0.
\]

### Prova

Por definição,

\[
I(X;Y\mid Z)=H(X\mid Z)-H(X\mid Y,Z).
\]

Substituindo \(X=S_j\), \(Y=C_j\) e \(Z=V_{j-1}\), e observando que \((C_j,V_{j-1})=V_j\), obtém-se a igualdade. A não negatividade segue da não negatividade da informação mútua. \(\square\)

### 12.3 Vazamento acumulado

Se o estado de interesse for fixo, \(S\), e a transcrição for \(C_{1:t}\), então a regra da cadeia fornece

\[
I(S;C_{1:t})
=\sum_{j=1}^{t}I(S;C_j\mid C_{1:j-1}).
\]

Portanto, o orçamento total é aditivo em termos condicionais.

### 12.4 Min-entropia operacional

Defina a vulnerabilidade média de adivinhação:

\[
P_{\rm guess}(S\mid V)
=\mathbb E_v\max_s\Pr[S=s\mid V=v].
\]

A min-entropia condicional média correspondente é

\[
H_\infty(S\mid V)=-\log_2P_{\rm guess}(S\mid V).
\]

Defina

\[
\Delta I_j^{(\infty)}=
H_\infty(S_j\mid V_{j-1})-
H_\infty(S_j\mid V_j).
\]

Essa medida se relaciona diretamente à melhora do melhor ataque de adivinhação.

### 12.5 Cuidado metodológico

Estimativas empíricas de informação mútua em alta dimensão podem ser enviesadas. Resultados devem incluir intervalo de confiança, descrição do estimador, tamanho da amostra e testes em dados sintéticos onde o valor verdadeiro seja conhecido.

---

## 13. Gap estrutural de órbita

Dada uma ação de grupo \(G\curvearrowright X\), defina

\[
\operatorname{Orb}(x)=\{g\cdot x:g\in G\},
\]

\[
\operatorname{Stab}(x)=\{g\in G:g\cdot x=x\}.
\]

Para \(G\) finito, o teorema órbita-estabilizador dá

\[
|\operatorname{Orb}(x)|=
\frac{|G|}{|\operatorname{Stab}(x)|}.
\]

Defina

\[
\Delta I_{\rm orb}(x)
=\log_2|\operatorname{Orb}(x)|
=\log_2|G|-\log_2|\operatorname{Stab}(x)|.
\]

Essa grandeza mede diversidade de representações sob a ação. Ela não mede indistinguibilidade computacional.

### 13.1 Perfil mínimo desejável

Para o conjunto de códigos \(\mathcal C\), deseja-se evitar outliers:

\[
\min_{x\in\mathcal C}|\operatorname{Orb}(x)|
\]

não deve ser drasticamente menor do que a mediana das órbitas. Mensagens com órbitas pequenas podem formar classes reconhecíveis.

### 13.2 Entropia efetiva da órbita

Se a distribuição sobre a órbita não for uniforme, use

\[
H(G\cdot x)
\]

ou min-entropia, em vez de \(\log_2|\operatorname{Orb}(x)|\).

---

## 14. Invariante homológico autenticado

Pode-se derivar uma matriz secreta \(B_j\) e calcular

\[
\sigma_j=B_j[\widetilde w_j]\pmod p.
\]

O par \((\widetilde w_j,\sigma_j)\) é cifrado pela AEAD.

Na recepção, verifica-se

\[
\sigma_j\stackrel{?}{=}B_j[\widetilde w_j]\pmod p.
\]

### Função dessa camada

Ela não substitui a tag da AEAD. Serve para:

- consistência interna;
- detecção de corrupção de estado;
- verificação cruzada de implementações;
- testes de fault injection.

### Risco

Se a síndrome for exposta, pode vazar invariantes lineares. Portanto, ela permanece dentro do payload autenticado.

---

## 15. Modelo de ameaças

### 15.1 Capacidades de rede

O adversário pode:

- observar;
- bloquear;
- modificar;
- inserir;
- duplicar;
- reordenar;
- atrasar mensagens;
- iniciar sessões concorrentes.

### 15.2 Consultas adaptativas

O modelo deve considerar consultas de decifragem segundo a noção adotada, exceto o desafio proibido.

### 15.3 Comprometimento de estado

Definir eventos separados:

- comprometimento de \(sk\), a chave de longo prazo;
- comprometimento de \(R_j,T_j,h_j\);
- comprometimento de uma chave de mensagem;
- comprometimento do armazenamento de janela;
- comprometimento antes ou depois do apagamento.

### 15.4 Fora de escopo na primeira prova

- canais laterais físicos;
- falhas de hardware;
- comprometimento completo do endpoint durante uso do plaintext;
- segurança de metadados de tráfego;
- post-compromise security sem novo segredo.

Esses itens permanecem no plano de validação.

---

## 16. Noções de segurança

### 16.1 Confidencialidade de registros

O adversário escolhe duas sequências de mensagens compatíveis com a política de comprimento. O desafiante cifra uma delas e o adversário tenta identificar o bit.

### 16.2 Integridade de trajetória

Uma falsificação é aceita se produz uma mensagem válida em índice, contexto ou histórico não emitido legitimamente.

### 16.3 Separação de contexto

Ciphertexts ou estados produzidos sob \(\mathsf{ctx}_0\) não devem ser aceitos sob \(\mathsf{ctx}_1\neq\mathsf{ctx}_0\).

### 16.4 Resistência a rollback

Um estado antigo restaurado não deve permitir reutilizar nonces ou chaves sem detecção. Isso requer armazenamento monotônico ou confirmação externa de época. Criptografia sozinha não impede que um adversário com controle total do armazenamento restaure uma imagem inteira coerente.

### 16.5 Forward secrecy

Uma cadeia unilateral

\[
R_{j+1}=H(R_j\|\cdots)
\]

pode proteger chaves passadas contra exposição apenas do estado atual, se estados antigos forem apagados e a função tiver a propriedade adequada. Isso não assegura, por si só, proteção contra exposição posterior da chave secreta estática que decapsula gravações antigas.

### 16.6 Post-compromise security

Recuperação após comprometimento exige nova entropia não conhecida pelo atacante. Uma atualização puramente determinística não cura um estado já conhecido. Uma versão futura precisará inserir novos encapsulamentos, contribuições efêmeras ou outro mecanismo autenticado de renovação.

---

## 17. Esboço de prova por jogos

### Teorema 2, forma condicional

Sob as hipóteses:

1. KEM IND-CCA seguro;
2. KDF adequada ao uso;
3. PRF segura;
4. AEAD segura para o regime de nonce adotado;
5. codificação canônica;
6. política de comprimento controlada;
7. ausência de reutilização de chave e nonce;

existe uma redução da forma

\[
\operatorname{Adv}^{\rm conf}_{\Delta H}(\mathcal A)
\le
\operatorname{Adv}^{\rm ind\text{-}cca}_{\rm KEM}(\mathcal B_1)
+q_{\rm prf}\operatorname{Adv}_{\rm PRF}(\mathcal B_2)
+q_{\rm aead}\operatorname{Adv}_{\rm AEAD}(\mathcal B_3)
+\varepsilon_{\rm len}
+\varepsilon_{\rm parse}
+\varepsilon_{\rm coll}.
\]

Os fatores exatos dependem das interfaces e do número de sessões.

### Jogo G0

Experimento real.

### Jogo G1

Substituir o segredo do KEM na sessão-desafio por um segredo uniforme. A diferença é limitada pela segurança do KEM, após especificar corretamente o simulador e consultas de decapsulamento.

### Jogo G2

Substituir as saídas da PRF de transporte por funções aleatórias consistentes. A diferença é limitada pela segurança da PRF.

### Jogo G3

Substituir chaves derivadas por valores independentes no híbrido apropriado. Essa etapa precisa ser compatível com o modelo da KDF.

### Jogo G4

Substituir os plaintexts protegidos pela AEAD por strings neutras de mesmo comprimento. A diferença é limitada pela segurança da AEAD.

### Jogo final

Restam somente comprimento, formato, colisões e metadados públicos. Se esses elementos forem independentes do bit, a vantagem final é zero; caso contrário, são contabilizados explicitamente.

### Limite da prova

Esse argumento mostra que a camada estrutural pode ser composta sem reduzir a confidencialidade, não que ela acrescente segurança ao KEM.

---

## 18. Teorema de integridade de sequência, forma preliminar

**Proposição 2.** Suponha AEAD com integridade de ciphertext, hash de transcrição resistente a colisões no regime considerado e derivação sem reutilização. Uma alteração em índice, contexto, metadado autenticado, ciphertext anterior ou hash da transcrição faz com que o registro subsequente seja verificado sob AD, nonce ou chave diferentes, exceto com probabilidade limitada pela soma das vantagens contra essas primitivas.

**Justificativa.** O material da etapa \(j\) depende de \((\mathsf{ctx},j,h_{j-1})\). Qualquer alteração nesses valores muda a entrada da derivação ou os dados associados. Aceitar ainda assim exigiria colisão relevante, coincidência de derivação ou falsificação de AEAD. Uma prova completa deve tratar concorrência, reinício, erros e estado persistente.

---

## 19. Problema experimental de decomposição

Defina **HTRP**, Homotopy Transport Recovery Problem.

### Instância

- complexo \(K\);
- geradores \(\mathcal S\);
- objeto inicial \(x\);
- objeto final \(y\);
- comprimento máximo \(d\);
- promessa de que existe palavra \(w\) em \(\mathcal S^{\pm1}\), \(|w|\le d\), com \(y=w\cdot x\).

### Busca

Encontrar alguma palavra \(w'\) tal que

\[
y=w'\cdot x.
\]

### Decisão

Decidir se \(x\) e \(y\) estão na mesma órbita para o limite especificado.

### Distinção

Distinguir \(w\cdot x\) de uma amostra de referência.

### Não utilização em produção

HTRP é objeto de pesquisa, não fundamento assumido para a versão segura inicial.

### Ataques obrigatórios

- busca em largura e profundidade;
- bidirectional search;
- meet-in-the-middle;
- tabelas de baby-step giant-step quando aplicável;
- redução por relações;
- formas normais;
- ataques por comprimento;
- representação matricial;
- invariantes de homologia e abelianização;
- Gröbner ou SAT/SMT para parametrizações pequenas;
- algoritmos quânticos genéricos de busca como referência de custo.

---

## 20. Riscos específicos

### 20.1 Linearização

A ação em homologia é uma representação matricial. Ela pode revelar classes ou reduzir o problema a álgebra linear.

### 20.2 Estabilizadores grandes

Códigos com grandes estabilizadores possuem poucas imagens distintas.

### 20.3 Vazamento de comprimento

A redução de palavras pode produzir comprimentos dependentes da mensagem.

### 20.4 Reutilização de estado

Clonagem ou rollback pode repetir chaves, nonces e transportes.

### 20.5 Erros distinguíveis

Erros diferentes para AEAD, parsing, homotopia e síndrome criam oráculos.

### 20.6 Complexidade excessiva

A camada topológica pode adicionar custo e superfície de ataque sem benefício operacional proporcional.

### 20.7 Reuso do mesmo segredo em ações relacionadas

Resultados recentes sobre ações de isomorfismos de reticulados mostram que propriedades desejáveis podem falhar quando o mesmo segredo aparece em poucas instâncias relacionadas. ΔH-KEM deve usar derivação por sessão e por etapa, além de testar ataques multi-instância.

### 20.8 Canais laterais

Forma normal, redução de palavras, lookup de geradores e parsing podem variar com dados secretos.

---

## 21. Plano experimental reproduzível

### 21.1 Repositório sugerido

```text
delta-h-kem/
  README.md
  LICENSE
  pyproject.toml
  docs/
    specification.md
    threat-model.md
    security-games.md
    bibliography.md
  src/
    complex.py
    chain_maps.py
    transport.py
    encoding_h1.py
    encoding_pi1.py
    transcript.py
    protocol_model.py
  tests/
    test_chain_condition.py
    test_invertibility.py
    test_encoding.py
    test_roundtrip.py
    test_reordering.py
    test_rollback.py
    test_orbits.py
  experiments/
    orbit_profile.py
    stabilizer_search.py
    distinguisher.py
    leakage_estimation.py
    decomposition_attacks.py
  formal/
    symbolic-model.pv
    state-machine.tla
  results/
    manifest.json
```

### 21.2 Primeira milestone

Implementar somente a máquina estrutural com chaves sintéticas, explicitamente marcada como simulação. Não implementar criptografia real nessa etapa.

### 21.3 Segunda milestone

Integrar uma biblioteca de ML-KEM e AEAD auditadas por interfaces, mantendo a lógica experimental separada.

### 21.4 Testes algébricos

Para cada gerador \(S\):

1. verificar dimensões;
2. verificar \(\partial S=S\partial\);
3. verificar inversa;
4. verificar preservação de ciclos;
5. verificar ida e volta;
6. registrar hash canônico dos parâmetros.

### 21.5 Testes de protocolo

- roundtrip de mensagens aleatórias;
- bit flip em cada campo;
- exclusão de registro;
- duplicação;
- troca de ordem;
- mudança de contexto;
- truncamento;
- restauração de estado;
- duas sessões com mesmo conjunto de mensagens;
- falhas concorrentes.

### 21.6 Experimento de órbitas

Para cada \(x\in\mathcal C\), estimar ou calcular:

\[
|\operatorname{Orb}(x)|,
\quad
|\operatorname{Stab}(x)|,
\quad
H(G\cdot x),
\quad
H_\infty(G\cdot x).
\]

Relatar mínimo, mediana, distribuição e outliers, sem converter diretamente em bits de segurança.

### 21.7 Distinguisher

Construir features públicas:

- comprimento;
- peso de Hamming;
- espectro;
- classe homológica;
- frequência de geradores;
- subespaço invariante;
- forma normal.

Treinar classificadores com separação rígida entre treino e teste. Comparar com baseline aleatória. Repetir com seeds registradas.

### 21.8 Estimativa de ΔI

Gerar amostras \((S,V)\). Usar múltiplos estimadores e validar cada um em distribuições sintéticas. Relatar viés observado.

### 21.9 Benchmarks

Medir separadamente:

- encapsulamento;
- decapsulamento;
- derivação;
- ação topológica;
- inversão;
- serialização;
- AEAD;
- memória de estado;
- tamanho do registro.

---

## 22. Critérios de abandono ou revisão

A hipótese topológica deve ser abandonada ou simplificada se ocorrer qualquer um dos seguintes:

1. a ação em homologia permite recuperar a classe com alta precisão;
2. o transporte adiciona custo sem propriedade operacional mensurável;
3. órbitas de mensagens possuem perfis facilmente distinguíveis;
4. a codificação π1 não admite forma canônica prática;
5. mecanismos stateful convencionais oferecem as mesmas propriedades com menor risco;
6. rollback não pode ser controlado no ambiente alvo;
7. a prova exige uma hipótese criptográfica nova sem evidência independente;
8. os erros internos criam oráculos difíceis de eliminar.

Um resultado negativo bem demonstrado continua sendo uma contribuição científica válida.

---

## 23. Comparação conceitual

### Com ML-KEM simples

ΔH-KEM adiciona estado, contexto, trajetória e invariantes. Não reivindica maior segurança contra recuperação do segredo do KEM.

### Com um hash chain simples

A trajetória topológica oferece estrutura semântica e invariantes adicionais, mas precisa demonstrar benefício além de complexidade ornamental.

### Com ratchets

Ratchets atualizam chaves por mensagem e podem fornecer propriedades avançadas em modelos cuidadosamente definidos. ΔH-KEM deve ser comparado a esse baseline, não apresentado como substituto automaticamente superior. Análises formais recentes de protocolos ratcheting mostram que detalhes de entrega fora de ordem e comprometimento podem revelar ataques, reforçando a necessidade de verificação formal.

### Com criptografia de grupos de tranças

ΔH-KEM não usa conjugação ou decomposição em grupos de tranças como base primária. A literatura registra formas normais e ataques que quebram protocolos sem resolver o problema inicialmente anunciado.

### Com ações de isomorfismos de reticulados

A proposta não reutiliza diretamente LIP como hipótese. Resultados sobre falta de pseudorrandomicidade e riscos de reuso são tratados como advertências para qualquer camada de ação de grupo.

---

## 24. Originalidade: formulação prudente

A alegação mais defensável é:

> Propõe-se uma arquitetura experimental que usa transporte homotópico secreto e dependente da transcrição como semântica de estado sobre uma sessão estabelecida por Module-LWE, acompanhada por um orçamento explícito de vazamento estrutural definido por informação mútua condicional.

Não se deve escrever “primeiro sistema do mundo” ou “inédito” antes de:

- revisão sistemática em IACR ePrint, CRYPTO, EUROCRYPT, ASIACRYPT, PQCrypto, TCC e bases matemáticas;
- busca por patentes;
- comparação com authenticated data structures, stateful AEAD, ratchets, group actions e topological cryptography;
- revisão por especialistas independentes.

---

## 25. Programa de provas pendentes

### P1. Formalizar sintaxe completa

Definir espaços de chaves, mensagens, estados, erros e transcrições.

### P2. Correção com entrega fora de ordem

Provar correção ou restringir explicitamente ao perfil estrito.

### P3. Segurança multi-sessão

Formalizar concorrência e compartilhamento da chave pública de longo prazo.

### P4. Integridade de trajetória

Produzir redução completa, incluindo colisões de hash e falhas de persistência.

### P5. Limite de vazamento

Relacionar \(\Delta I\) a distribuições concretas do protocolo e metadados.

### P6. Forward secrecy

Definir exatamente qual comprometimento é tolerado e provar apenas essa noção.

### P7. Post-compromise security

Adicionar mecanismo de reintrodução de entropia e modelo formal.

### P8. Segurança da codificação

Provar injetividade e canonicidade no domínio selecionado.

### P9. Ausência de oráculos de erro

Unificar comportamento e medir timing.

### P10. Refinamento de segurança

Converter o esboço por jogos em teorema com reduções, limites e contagem de consultas.

---

## 26. Hipóteses novas para investigação

### Hipótese A: trajetória como compromisso semântico

Uma transcrição autenticada que inclui o transporte acumulado pode funcionar como compromisso com a sequência de estados sem expor os estados.

### Hipótese B: diversidade de órbita e robustez de implementação

Mesmo sem aumentar confidencialidade, uma órbita bem distribuída pode reduzir repetição de representações internas e ajudar em testes de corrupção. Essa hipótese deve ser medida, não presumida.

### Hipótese C: invariantes cruzados contra fault injection

Verificações simultâneas de AEAD, cadeia e homologia podem detectar classes distintas de falha. Deve-se avaliar se acrescentam cobertura real ou apenas redundância derivável.

### Hipótese D: ΔI como critério de desenho

Entre duas variantes funcionalmente equivalentes, preferir aquela com menor estimativa conservadora de

\[
I(S_j;C_j\mid V_{j-1}).
\]

Isso transforma ΔI em um princípio de engenharia, não em uma promessa vaga de segurança.

### Hipótese E: variedade de contexto

Diferentes aplicações podem ser modeladas como subcomplexos ou tipos de caminhos distintos. O contexto autenticado seleciona o domínio admissível, impedindo que uma mensagem válida em um fluxo seja interpretada em outro.

---

## 27. Possível extensão: renovação pós-comprometimento

Em épocas \(e\), as partes executam novo encapsulamento autenticado:

\[
(c_e,ss_e)\leftarrow\mathsf{KEM.Encaps}(pk_e).
\]

A nova raiz é

\[
R'_e=\mathsf{KDF}(R_e\|ss_e\|h_e\|\mathsf{ctx}).
\]

Se \(ss_e\) permanecer desconhecido do atacante e o encapsulamento estiver autenticado contra substituição, pode haver recuperação futura. Uma prova deve modelar comprometimento ativo e autenticação das chaves públicas. Essa extensão não está incluída no teorema atual.

---

## 28. Especificação de parâmetros, versão de laboratório

Os parâmetros abaixo são pontos de partida experimentais, não recomendações de segurança:

- campo homológico: \(\mathbb Z_p\), com primo pequeno para testes e primo maior para profiling;
- dimensão de \(H_1\): 16, 32 e 64 em experimentos comparativos;
- conjunto de geradores: 8, 16 e 32 automorfismos;
- profundidade de transporte por registro: 2, 4 e 8;
- número de registros por sessão: potências de dois até o limite de memória;
- perfil de entrega inicial: estrito;
- payloads: comprimento fixo por experimento;
- seeds: publicadas no manifesto de resultados.

Nenhum desses números representa força criptográfica.

---

## 29. Manifesto de reprodutibilidade

Cada execução deve registrar:

```json
{
  "spec_version": "0.2",
  "code_commit": "...",
  "params_hash": "...",
  "random_seed": "...",
  "platform": "...",
  "compiler_or_runtime": "...",
  "experiment": "...",
  "sample_count": 0,
  "started_at_utc": "...",
  "result_hash": "..."
}
```

Resultados sem manifesto não devem ser usados para afirmações quantitativas.

---

## 30. Checklist de revisão criptográfica

- [ ] A segurança depende apenas de hipóteses declaradas?
- [ ] Toda transformação secreta é derivada com separação de domínio?
- [ ] Nonces nunca se repetem sob a mesma chave?
- [ ] O estado é atualizado atomicamente?
- [ ] Há defesa contra rollback no ambiente?
- [ ] Todos os erros externos são uniformes?
- [ ] Comprimentos são controlados?
- [ ] A codificação é canônica?
- [ ] As ações satisfazem a condição de cadeia?
- [ ] Toda ação tem inversa verificada?
- [ ] Há testes multi-sessão?
- [ ] Há ataques por linearização?
- [ ] Há análise de estabilizadores?
- [ ] O uso de ML-KEM segue o padrão e suas erratas?
- [ ] Bibliotecas criptográficas são auditadas?
- [ ] Nenhuma métrica de órbita é chamada de bits de segurança?

---

## 31. Conclusões provadas, condicionais e abertas

### Provado neste desenvolvimento

1. deformações públicas reversíveis não aumentam segurança por si mesmas;
2. o toro lineariza as classes de homotopia em \(\mathbb Z^n\);
3. a correção de ida e volta segue da invertibilidade da ação e da codificação;
4. o vazamento incremental satisfaz

\[
\Delta I_j=I(S_j;C_j\mid V_{j-1});
\]

5. o tamanho da órbita satisfaz a relação órbita-estabilizador para grupos finitos.

### Condicional

1. confidencialidade composta, sob segurança do KEM, KDF, PRF e AEAD;
2. integridade de trajetória, sob AEAD, hash, derivação e persistência corretas;
3. proteção de estados passados, sob apagamento e modelo específico de comprometimento.

### Em aberto

1. benefício operacional líquido da topologia;
2. existência de uma família de ações com boa eficiência e sem invariantes vazantes;
3. segurança independente de HTRP;
4. esquema π1 com codificação canônica prática;
5. post-compromise security;
6. novidade bibliográfica plena.

---

## 32. Próximos passos em ordem obrigatória

1. Fixar a versão H1 e o perfil estrito.
2. Especificar formatos binários canônicos.
3. Implementar matrizes de bordo e mapas de cadeia.
4. Criar geradores invertíveis e validá-los.
5. Implementar Code, Decode, Action e InverseAction.
6. Executar testes de correção e mutação.
7. Medir órbitas, estabilizadores e distinguishers.
8. Formalizar a máquina de estados.
9. Escrever o jogo de confidencialidade multi-sessão.
10. Integrar bibliotecas criptográficas apenas depois da lógica estrutural estar testada.
11. Auditar nonce, erros e persistência.
12. Comparar contra baseline KEM + AEAD + hash chain.
13. Só manter a camada topológica se houver vantagem mensurável.
14. Submeter a especialistas externos antes de qualquer uso real.

---

## 33. Referências essenciais

1. National Institute of Standards and Technology. **FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard**. Publicado em 13 de agosto de 2024. Página oficial e erratas: https://csrc.nist.gov/pubs/fips/203/final

2. Benčina, B.; Budroni, A.; Chi-Domínguez, J.-J.; Kulkarni, M. **Properties of Lattice Isomorphism as a Cryptographic Group Action**. IACR ePrint 2023/1093; versão em PQCrypto 2024. https://eprint.iacr.org/2023/1093

3. Budroni, A.; Chi-Domínguez, J.-J.; Franch, E. **Don't Use It Twice: Reloaded! On the Lattice Isomorphism Group Action**. IACR Communications in Cryptology. https://cic.iacr.org/p/2/2/9

4. Garber, D. **Braid Group Cryptography**. arXiv:0711.3941. https://arxiv.org/abs/0711.3941

5. Myasnikov, A.; Shpilrain, V.; Ushakov, A. **A Practical Attack on a Braid Group Based Cryptographic Protocol**. https://shpilrain.ccny.cuny.edu/kl_attack.pdf

6. Leporati, A.; Rovida, L.; van Woerden, W. **Beyond LWE: a Lattice Framework for Homomorphic Encryption**. IACR ePrint 2025/1171. https://eprint.iacr.org/2025/1171

7. Cheval, V.; Jacomme, C.; Richards, J. **Automated Formal Analysis of Signal's Double Ratchet: Attacks, Fixes and Security Proofs**. IACR ePrint 2026/727. https://eprint.iacr.org/2026/727

8. Cohn-Gordon, K.; Cremers, C.; Dowling, B.; Garratt, L.; Stebila, D. **A Formal Security Analysis of the Signal Messaging Protocol**. https://css.csail.mit.edu/6.566/2026/readings/signal-formal.pdf

9. McCleary, J. **Homotopy and the Fundamental Group**, material da American Mathematical Society. https://www.ams.org/bookstore/pspdf/stml-31-prev.pdf

10. Plaut, C.; Wilkins, J. **Discrete Homotopies and the Fundamental Group**. arXiv:1205.1137. https://arxiv.org/pdf/1205.1137

11. Material introdutório de homologia celular, Radboud University. **Lecture 11: Cellular Homology**. https://www.math.ru.nl/~gutierrez/files/homology/Lecture11.pdf

---

## 34. Nota final de continuidade

Este documento deve ser tratado como a linha de base da versão 0.2. Mudanças futuras devem preservar um registro explícito de:

- definições alteradas;
- teoremas reforçados ou retirados;
- hipóteses adicionadas;
- ataques descobertos;
- resultados reproduzíveis;
- distinção entre prova, evidência experimental e conjectura.

A direção mais promissora não é afirmar que “a topologia derrota computadores quânticos”. É usar topologia discreta como uma linguagem verificável para a trajetória de estado, enquanto a segurança criptográfica permanece ligada a primitivas estudadas. O valor científico da proposta dependerá de demonstrar que essa trajetória oferece uma propriedade mensurável que não seja obtida, com igual simplicidade, por uma construção convencional.
