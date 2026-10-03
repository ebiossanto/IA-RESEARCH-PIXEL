# Síntese rigorosa, provas e errata

**Escopo:** consolidação crítica dos documentos da pasta `Cifra`, separando (i) o que está demonstrado, (ii) o que é condicional, (iii) o que é conjectura e (iv) o que é engenharia.
**Método:** cada afirmação recebe um rótulo. Nada é apresentado como seguro sem hipótese explícita.
**Regra de leitura:** este documento **não** afirma que a topologia fornece confidencialidade. Ele prova o que é provável e aponta onde o material original exagera.

Sistema de rótulos usado de agora em diante:

- **[DEF]** definição;
- **[PROP]** proposição demonstrada aqui;
- **[COND]** resultado condicional a hipóteses criptográficas;
- **[HIP]** hipótese não demonstrada;
- **[ENG]** decisão de engenharia;
- **[ERRATA]** correção de erro ou incoerência do material original.

---

## 0. Observação preliminar decisiva: existem **três** construções distintas no material

A pasta mistura três objetos que compartilham a letra \(H_1\), mas são de naturezas diferentes. Confundi-los é a maior fonte de incoerência do conjunto.

1. **Construção A — transporte em um complexo celular (ΔH-KEM).**
   A mensagem vira uma classe \(w_j\in H_1(K;\mathbb Z_p)\) de um complexo \(K\) e é transportada por \((\Phi_j)_*\), onde \(\Phi_j\) é um automorfismo de complexo derivado de chave.
   Função declarada: vincular a mensagem ao estado/histórico. Confidencialidade declarada: vem do KEM + AEAD.

2. **Construção B — cifra esteganográfica de glifos.**
   A mensagem (previamente cifrada) vira bits que são realizados como **intervalos de persistência \(H_1\) locais** de janelas \(3\times3\) dentro de glifos de um texto portador. Aqui não há "transporte topológico" de uma classe: há **codificação de bits por eventos de persistência**.
   Função declarada: ocultação e robustez. Confidencialidade declarada: vem do AEAD.

3. **Construção C — alçapão de suporte / síndrome persistente.**
   Os bits não ficam em regiões isoladas, mas na síndrome \(b=Hu\) de uma matriz secreta \(H\) sobre \(\mathbb F_2\), com \(u\) realizado por eventos persistentes locais.
   Função declarada: esconder o suporte e diversificar representações. Confidencialidade declarada: vem do AEAD.

**Consequência de coerência:** os resultados "topológicos" provados para B **não** se transferem automaticamente para A, e vice-versa. Os dois usam homologia de dimensão 1, mas B usa homologia persistente de subníveis de um glifo, enquanto A usa homologia ordinária de um complexo abstrato com ação de automorfismos.

---

## 1. Explicação conceitual das pipelines

### 1.1 Pipeline A — protocolo de sessão ΔH-KEM

```
            (uma vez por sessão)
  KEM.Encaps(pk) --> (c_kem, ss)
  (R_0,T_0,P_0,h_0) <- KDF(ss, c_kem, ctx)
            estado st_{j-1} = (R_{j-1},T_{j-1},P_{j-1},h_{j-1}, j-1, Phi_{j-1})

  para cada mensagem m_j:
      j <- j+1
      z_j  <- PRF_{T_{j-1}}("transport" || ctx || j || h_{j-1})
      phi_j<- Select(z_j)                      # gerador de automorfismo
      Phi_j<- phi_j o Phi_{j-1}                # transporte acumulado
      w_j  <- Code(m_j)                        # m_j -> classe em H_1(K;Z_p)
      w~_j <- (Phi_j)_*(w_j)                   # classe transportada
      x_j  <- CanonicalSerialize(w~_j)
      pad  <- PadPolicy(P_{j-1}, |x_j|, meta_j)
      payload <- EncodeLength(|x_j|) || x_j || pad
      M_j  <- KDF(R_{j-1}, "message" || ctx || j || h_{j-1})
      N_j  <- NonceDerive(M_j, ctx, j, h_{j-1})
      AD_j <- EncodeCanonical(params_id, H(c_kem), ctx, j, h_{j-1}, Hash(meta_j))
      c_j  <- AEAD.Enc(M_j, N_j, payload, AD_j)
      h_j  <- H("transcript" || h_{j-1} || j || H(c_j) || H(meta_j))
      (R_j,T_j,P_j) <- (KDF(R_{j-1},"step"||h_j||j),
                        KDF(T_{j-1},"transport-step"||h_j||j),
                        KDF(P_{j-1},"pad-step"||h_j||j))
      apagar R_{j-1},T_{j-1},P_{j-1},M_j,z_j
```

**Leitura correta das camadas:**

| Camada | Papel real | Fonte da garantia |
|---|---|---|
| ML-KEM | estabelecer `ss` | Module-LWE (FIPS 203) |
| KDF/PRF + rótulos | separar domínios e derivar material por registro | hipótese de PRF/KDF |
| transporte \( (\Phi_j)_* \) | **re-codificação determinística e secreta** do claro | **não fornece sigilo próprio** (Prop. 3.2) |
| padding | reduzir vazamento de comprimento | \(I(M;L)\) |
| AEAD | confidencialidade e integridade efetivas | hipótese de AEAD |
| hash de transcrição | encadear registros (ordem, exclusão, duplicação) | resistência a colisões |
| evolução de chaves | limitar uso do material; apagar passado | KDF unilateral |
| reserva transacional + outbox | unicidade de índice e retransmissão estável | engenharia de estado |

O ponto central: **o transporte topológico é aplicado *antes* da AEAD, dentro do texto claro.** Ele é, portanto, uma função determinística do estado secreto aplicada ao claro. Isso é decisivo para a avaliação (ver §3.2).

### 1.2 Pipeline B — cifra esteganográfica de glifos

```
  mensagem
     |
     v
  C = AEAD.Enc(K_E, N, M, A)          # proteção criptográfica
     |
     v
  X = frame(N,C,tag,meta);  Y = ECC.Enc(X)
     |
     v
  seleção/permutação secreta de glifos portadores   (KDF separada)
     |
     v
  para cada bloco z em F_2^r:
      realizar z_i como intervalo de persistência local  [a_i, d_{i,z_i})
      no pixel central da janela 3x3 W_i do glifo
     |
     v
  documento visualmente comum
```

```
  (recepção)
  documento  -> alinhar glifos -> classificar morte d~_i -> z~_i
             -> remontar Y -> ECC.Dec -> AEAD.Dec -> M (ou falha uniforme)
```

A topologia aqui **não cifra**. Ela define um alfabeto de codificação: o bit é a duração de uma classe \(H_1\) local que nasce com o anel e morre quando o centro entra na filtração.

### 1.3 Pipeline C — síndrome persistente

```
  b in F_2^q  (carga protegida, já com ECC)
     |
     v
  escolher u in F_2^m com H u = b        (H secreta, rank q)
     |
     v
  randomizar: u <- u_0 + v,  v in ker H
     |
     v
  cada coordenada u_i vira um evento persistente local
     |
     v
  regiões fora do suporte recebem "iscas" com a mesma marginal
```

### 1.4 Onde cada garantia realmente nasce

- **Confidencialidade (A e B e C):** AEAD + segredo da chave. A topologia não entra.
- **Integridade/autenticação (A):** tag AEAD + AD + cadeia de transcrição. A topologia não entra.
- **Correção de ida e volta (A):** invertibilidade de \(\Phi_j\) e de `Code`.
- **Codificação robusta de bits (B):** ação livre de \(\mathbb F_2^r\) + preservação da homologia global + separação em distância bottleneck.
- **Ocultação (B e C):** seleção secreta de suporte/iscas. **Não demonstrada** contra esteganálise.

---

## 2. Preliminares formais

### 2.1 Primitivas criptográficas

**[DEF]** Fixamos primitivas \(\mathrm{KEM}\), \(\mathrm{KDF}\), \(\mathrm{PRF}\), \(H\) (hash) e \(\mathrm{AEAD}\). Assumimos:

- `KEM` com correção e segurança IND-CCA;
- `KDF`/`PRF` indistinguíveis de funções aleatórias no modelo padrão (aqui tratadas como *oráculos aleatórios* apenas para contagem de colisão);
- `AEAD` com confidencialidade (IND-CPA/real-ou-aleatória) e integridade (INT-CTXT) sob unicidade de par (chave, nonce);
- `H` resistente a colisões.

Essas são **[HIP]** nas provas seguintes, isto é, qualquer teorema abaixo é **[COND]**.

### 2.2 Complexos cubicais e homologia

**[DEF]** Grade finita \(\Omega=\{1,\dots,m\}\times\{1,\dots,n\}\). Glifo \(g:\Omega\to[0,1]\). Limiar \(\theta\in(0,1)\). Suporte \(S_\theta(g)=\{p:g(p)\le\theta\}\). Para \(T\subseteq\Omega\),
\[
K(T)=\bigcup_{p\in T} Q_p,
\]
onde \(Q_p\) é o quadrado unitário fechado associado a \(p\), com faces e vértices. A homologia é \(H_k(K(T);\mathbb F_2)=\ker\partial_k/\operatorname{im}\partial_{k+1}\), com números de Betti \(\beta_k=\dim_{\mathbb F_2}H_k\). Aqui **valores menores de \(g\) são tinta** (subnível), o que é coerente com a convenção de filtração usada no material.

### 2.3 Persistência e estabilidade

**[DEF]** Filtração por subnível \(K^t(g)=K(\{p:g(p)\le t\})\), com \(s\le t\Rightarrow K^s\subseteq K^t\). Diagrama de persistência \(D_k(g)=\{(b_r,d_r)\}_r\). Distância bottleneck \(d_B\).

**[HIP — teorema clássico, usado como fato]** (Estabilidade de diagramas de persistência: Cohen-Steiner, Edelsbrunner, Harer.) Para funções tame no mesmo complexo,
\[
d_B\bigl(D_k(f),D_k(g)\bigr)\le \|f-g\|_\infty .
\]
Não é contribuição deste projeto; é resultado externo.

### 2.4 Informação

**[DEF]** Entropia de Shannon \(H(\cdot)\), informação mútua \(I(X;Y)=H(X)-H(X\mid Y)\), informação mútua condicional \(I(X;Y\mid Z)=H(X\mid Z)-H(X\mid Y,Z)\). Como condicionar em média não aumenta entropia condicional, \(I\ge0\).

---

## 3. Núcleo demonstrado — lado A (transporte / protocolo)

### 3.1 Correção de ida e volta

**[COND — Teorema A]** Suponha:
1. o KEM é correto em decapsulamento;
2. a AEAD é correta;
3. cada \(\phi_j\) induz automorfismo invertível e o automorfismo acumulado \(\Phi_j=\phi_j\circ\Phi_{j-1}\) é invertível;
4. `Deserialize(Serialize(w)) = w` no domínio de códigos usados;
5. `Decode(Code(m)) = m`.

Então `DecryptRecord(EncryptRecord(m)) = m`.

**Prova.** A correção da AEAD devolve exatamente o `payload` produzido, logo devolve \(x_j\) e portanto \(w\!\sim_j\). Como \(w\!\sim_j=(\Phi_j)_*(w_j)\) e \(\Phi_j\) é invertível,
\[
(\Phi_j^{-1})_*(w\!\sim_j)=(\Phi_j^{-1})_*(\Phi_j)_*(w_j)=(\mathrm{id})_*(w_j)=w_j.
\]
Por fim `Decode(w_j)=Decode(Code(m_j))=m_j`. \(\square\)

**Observação [ERRATA/limite].** A prova pressupõe remetente e receptor **sincronizados**. Perda, duplicação, reinserção ou entrega fora de ordem exigem mecanismo adicional. Logo a correção é correta apenas para o **perfil estrito** (sem lacunas, em ordem), que é a hipótese declarada do protótipo.

### 3.2 Deformação pública reversível não acrescenta segurança

**[PROP 1]** Seja \(F:X\to X\) bijeção pública, eficiente, com inversa eficiente. Se
\[
\mathrm{Enc}^F_{pk}(m;r)=F(\mathrm{Enc}_{pk}(m;r)),
\]
então qualquer adversário contra o esquema deformado induz adversário de **igual vantagem** contra o esquema original, a menos do custo de avaliar \(F\).

**Prova.** Dado desafio \(c^\star\) do esquema original, a redução calcula \(F(c^\star)\) e entrega ao adversário do esquema deformado. A distribuição é idêntica à do desafio deformado. Reutiliza-se a resposta. Logo as vantagens coincidem. \(\square\)

**Corolário [PROP 1'] (versão para o transporte de A).** O mapa
\[
g_j=\mathrm{Serialize}\circ(\Phi_j)_*\circ\mathrm{Code}
\]
é, em cada etapa, uma **bijeção determinística do espaço de mensagens** determinada pelo estado secreto. Substituir o claro \(m_j\) por \(g_j(m_j)\) antes de `AEAD.Enc` não altera a segurança de confidencialidade: se `AEAD` é indistinguível de cifrar strings aleatórias de mesmo comprimento, então a camada topológica não fornece vantagem adicional ao adversário além do que a própria AEAD fornece.

**Prova (esboço por jogo).** Jogo real: \(c_j=\mathrm{AEAD.Enc}_{M_j}(g_j(m_j),AD_j)\). Jogo A: substitui \(g_j(m_j)\) por um valor uniforme do mesmo domínio; indistinguível pela segurança da AEAD (real-ou-aleatória). No jogo A a distribuição de \(c_j\) independe de \(m_j\). Logo a vantagem do adversário é limitada pela vantagem contra a AEAD. A presença de \(g_j\), sendo bijeção, não introduz dependência explorável. \(\square\)

**Consequência honesta.** A camada topológica **não é** fonte de confidencialidade. Para permanecer, ela precisa justificar valor por outra propriedade (detecção de falha, invariante estrutural, integridade de trajetória) **medida experimentalmente** — e não por "dificuldade de decompor".

### 3.3 O toro lineariza

**[PROP 2]** Para \(\mathbb T^n=\mathbb R^n/\mathbb Z^n\), \(\pi_1(\mathbb T^n)\cong\mathbb Z^n\). Automorfismos induzidos agem por matrizes em \(GL(n,\mathbb Z)\). Assim, "mensagem = classe de homotopia no toro" reduz-se a vetor inteiro sob ação linear.

**Prova.** Propriedade padrão; o isomorfismo é dado por \((w_1,\dots,w_n)\) (números de enrolamento), e um difeomorfismo induz matriz inteira invertível. \(\square\)

**Consequência.** O toro não fornece não-linearidade; usar homologia \(H_1\) é uma escolha computacional, não uma fonte de dificuldade criptográfica.

### 3.4 Orçamento de informação estrutural \(\Delta I\)

**[PROP 3]** Sejam \(S_j\) o estado estrutural secreto, \(V_{j-1}\) a visão adversarial anterior, \(C_j\) a nova observação, \(V_j=(V_{j-1},C_j)\). Defina
\[
\Delta I_j=H(S_j\mid V_{j-1})-H(S_j\mid V_j).
\]
Então
\[
\Delta I_j=I(S_j;C_j\mid V_{j-1})\ \ge 0 .
\]
Se \(S\) é fixo e a transcrição é \(C_{1:t}\), então
\[
I(S;C_{1:t})=\sum_{j=1}^t I(S;C_j\mid C_{1:j-1}).
\]

**Prova.** Por definição, \(I(X;Y\mid Z)=H(X\mid Z)-H(X\mid Y,Z)\). Com \(X=S_j\), \(Y=C_j\), \(Z=V_{j-1}\) e \((C_j,V_{j-1})=V_j\), obtém-se a igualdade. A não-negatividade segue de \(I\ge0\). A aditividade é a regra da cadeia da informação mútua. \(\square\)

**[DEF]** Vulnerabilidade de adivinhação média e min-entropia condicional média:
\[
P_{\mathrm{guess}}(S\mid V)=\mathbb E_v\max_s\Pr[S=s\mid V=v],\qquad
H_\infty(S\mid V)=-\log_2 P_{\mathrm{guess}}(S\mid V).
\]
\[
\Delta I_j^{(\infty)}=H_\infty(S_j\mid V_{j-1})-H_\infty(S_j\mid V_j).
\]

**Nota [ERRATA de coerência].** O símbolo \(\Delta I\) é usado em **dois sentidos diferentes** no material:
- aqui, \(\Delta I\) é grandeza **informacional** (informação mútua condicional);
- na cifra de glifos, \(\Delta I_i=\lambda_i z_i\) é um **funcional determinístico** de comprimentos de intervalo.

São objetos distintos. Recomenda-se renomear o segundo para \(\Delta I_{\mathrm{str}}\) ou \(I_{\mathrm{str}}\) para evitar confusão.

### 3.5 Órbita, estabilizador e o que **não** medem

**[PROP 4]** Para ação de grupo finito \(G\curvearrowright X\):
\[
|\operatorname{Orb}(x)|=\frac{|G|}{|\operatorname{Stab}(x)|}.
\]
**Prova.** \(G\to\operatorname{Orb}(x)\), \(g\mapsto g\cdot x\), tem fibras exatamente as classes laterais de \(\operatorname{Stab}(x)\); teorema de Lagrange. \(\square\)

**[PROP 4']** Se a ação é **livre** (estabilizador trivial), toda órbita tem \(|G|\) elementos. Em particular, para a Construção B, \(|G|=2^r\) e cada órbita tem exatamente \(2^r\) elementos.

**Advertência obrigatória.** \(\log_2|\operatorname{Orb}(x)|\) mede **diversidade combinatória**, não indistinguibilidade computacional nem bits de segurança. Não chamar essa quantidade de "bits de segurança". A própria documentação v0.2 já registra isso corretamente; manter.

### 3.6 Unicidade de derivação de chave e nonce

**[DEF]** Para cada operação de cifragem distinta, defina a **entrada canônica de derivação**
\[
\mathsf{info}_j=\mathsf{EncodeCanonical}(\texttt{"DeltaH/message/v1"},sessionID,direction,epoch,j,h_{j-1}).
\]
E a chave/nonce por `KDF`/`Expand` sobre `info_j`.

**[COND — Lema de unicidade]** Suponha:
1. `EncodeCanonical` é injetiva (prefixo de comprimento por campo);
2. `sessionID`, `direction`, `epoch`, `j` e `h_{j-1}` identificam unicamente a operação;
3. não há rollback não detectado;
4. `KDF`/`PRF` se comportam como oráculos aleatórios.

Então duas operações distintas têm entradas canônicas distintas; consequentemente, salvo colisão de probabilidade desprezível,
\[
(K_i,N_i)\ne(K_j,N_j).
\]

**Prova.** Por (2), ao menos um campo difere; por (1), as codificações diferem. No modelo de oráculo aleatório, entradas distintas produzem saídas independentes e uniformes; a probabilidade de colisão é limitada por \(q^2/2^{L}\) para \(q\) consultas e comprimento \(L\). \(\square\)

**Limite (item 3).** Unicidade **não** é garantida pela matemática: se o dispositivo pode restaurar um estado antigo coerente (rollback completo, inclusive contador e log), então a mesma entrada reaparece e \((K,N)\) se repete. Isso é **[HIP]** sistêmica, não criptográfica, e exige contador monotônico externo, log remoto, ou renovação de época após reinicialização não confiável. O material original já diz corretamente: *a segurança do nonce é parcialmente uma propriedade do sistema*.

**Errata menor:** usar `Expand(M_j, info^N_j, L_N)` produzindo exatamente \(L_N\) bytes; **não** usar `Trunc_n(KDF(...))` informal. Já apontado no adendo v0.3; consolidar.

### 3.7 Retransmissão idempotente e deduplicação

**[PROP 5]** Defina o processador do receptor como uma função parcial \(\delta\) que, para um frame \(F_j\) com identidade \(\mathsf{RecordID}_j=(sessionID,direction,epoch,j)\):
- se desconhecido e válido: decifra, atualiza estado, registra \(H(F_j)\), entrega uma vez;
- se conhecido com mesmo \(H(F_j)\): não decifra, não atualiza, não entrega; devolve o mesmo resultado lógico;
- se conhecido com hash diferente: rejeita e não altera estado.

Então \(\delta(\delta(S,F_j),F_j)=\delta(S,F_j)\). Ou seja, retransmitir os mesmos bytes é idempotente.

**Prova.** No segundo processamento, `RecordID_j` já está registrado. Se o hash coincide, cai no segundo ramo, que é a identidade sobre o resultado lógico e não altera \(S\). Se difere, rejeita sem alterar \(S\). Em ambos os casos \(\delta(\delta(S,F_j),F_j)=\delta(S,F_j)\). \(\square\)

**Nota [ENG] correta do material:** "retransmitir os mesmos bytes, nunca recifrar" e "RESERVADO nunca volta a DISPONÍVEL". Estão bem formulados.

---

## 4. Núcleo demonstrado — lado B (cifra de glifos)

Esta é a parte matematicamente mais sólida do conjunto. Reproduzo as provas com precisão e as hipóteses.

### 4.1 Modelo

**[DEF]** Fixe glifo-base \(g_{\mathbf 0}\) e \(r\) janelas \(3\times3\) **disjuntas** \(W_1,\dots,W_r\subseteq S_\theta(g_{\mathbf 0})\). Para cada \(i\), o centro é \(c_i\) e o anel é \(A_i=W_i\setminus\{c_i\}\). Escolha
\[
0\le a_i<d_{i,0}<d_{i,1}<\theta.
\]
Para \(z=(z_1,\dots,z_r)\in\mathbb F_2^r\), defina
\[
g_z(p)=
\begin{cases}
a_i, & p\in A_i,\\
d_{i,z_i}, & p=c_i,\\
g_{\mathbf 0}(p), & p\notin\textstyle\bigcup_i W_i.
\end{cases}
\]
Seja \(\mathcal C=\{g_z:z\in\mathbb F_2^r\}\).

**[Fato topológico local]**
\[
K(A_i)\simeq S^1 \quad\Longrightarrow\quad H_1(K(A_i);\mathbb F_2)\cong\mathbb F_2,
\qquad
K(W_i)\simeq\{\text{ponto}\} \quad\Longrightarrow\quad H_1(K(W_i);\mathbb F_2)=0 .
\]
O anel de oito quadrados é uma coroa (anulus) e o bloco cheio \(3\times3\) é contrátil. \(\square\)

### 4.2 Operadores e ação

**[DEF]** \(e_1,\dots,e_r\) base canônica de \(\mathbb F_2^r\). \(P_i(g_z)=g_{z+e_i}\).

**[PROP 6 — involução]** \(P_i^2=\mathrm{id}_{\mathcal C}\).

**Prova.** \(P_i^2(g_z)=g_{z+e_i+e_i}=g_z\), pois \(e_i+e_i=0\) em \(\mathbb F_2^r\). \(\square\)

**[PROP 7 — comutatividade]** \(P_iP_j=P_jP_i\).

**Prova.** \(P_iP_j(g_z)=g_{z+e_j+e_i}=g_{z+e_i+e_j}=P_jP_i(g_z)\), pela comutatividade da soma. \(\square\)

**[TEOREMA 8 — ação]** \(\alpha:\mathbb F_2^r\times\mathcal C\to\mathcal C\), \(\alpha(x,g_z)=g_{x+z}\), é uma ação à esquerda.

**Prova.** Identidade: \(\mathbf 0\cdot g_z=g_{\mathbf 0+z}=g_z\). Compatibilidade:
\[
x\cdot(y\cdot g_z)=x\cdot g_{y+z}=g_{x+y+z}=(x+y)\cdot g_z.
\]
\(\square\)

**[TEOREMA 9 — liberdade]** A ação é livre: \(\operatorname{Stab}(g_z)=\{0\}\).

**Prova.** Se \(x\cdot g_z=g_z\), então \(g_{x+z}=g_z\). Se \(x\ne0\), existe \(i\) com \(x_i=1\), logo \((x+z)_i\ne z_i\). No pixel central \(c_i\),
\[
g_{x+z}(c_i)=d_{i,(x+z)_i}\ne d_{i,z_i}=g_z(c_i),
\]
pois \(d_{i,0}\ne d_{i,1}\). Contradição. Logo \(x=0\). \(\square\)

**[COROLÁRIO 10 — torsor]** A ação é livre e transitiva sobre \(\mathcal C\); cada órbita tem \(2^r\) elementos; \(\mathcal C\) é um **torsor** (espaço homogêneo principal) sob \(\mathbb F_2^r\). \(\square\)

### 4.3 Preservação da topologia global

**[TEOREMA 11]** Para todo \(z\), \(S_\theta(g_z)=S_\theta(g_{\mathbf 0})\) e, portanto,
\[
K_\theta(g_z)=K_\theta(g_{\mathbf 0}),\qquad H_k(K_\theta(g_z);\mathbb F_2)=H_k(K_\theta(g_{\mathbf 0});\mathbb F_2)\ \forall k.
\]

**Prova.** Fora das janelas \(g_z=g_{\mathbf 0}\). Dentro das janelas, os únicos valores são \(a_i,d_{i,0},d_{i,1}\), todos \(<\theta\), e \(W_i\subseteq S_\theta(g_{\mathbf 0})\) por admissibilidade. Logo nenhum pixel muda de pertinência a \(S_\theta\), isto é, \(S_\theta(g_z)=S_\theta(g_{\mathbf 0})\). A igualdade dos complexos e das homologias segue. \(\square\)

**Consequência:** \(\beta_k(g_z)=\beta_k(g_{\mathbf 0})\) e \(\chi(g_z)=\chi(g_{\mathbf 0})\). A topologia **global** do glifo não muda; o que muda é a **evolução local** durante a filtração.

### 4.4 O evento persistente local

**[TEOREMA 12]** Restrinja a filtração à janela \(W_i\). Para \(t<a_i\), \(K_i^t=\varnothing\); para \(a_i\le t<d_{i,z_i}\),
\[
K_i^t=K(A_i),\qquad H_1(K_i^t;\mathbb F_2)\cong\mathbb F_2;
\]
para \(t\ge d_{i,z_i}\), \(K_i^t=K(W_i)\) e \(H_1=0\). O código de barras em dimensão 1 contém exatamente
\[
J_i(z_i)=[a_i,d_{i,z_i}).
\]

**Prova.** Os oito pixels do anel têm valor \(a_i\), logo aparecem simultaneamente em \(t=a_i\), formando \(K(A_i)\simeq S^1\). O centro tem valor \(d_{i,z_i}\), logo entra em \(t=d_{i,z_i}\), produzindo \(K(W_i)\simeq\{\text{ponto}\}\) e matando a classe. Não há outra classe \(H_1\). Logo o intervalo é exatamente \([a_i,d_{i,z_i})\). \(\square\)

**[TEOREMA 13 — decodificação]** Defina \(\Phi(g_z)=(d_{1,z_1},\dots,d_{r,z_r})\), equivalentemente \(\Phi(g_z)=(J_1(z_1),\dots,J_r(z_r))\). Então \(\Phi\) é injetiva.

**Prova.** Se \(\Phi(g_z)=\Phi(g_w)\), então \(d_{i,z_i}=d_{i,w_i}\) para todo \(i\). Como \(d_{i,0}\ne d_{i,1}\), segue \(z_i=w_i\) para todo \(i\), logo \(z=w\) e \(g_z=g_w\). \(\square\)

Assim o vetor de intervalos persistentes determina unicamente o bloco.

### 4.5 Distância bottleneck exata entre os dois símbolos

**[PROP 14]** Com diagramas unitários \(D_i^{(0)}=\{(a_i,d_{i,0})\}\) e \(D_i^{(1)}=\{(a_i,d_{i,1})\}\),
\[
\delta_i=d_B\bigl(D_i^{(0)},D_i^{(1)}\bigr)
=\min\left\{d_{i,1}-d_{i,0},\ \tfrac{d_{i,1}-a_i}{2}\right\}.
\]

**Prova.** Com um ponto em cada diagrama, os únicos emparelhamentos admissíveis são: (i) emparelhar os dois pontos, custo \(\max(0,\,d_{i,1}-d_{i,0})=d_{i,1}-d_{i,0}\); (ii) mandar ambos à diagonal, custo \(\max\!\bigl(\tfrac{d_{i,0}-a_i}{2},\tfrac{d_{i,1}-a_i}{2}\bigr)=\tfrac{d_{i,1}-a_i}{2}\). A distância bottleneck é o mínimo dos custos. \(\square\)

**[COROLÁRIO 15]** O emparelhamento direto é ótimo se e somente se
\[
d_{i,1}-d_{i,0}\le\frac{d_{i,1}-a_i}{2}
\iff d_{i,1}+a_i\le 2d_{i,0}.
\]
Sob essa condição \(\delta_i=d_{i,1}-d_{i,0}\). \(\square\)

### 4.6 Robustez certificada sob ruído \(\ell_\infty\)

**[COND — PROP 16]** Seja \(\hat g\) o glifo recebido com \(\|\hat g-g_z\|_\infty\le\varepsilon\) em cada janela. Se
\[
d_{i,0}-a_i>2\varepsilon,\qquad \delta_{\min}:=\min_i\delta_i>2\varepsilon,\qquad d_{i,1}+\varepsilon<\theta,
\]
então a decodificação por morte mais próxima recupera \(z\) exatamente.

**Prova.** A estabilidade dá \(d_B\bigl(D_i(g_z),D_i(\hat g)\bigr)\le\varepsilon\) em cada janela. Seja \(P_z=(a_i,d_{i,z_i})\) e \(P=(b,d)\) o ponto \(H_1\) do diagrama ruidoso. As opções de emparelhamento são: \(P_z\leftrightarrow P\), ou ambos à diagonal. A segunda exigiria
\[
\varepsilon\ge \max\left(\tfrac{d-a}{2},\tfrac{d_{i,z_i}-a_i}{2}\right)\ge \tfrac{d_{i,0}-a_i}{2}>\varepsilon,
\]
contradição. Logo vale o emparelhamento direto e
\[
|d-d_{i,z_i}|\le\varepsilon<\frac{\delta_{\min}}2.
\]
Como a distância entre \(d_{i,0}\) e \(d_{i,1}\) é \(\ge\delta_{\min}\), o valor \(d_{i,z_i}\) é o mais próximo de \(d\), e a regra de vizinhança mais próxima (limiar \(\eta_i=(d_{i,0}+d_{i,1})/2\)) devolve \(z_i\). Repetindo para todas as janelas, devolve \(z\). \(\square\)

**Condições explícitas de admissibilidade:**

\[
d_{i,0}-a_i>2\varepsilon,\qquad \delta_i>2\varepsilon,\qquad d_{i,1}+\varepsilon<\theta .
\]

Isto é o que o material chama, corretamente, de "garantias matemáticas no modelo de ruído limitado em \(\ell_\infty\)".

### 4.7 O que os experimentos de glifos realmente validam

**[PROP 17]** O procedimento
\[
t_{\text{birth}}=\max(\text{anel}),\qquad t_{\text{death}}=\text{centro},
\]
implementado nos scripts, coincide com a persistência \(H_1\) verdadeira da filtração do modelo **desde que** todas as oito arestas do anel tenham o mesmo valor \(a_i\) e o centro tenha um dos dois valores \(d_{i,0},d_{i,1}\), com \(d_{i,0}>a_i\). Nesse caso os Teoremas 12 e 14 se aplicam literalmente, inclusive com ruído, enquanto \(d_{i,0}-a_i>2\varepsilon\).

**Prova.** Segue dos Teoremas 12 e 14 sob as hipóteses de valores constantes no anel. \(\square\)

**Errata.** Fora dessas hipóteses (anel com valores desiguais, janelas sobrepostas, glifo-base arbitrário), a fórmula `max(anel)`/`centro` **não** é, em geral, a persistência cubical exata. O código valida o **modelo** adotado, não uma implementação topológica genérica. Não apresentar como "algoritmo exato de filtração cubical".

---

## 5. Núcleo demonstrado — lado C (síndrome persistente)

### 5.1 Correção do esquema de síndrome

**[COND — TEOREMA 18]** Sejam \(H\in\mathbb F_2^{q\times m}\) com \(\operatorname{rank}(H)=q\), \(b\in\mathbb F_2^q\). Suponha `Read(Write(u_i))=u_i`, `ECC.Dec(ECC.Enc(X))=X` e AEAD correta. Então
\[
\mathrm{Extract}_K\bigl(\mathrm{Embed}_K(D,M,\mathsf{ctx}),\mathsf{ctx}\bigr)=M.
\]

**Prova.** Como \(\operatorname{rank}(H)=q\), a aplicação \(u\mapsto Hu\) é sobrejetiva em \(\mathbb F_2^q\); logo existe \(u_0\) com \(Hu_0=b\). Escolha \(v\in\ker H\) e ponha \(u=u_0+v\). Então
\[
Hu=Hu_0+Hv=b+0=b.
\]
A leitura correta devolve \(\hat u=u\), logo \(\hat b=H\hat u=Hu=b\). O ECC recupera o frame, e a AEAD devolve \(M\). \(\square\)

**Observação [HIP].** Isto é **correção**, não segurança. O "alçapão" de suporte (\(H\) secreta, iscas, ordem secreta) é uma camada de **ocultação**, não uma função alçapão criptográfica. O próprio material admite: *suporte secreto não é, sozinho, função alçapão criptográfica*. Manter essa ressalva.

**Ponto sutil correto no material:** para que as iscas não alterem \(b=Hu\), é necessário que \(\operatorname{supp}(H)\) esteja contido no suporte real (colunas nulas nas iscas) ou que a randomização \(v\) atue apenas nas coordenadas reais. Sem isso a correção quebra. Está registrado; consolidar como requisito.

### 5.2 Diversificação por núcleo

**[PROP 19]** A classe afim \(\mathcal U_b=u_0+\ker H\) tem \(2^{\dim\ker H}\) representações distintas da mesma \(b\). Como \(\dim\ker H=m-q\) (quando \(\operatorname{rank}H=q\)), a mesma carga admite \(2^{m-q}\) realizações distintas.

**Prova.** \(\ker H\) é subespaço vetorial com \(m-q\) dimensões; a fibra de \(b\) é sua translação. \(\square\)

Isso é diversificação de representação; **não** é confidencialidade.

---

## 6. Errata e correções de coerência (revisão linha a linha)

### E1. Chave do seletor: \(T_{j-1}\) e não \(T_j\)
O documento `DeltaH_KEM_continuacao_tecnica_v0.2.md` escreve
\[
\phi_j=\mathsf{Select}\bigl(\mathsf{PRF}_{T_j}(\mathsf{ctx}\|j\|h_{j-1})\bigr),
\]
mas \(T_j\) só é derivado no fim da etapa \(j\). Isso é circular. A forma correta (e já usada em `Cifra.md`) é
\[
\phi_j=\mathsf{Select}\bigl(\mathsf{PRF}_{T_{j-1}}("transport"\|ctx\|j\|h_{j-1})\bigr).
\]
**[ERRATA]** Corrigir para \(T_{j-1}\).

### E2. Estado com ou sem \(A\)
`Cifra.md` usa \(st_j=(R_j,T_j,P_j,h_j,j,\Phi_j)\); a v0.2 usa \((R,T,A,P,h,j,\Phi)\) e deriva \(A\) "auth-step", mas a AEAD não usa \(A\) em nenhum lugar. Ou se usa \(A_j\) explicitamente na autenticação, ou se remove. **[ERRATA]** Recomendação: remover \(A\) para não manter material sem uso, ou especificar seu uso. Manter apenas \(R,T,P,h,j,\Phi\).

### E3. Dois \(\Delta I\) distintos
Ver §3.4. **[ERRATA]** Renomear o funcional de glifos para \(I_{\mathrm{str}}\) / \(\Delta I_{\mathrm{str}}\).

### E4. Condição de mapa de cadeia ausente em `Cifra.md`
`Cifra.md` trata \(\Phi_j\) como matriz invertível arbitrária. Para que \(S_j\) represente um **mapa topológico**, é necessário
\[
\partial_k S_k=S_{k-1}\partial_k,
\]
como registrado corretamente na v0.2. Sem isso, "transporte topológico" é apenas multiplicação linear secreta. **[ERRATA]** Incluir a condição.

### E5. "Filtração cubical exata" no código
Ver §4.7. O código implementa o modelo discreto \(3\times3\); é exato **para esse modelo**, não para persistência cubical genérica. **[ERRATA]** Reescrever o comentário.

### E6. Exemplo matricial mod 2
Verifiquei a inversa: para
\[
S=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix},\quad
S^{-1}=\begin{pmatrix}1&1&1\\0&1&1\\0&0&1\end{pmatrix}\pmod2,
\]
e \(S^{-1}(1,1,1)^T=(1,0,1)^T\). **[OK]** Cálculo correto.

### E7. Overclaims a remover
- "prova matemática de que essa engrenagem funciona perfeitamente" e "torsor algébrico-topológico" como se implicassem segurança: **[ERRATA]** O torsor é correto como estrutura de codificação; não é argumento de segurança.
- "O alçapão de suporte é uma função alçapão": **[ERRATA]** corrigido no próprio material; reforçar.
- Qualquer frase do tipo "a topologia derrota computadores quânticos": **[ERRATA]** eliminar. A base pós-quântica é exclusivamente o KEM.

### E8. Asserção de estabilidade no script
`assert dist_b <= epsilon` é válido no modelo de um ponto quando nascimento e morte são ambos perturbados em \(\le\varepsilon\), pois o emparelhamento direto custa \(\max(|\Delta b|,|\Delta d|)\le\varepsilon\). **[OK]**, com a ressalva E5.

### E9. Pseudocódigo de `Cifra.md` duplicado
O arquivo `Cifra.md` repete integralmente as seções 1–15 duas vezes (linhas ~1–765 e ~310–765). **[ERRATA]** documental: remover a duplicação.

### E10. Terminologia "KEM" para o que é um protocolo
ΔH-KEM não é um KEM (não produz uma chave encapsulada no sentido estrito). É um **protocolo/canal de registros autenticados com estado**, ancorado em um KEM. **[ERRATA]** O nome deve ser entendido como nome de projeto, não como classe de primitiva.

---

## 7. O que **não** está provado (limites honestos)

1. **[HIP]** Indetectabilidade esteganográfica (Construções B e C) contra esteganalista forte.
2. **[HIP]** Robustez de B/C a JPEG, reamostragem, impressão e captura de câmera.
3. **[HIP]** Estabilidade do alinhamento de regiões após transformações do canal.
4. **[HIP]** Existência de \(r\) janelas \(3\times3\) disjuntas em glifos reais.
5. **[HIP]** Vantagem prática dos descritores topológicos sobre baselines simples (intensidade, XOR, perturbação geométrica).
6. **[HIP]** Post-compromise security (exige nova entropia; atualização determinística não cura).
7. **[HIP]** Forward secrecy completa: a cadeia \(R_{j+1}=\mathrm{KDF}(R_j,\dots)\) só protege estados passados sob apagamento efetivo; não protege contra exposição da chave estática de decapsulamento.
8. **[HIP]** Benefício operacional líquido da camada topológica em A. Pelo §3.2, para confidencialidade o benefício é **nulo**; qualquer benefício precisa ser de outra natureza e medido.
9. **[HIP]** Novidade bibliográfica e patenteável. A busca de anterioridade (FontCode etc.) não foi concluída.

**Critérios de falsificação já corretos no material original (manter):** linearização da ação; estabilizadores grandes; vazamento de comprimento; distinguishers aprendidos; erros distinguíveis; custo sem benefício. Se qualquer um se confirmar, a camada topológica deve ser simplificada ou abandonada.

---

## 8. Programa mínimo priorizado

1. **Congelar formatos canônicos** (campos, endianess, prefixos de comprimento) e publicar vetores de teste.
2. **Provar o Lema de unicidade** com contabilidade explícita de consultas, e modelar rollback em TLA+.
3. **Implementar a Construção B** com duas implementações independentes e comparar com baselines \(B_1\) (intensidade), \(B_2\) (XOR) e \(B_3\) (perturbação geométrica), medindo BER, bits/glifo, OCR e \(d_B\).
4. **Provar ou refutar** o benefício da Construção A: rodar o baseline `ML-KEM + KDF + AEAD + hash chain` contra a variante com transporte, medindo apenas propriedades que a topologia poderia acrescentar (detecção de falha, invariantes). Se não houver ganho mensurável, **remover a camada**.
5. **Busca de anterioridade** com matriz F1–F10 para o núcleo de glifos, e decisão entre artigo e patente.
6. **Não usar em produção** antes de auditoria externa.

---

## 9. Opinião sobre o projeto

**O que este projeto fez de mais valioso foi científico, não criptográfico: ele se autocorrigiu.** A hipótese inicial — segurança por deformação caótica/fractal de um espaço — está *demonstradamente errada* (Prop. 1), e o próprio material não só reconhece isso como reorganiza tudo em torno de primitivas estabelecidas. Essa capacidade de matar a própria ideia é rara e é o sinal de um trabalho sério.

**O melhor resultado matemático real** é a Construção B. A ação livre de \(\mathbb F_2^r\) sobre as variantes, o caráter de torsor, a preservação exata da topologia global, a codificação do bit pela duração do intervalo de persistência local, a injetividade da assinatura, a fórmula exata de distância bottleneck e o certificado de robustez \(2\varepsilon<\delta_{\min}\) formam um **pacote correto, coeso e elegante**. Isso é publicável como técnica de codificação/watermark estrutural, desde que os experimentos confirmem o efeito técnico e a busca de anterioridade delimite a novidade. É uma contribuição modesta mas legítima.

**O ponto fraco central é a Construção A.** Como especificada, o transporte topológico é uma bijeção secreta aplicada ao claro antes da AEAD. Pela redução de §3.2, ele **não acrescenta confidencialidade alguma** além do KEM + AEAD + cadeia de hash. A "vinculação ao estado, contexto, posição e histórico" que ele promete já é entregue pela própria AEAD (via AD) e pela cadeia \(h_j\). Sem um experimento que mostre uma propriedade **mensurável** que o hash chain não dê, a camada é custo e superfície de ataque. Minha recomendação é: manter o protocolo como exercício de engenharia stateful (a parte de reserva transacional, outbox, idempotência e deduplicação está bem pensada e é aplicável independentemente), mas **não** defender a camada topológica como segurança enquanto não houver evidência.

**A Construção C** é conceitualmente atraente (a carga nas *relações* entre regiões), mas é a menos madura: a "ocultação do suporte" não tem prova de indistinguibilidade e é vulnerável a comparação de documentos, aprendizado supervisionado e comprometimento de chave. Deve permanecer como conjectura explicitamente marcada.

**Riscos a vigiar:** (i) escalada de complexidade sem ganho medido; (ii) uso de "topologia" como ornamento retórico; (iii) confundir diversidade combinatória de órbita com segurança; (iv) publicar antes de garantí a prioridade se houver intenção de patente.

**Veredito.** Projeto de pesquisa honesto e tecnicamente acima da média na parte de topologia discreta, com um resultado positivo real (codificação por persistência local) e um resultado negativo igualmente valioso (a camada topológica do protocolo é redundante para sigilo). A direção certa não é tornar a proposta mais complexa, mas **demonstrar ou descartar** o benefício da topologia com experimentos e provas. Se o benefício não aparecer, o correto é simplificar — e isso também será uma contribuição.

---

## Apêndice — resumo de rótulos

| Resultado | Rótulo | Depende de |
|---|---|---|
| Deformação pública não agrega segurança | [PROP] | nada |
| Transporte de A não agrega confidencialidade | [PROP] (esboço) | hipótese de AEAD |
| Toro lineariza (\(\pi_1\cong\mathbb Z^n\)) | [PROP] | nada |
| \(\Delta I_j=I(S_j;C_j\mid V_{j-1})\ge0\) | [PROP] | nada |
| Aditividade de \(\Delta I\) | [PROP] | nada |
| Órbita–estabilizador | [PROP] | grupo finito |
| Unicidade de \((K,N)\) | [COND] | oráculo aleatório + ausência de rollback |
| Correção de ida e volta | [COND] | KEM/AEAD/código corretos |
| Idempotência de retransmissão | [PROP] | nada |
| Involução/comutatividade/ação/torsor (glifos) | [PROP] | nada |
| Preservação da homologia global (glifos) | [PROP] | \(a_i,d_i<\theta\), \(W_i\subseteq S_\theta(g_0)\) |
| Intervalo local \([a_i,d_{i,z_i})\) | [PROP] | modelo \(3\times3\) |
| Injetividade da assinatura | [PROP] | \(d_{i,0}\ne d_{i,1}\) |
| Fórmula exata da bottleneck \(\delta_i\) | [PROP] | nada |
| Robustez \(\varepsilon<\delta_{\min}/2\) | [COND] | teorema de estabilidade |
| Correção da síndrome \(Hu=b\) | [COND] | rank H = q, leitura/ECC/AEAD corretos |
| Indetectabilidade esteganográfica | [HIP] | não demonstrada |
| Benefício da topologia no protocolo | [HIP] | não demonstrado |
| Novidade/patente | [HIP] | busca não concluída |

**Nota final de método.** Toda vez que este trabalho for continuado, cada nova afirmação deve ser classificada como **Definição**, **Proposição demonstrada**, **Resultado condicional**, **Hipótese**, **Resultado experimental** ou **Conjectura** — e nenhuma deve ser promovida de categoria sem prova ou experimento correspondente.