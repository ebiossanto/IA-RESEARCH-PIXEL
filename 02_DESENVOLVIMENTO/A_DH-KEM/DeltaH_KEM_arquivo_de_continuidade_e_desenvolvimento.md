# ΔH-KEM: Arquivo de Continuidade, Contribuições e Guia de Desenvolvimento

**Documento de apoio ao histórico completo da conversa e ao documento técnico principal**  
**Autor da linha de pesquisa:** Euzebio Soares Dos Santos  
**Versão:** 1.0  
**Data:** 20 de setembro de 2026  
**Status:** programa experimental de pesquisa, não auditado e não indicado para uso em produção

---

## 0. Finalidade deste arquivo

Este arquivo foi preparado para acompanhar o documento que contém o histórico integral da conversa sobre o projeto ΔH-KEM. Sua função é preservar as decisões já tomadas, consolidar as contribuições desenvolvidas, eliminar ambiguidades e fornecer um ponto de retomada para futuras etapas.

Ele não substitui o histórico. Ele funciona como:

- índice conceitual;
- registro de decisões;
- mapa das provas e limitações;
- guia de implementação;
- lista de riscos;
- plano de experimentos;
- roteiro de continuidade;
- checklist de revisão.

Qualquer continuação deverá distinguir claramente:

1. resultados provados;
2. resultados condicionais;
3. evidências experimentais;
4. conjecturas;
5. decisões de engenharia;
6. ideias abandonadas ou ainda não validadas.

---

# Parte I. Identidade atual do projeto

## 1. Nome de trabalho

**ΔH-KEM: Encapsulamento Pós-Quântico com Transporte Homotópico, Estado Topológico e Orçamento de Informação Estrutural.**

O nome pode ser alterado posteriormente, mas a notação ΔH-KEM deve permanecer associada a esta versão da linha de pesquisa para evitar confusão documental.

## 2. Tese central atual

A segurança não deve ser atribuída a caos, fractais, efeito borboleta ou deformações geométricas públicas.

A formulação defensável é:

\[
\boxed{
\text{KEM pós-quântico}
+
\text{AEAD}
+
\text{estado evolutivo}
+
\text{transporte topológico discreto}
+
\text{orçamento de vazamento }\Delta I
}
\]

A confidencialidade primária permanece ancorada em primitivas criptográficas estabelecidas. A topologia tem o papel de vincular:

- mensagem;
- contexto;
- posição;
- direção;
- época;
- histórico;
- trajetória de estado.

## 3. Frase de contribuição candidata

> O ΔH-KEM propõe uma arquitetura experimental em que uma sessão estabelecida por um KEM pós-quântico dirige transportes topológicos discretos dependentes da transcrição, enquanto o vazamento estrutural incremental é medido por informação mútua condicional.

Essa formulação é uma alegação de contribuição candidata, não uma prova de ineditismo.

---

# Parte II. Resultados já estabelecidos

## 4. Deformação pública reversível não acrescenta segurança

Se uma transformação pública

\[
F:X\to X
\]

é bijetiva e eficientemente invertível, então aplicar \(F\) a um ciphertext é apenas mudar sua representação.

Se

\[
\operatorname{Enc}^F(m;r)=F(\operatorname{Enc}(m;r)),
\]

um adversário contra o sistema transformado pode ser convertido em adversário contra o sistema original pela aplicação de \(F\) ao desafio.

### Consequência

A topologia não pode ser uma decoração pública aplicada depois da cifragem. Ela precisa participar de uma propriedade concreta do protocolo, como estado, contexto, integridade de trajetória ou verificação estrutural.

## 5. O toro produz uma estrutura essencialmente linear

Para

\[
\mathbb T^n=\mathbb R^n/\mathbb Z^n,
\]

temos

\[
\pi_1(\mathbb T^n)\cong\mathbb Z^n.
\]

Automorfismos induzidos atuam por matrizes inteiras invertíveis. Portanto, a escolha do toro não fornece, por si só, uma dificuldade topológica não linear.

### Consequência

A primeira implementação deve usar homologia por razões computacionais explícitas, sem afirmar que essa estrutura linear acrescenta dificuldade criptográfica.

## 6. Correção da ida e volta

Se a mensagem é codificada como

\[
w=\operatorname{Code}(m),
\]

transportada por

\[
\widetilde w=\Phi_*(w),
\]

e \(\Phi\) é invertível, então

\[
(\Phi^{-1})_*(\widetilde w)=w.
\]

Se também vale

\[
\operatorname{Decode}(\operatorname{Code}(m))=m,
\]

o receptor recupera a mensagem original.

## 7. Vazamento estrutural incremental

Definimos:

- \(S_j\): estado estrutural secreto;
- \(V_{j-1}\): visão adversarial anterior;
- \(C_j\): nova observação;
- \(V_j=(V_{j-1},C_j)\).

Então:

\[
\Delta I_j
=
H(S_j\mid V_{j-1})-H(S_j\mid V_j).
\]

Pela identidade da informação mútua condicional:

\[
\boxed{
\Delta I_j=I(S_j;C_j\mid V_{j-1})
}
\]

Essa é a definição formal central do orçamento de informação estrutural.

## 8. Órbita e estabilizador

Para uma ação finita \(G\curvearrowright X\):

\[
|\operatorname{Orb}(x)|
=
\frac{|G|}{|\operatorname{Stab}(x)|}.
\]

A medida

\[
\Delta I_{\mathrm{orb}}(x)
=
\log_2|\operatorname{Orb}(x)|
\]

mede diversidade combinatória, não bits de segurança.

---

# Parte III. Arquitetura consolidada

## 9. Componentes

O ΔH-KEM é composto por:

1. KEM pós-quântico;
2. KDF com separação de domínio;
3. PRF ou mecanismo equivalente para seleção de transporte;
4. AEAD;
5. complexo celular finito;
6. codificação de mensagens;
7. transportes invertíveis;
8. hash de transcrição;
9. máquina de estados persistente;
10. reserva transacional de sequência;
11. outbox imutável;
12. deduplicação no receptor;
13. mensuração de \(\Delta I\).

## 10. Estado direcional

Cada direção deve manter estado independente:

\[
\mathsf{st}^{S\to R}_j
\quad\text{e}\quad
\mathsf{st}^{R\to S}_k.
\]

Um estado mínimo contém:

\[
\mathsf{st}_j=
(R_j,T_j,P_j,h_j,epoch,j,\Phi_j).
\]

Onde:

- \(R_j\): raiz para derivação de chaves de mensagem;
- \(T_j\): chave de seleção de transporte;
- \(P_j\): material para padding;
- \(h_j\): hash da transcrição;
- `epoch`: geração da sessão;
- \(j\): contador;
- \(\Phi_j\): transporte acumulado.

## 11. Identificador de sessão

Uma definição canônica é:

\[
\mathsf{sessionID}=H(
\mathsf{lp}(\texttt{"DeltaH/session/v1"})\parallel
\mathsf{lp}(\mathsf{suiteID})\parallel
\mathsf{lp}(H(pk_R))\parallel
\mathsf{lp}(H(c_{\rm kem}))\parallel
\mathsf{lp}(\mathsf{ctx})\parallel
\mathsf{lp}(\mathsf{initiatorID})\parallel
\mathsf{lp}(\mathsf{responderID})
).
\]

`lp(x)` representa codificação com prefixo de comprimento.

## 12. Cifragem resumida

Para o registro \(j\):

\[
\phi_j=
\operatorname{Select}
\left(
\operatorname{PRF}_{T_{j-1}}
(
\mathsf{ctx}\parallel j\parallel h_{j-1}
)
\right),
\]

\[
\Phi_j=\phi_j\circ\Phi_{j-1},
\]

\[
w_j=\operatorname{Code}(m_j),
\]

\[
\widetilde w_j=(\Phi_j)_*(w_j),
\]

\[
x_j=\operatorname{Serialize}(\widetilde w_j),
\]

\[
M_j=\operatorname{KDF}
(R_{j-1},\mathsf{info}^{M}_j),
\]

\[
N_j=\operatorname{KDF}
(M_j,\mathsf{info}^{N}_j,L_N),
\]

\[
c_j=
\operatorname{AEAD.Enc}
(M_j,N_j,\operatorname{Pad}(x_j),AD_j).
\]

## 13. Decifragem resumida

O receptor reconstrói os mesmos valores, abre a AEAD e calcula:

\[
\widetilde w_j=
\operatorname{Deserialize}(
\operatorname{AEAD.Dec}(M_j,N_j,c_j,AD_j)
),
\]

\[
w_j=(\Phi_j^{-1})_*(\widetilde w_j),
\]

\[
m_j=\operatorname{Decode}(w_j).
\]

O estado só é confirmado depois de todas as verificações.

---

# Parte IV. Segurança do nonce

## 14. Invariante principal

\[
\boxed{
(K_i,N_i)\neq(K_j,N_j)
\quad\text{para operações distintas}
}
\]

A formulação recomendada é:

\[
M_j=\operatorname{Expand}
\left(
R_{j-1},
\operatorname{EncodeCanonical}
(
\texttt{"DeltaH/message/v1"},
\mathsf{sessionID},
\mathsf{direction},
\mathsf{epoch},
j,
h_{j-1}
),
L_M
\right),
\]

\[
N_j=\operatorname{Expand}
\left(
M_j,
\operatorname{EncodeCanonical}
(
\texttt{"DeltaH/nonce/v1"},
\mathsf{sessionID},
\mathsf{direction},
\mathsf{epoch},
j,
h_{j-1}
),
L_N
\right).
\]

## 15. Condições sistêmicas

A segurança do nonce depende de:

- sessão única;
- direções separadas;
- época monotônica;
- contador monotônico;
- nenhuma reutilização após falha;
- reserva persistente antes da cifragem;
- proteção contra rollback;
- encerramento antes de overflow.

## 16. Regra de falha

Um contador reservado é considerado consumido, mesmo que a cifra não seja concluída.

\[
\boxed{
\text{é permitido perder um número, mas não reutilizá-lo}
}
\]

---

# Parte V. Reserva transacional do contador

## 17. Máquina de estados

```text
DISPONÍVEL -> RESERVADO -> CIFRADO -> ENVIADO
                    \\-> ABANDONADO
```

`RESERVADO` nunca retorna a `DISPONÍVEL`.

## 18. Fluxo recomendado

```text
TRANSAÇÃO A
    incrementar contador
    inserir reserva
COMMIT

FORA DA TRANSAÇÃO
    derivar chave e nonce
    cifrar

TRANSAÇÃO B
    confirmar novo estado
    inserir frame na outbox
    marcar reserva como cifrada
COMMIT

TRANSMITIR FRAME DA OUTBOX
```

## 19. Padrão SQL de reserva

```sql
WITH advanced AS (
    UPDATE delta_session_direction
       SET next_sequence = next_sequence + 1,
           state_version = state_version + 1,
           updated_at = CURRENT_TIMESTAMP
     WHERE session_id = :session_id
       AND direction = :direction
       AND status = 'ACTIVE'
       AND next_sequence < :max_sequence
    RETURNING
        epoch,
        next_sequence - 1 AS reserved_sequence,
        state_version,
        transcript_hash,
        encrypted_state
)
INSERT INTO delta_counter_reservation (
    reservation_id,
    session_id,
    direction,
    epoch,
    sequence_number,
    state_version,
    status
)
SELECT
    :reservation_id,
    :session_id,
    :direction,
    epoch,
    reserved_sequence,
    state_version,
    'RESERVED'
FROM advanced
RETURNING
    reservation_id,
    epoch,
    sequence_number,
    state_version;
```

## 20. Perfil inicial

Para a primeira implementação, deve existir no máximo uma reserva pendente por sessão, direção e época.

Isso simplifica:

- ordem;
- transcrição;
- transporte;
- recuperação;
- prova de correção;
- testes de concorrência.

---

# Parte VI. Idempotência e outbox

## 21. Regra principal

\[
\boxed{
\text{retransmitir os mesmos bytes, nunca recifrar}
}
\]

Se

\[
F_j=\mathsf{Header}_j\parallel\mathsf{Metadata}_j\parallel c_j,
\]

toda tentativa deve enviar exatamente \(F_j\).

## 22. Identidade do registro

\[
\mathsf{RecordID}_j=
(
\mathsf{sessionID},
\mathsf{direction},
\mathsf{epoch},
j
).
\]

E:

\[
\mathsf{frameHash}_j=H(F_j).
\]

## 23. Estados da outbox

```text
PENDING -> IN_FLIGHT -> ACKNOWLEDGED
    \\          \\-> DEAD_LETTER
     \\-> DEAD_LETTER
```

`IN_FLIGHT -> PENDING` é permitido somente por expiração de lease.

## 24. Campos imutáveis

Depois da inserção, não podem mudar:

- `outbox_id`;
- `session_id`;
- `direction`;
- `epoch`;
- `sequence_number`;
- `protocol_version`;
- `suite_id_hash`;
- `frame_bytes`;
- `frame_hash`;
- `created_at`.

## 25. Campos operacionais mutáveis

- `delivery_status`;
- `attempt_count`;
- `worker_id`;
- `lease_token`;
- `lease_expires_at`;
- timestamps de tentativa;
- códigos operacionais de erro.

## 26. Deduplicação no receptor

Para um registro recebido:

### Desconhecido

- autenticar;
- decifrar;
- validar;
- atualizar estado;
- registrar hash;
- entregar uma vez.

### Conhecido e mesmo hash

- não decifrar novamente;
- não atualizar estado;
- não entregar novamente;
- devolver o mesmo resultado lógico.

### Conhecido e hash diferente

- rejeitar;
- não alterar estado;
- registrar conflito;
- considerar encerramento da sessão.

Formalmente, deseja-se:

\[
\delta(\delta(S,F_j),F_j)=\delta(S,F_j).
\]

---

# Parte VII. Trigger de imutabilidade

## 27. Implementação recomendada

```sql
CREATE OR REPLACE FUNCTION delta_outbox_protect_immutable()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY INVOKER
SET search_path = pg_catalog, public
AS $function$
DECLARE
    changed_fields TEXT[] := ARRAY[]::TEXT[];
BEGIN
    IF NEW.outbox_id IS DISTINCT FROM OLD.outbox_id THEN
        changed_fields := array_append(changed_fields, 'outbox_id');
    END IF;

    IF NEW.session_id IS DISTINCT FROM OLD.session_id THEN
        changed_fields := array_append(changed_fields, 'session_id');
    END IF;

    IF NEW.direction IS DISTINCT FROM OLD.direction THEN
        changed_fields := array_append(changed_fields, 'direction');
    END IF;

    IF NEW.epoch IS DISTINCT FROM OLD.epoch THEN
        changed_fields := array_append(changed_fields, 'epoch');
    END IF;

    IF NEW.sequence_number IS DISTINCT FROM OLD.sequence_number THEN
        changed_fields := array_append(changed_fields, 'sequence_number');
    END IF;

    IF NEW.protocol_version IS DISTINCT FROM OLD.protocol_version THEN
        changed_fields := array_append(changed_fields, 'protocol_version');
    END IF;

    IF NEW.suite_id_hash IS DISTINCT FROM OLD.suite_id_hash THEN
        changed_fields := array_append(changed_fields, 'suite_id_hash');
    END IF;

    IF NEW.frame_bytes IS DISTINCT FROM OLD.frame_bytes THEN
        changed_fields := array_append(changed_fields, 'frame_bytes');
    END IF;

    IF NEW.frame_hash IS DISTINCT FROM OLD.frame_hash THEN
        changed_fields := array_append(changed_fields, 'frame_hash');
    END IF;

    IF NEW.created_at IS DISTINCT FROM OLD.created_at THEN
        changed_fields := array_append(changed_fields, 'created_at');
    END IF;

    IF cardinality(changed_fields) > 0 THEN
        RAISE EXCEPTION
            USING
                ERRCODE = 'integrity_constraint_violation',
                MESSAGE = format(
                    'Tentativa de alterar campos imutáveis: %s',
                    array_to_string(changed_fields, ', ')
                ),
                DETAIL = format(
                    'outbox_id=%s; tabela=%I.%I',
                    OLD.outbox_id,
                    TG_TABLE_SCHEMA,
                    TG_TABLE_NAME
                );
    END IF;

    RETURN NEW;
END;
$function$;
```

```sql
CREATE TRIGGER delta_outbox_protect_immutable_trg
BEFORE UPDATE ON delta_outbox
FOR EACH ROW
EXECUTE FUNCTION delta_outbox_protect_immutable();
```

## 28. Defesa em camadas

O trigger deve ser acompanhado por:

- privilégios por coluna;
- restrição `UNIQUE` do RecordID;
- `CHECK` do hash;
- proteção contra `DELETE`;
- revogação de `TRUNCATE`;
- auditoria externa, se necessária.

---

# Parte VIII. Contribuições técnicas adicionais

## 29. Separar estado criptográfico de estado operacional

A tabela de sessão deve conter material criptográfico protegido. A outbox deve conter somente o frame final e metadados operacionais.

Não armazenar diretamente na outbox:

- chaves de mensagem;
- nonces derivados, se forem implícitos;
- raiz de cadeia;
- chave de transporte;
- plaintext;
- representação topológica não cifrada.

## 30. Usar hash de frame, não hash isolado do ciphertext

O hash deve cobrir o frame inteiro:

\[
H(
header\parallel metadata\parallel ciphertext
).
\]

Isso vincula a confirmação à representação de rede efetivamente transmitida.

## 31. Entrega à aplicação por inbox transacional

O receptor deve confirmar, na mesma transação:

- registro recebido;
- novo estado criptográfico;
- item pendente para aplicação.

A aplicação consome a inbox de maneira idempotente.

Isso evita liberar plaintext e cair antes de persistir que ele foi processado.

## 32. Chave de idempotência de negócio

Para efeitos externos:

\[
\mathsf{idempotencyKey}
=
H(
\mathsf{domain}
\parallel\mathsf{sessionID}
\parallel\mathsf{direction}
\parallel\mathsf{epoch}
\parallel j
\parallel\mathsf{operationType}
).
\]

Essa chave deve acompanhar chamadas externas que aceitem idempotência.

## 33. Falhas de efeitos externos

Se um efeito externo ocorrer e o processo cair antes da confirmação local, pode haver repetição. Nenhuma tabela local resolve sozinha esse problema.

Alternativas:

- API externa idempotente;
- protocolo de confirmação;
- operação compensável;
- modelo explícito de entrega pelo menos uma vez;
- reconciliação posterior.

## 34. AEAD resistente a mau uso

Uma AEAD resistente à repetição acidental de nonce pode ser considerada como defesa adicional, mas não substitui:

- reserva monotônica;
- persistência;
- separação de direção;
- epoch;
- proteção contra rollback.

## 35. Proteção do estado em repouso

`encrypted_state` deve ser protegido por uma chave de armazenamento distinta das chaves da sessão. A definição dessa proteção precisa especificar:

- algoritmo;
- rotação;
- contexto autenticado;
- versão;
- recuperação;
- política de backup;
- impacto de rollback.

## 36. Não registrar segredos

Logs não devem conter:

- `ss` do KEM;
- chave raiz;
- chave de mensagem;
- chave de transporte;
- nonce associado a chaves reais, salvo política explicitamente analisada;
- plaintext;
- código topológico antes da AEAD.

Logs podem conter:

- identificador opaco de sessão;
- direção;
- época;
- sequência;
- status;
- código de erro categórico;
- hash do frame;
- identificador do worker.

---

# Parte IX. Provas e modelos ainda necessários

## 37. Lema de unicidade da derivação

Provar, sob hipóteses declaradas, que operações distintas possuem entradas canônicas distintas na derivação de chave e nonce.

Hipóteses:

1. `sessionID` não colide no modelo;
2. direção é codificada;
3. época não diminui;
4. contador não se repete;
5. codificação é injetiva;
6. rollback não detectado está fora do modelo ou é controlado externamente.

## 38. Teorema de correção stateful

Extender a prova de correção para incluir:

- reserva;
- outbox;
- retransmissão;
- deduplicação;
- confirmação;
- falha e recuperação.

## 39. Integridade de trajetória

Formalizar um jogo no qual o adversário tenta fazer o receptor aceitar:

- índice diferente;
- contexto diferente;
- direção diferente;
- época diferente;
- histórico diferente;
- frame conflitante.

## 40. Segurança multi-sessão

Modelar múltiplas sessões concorrentes com a mesma chave pública de longo prazo.

## 41. Forward secrecy

Especificar exatamente qual estado pode ser comprometido e em qual instante.

Não afirmar forward secrecy completa apenas porque existe uma cadeia de hash.

## 42. Post-compromise security

Exige nova entropia desconhecida pelo adversário. Atualização determinística de estado conhecido não recupera segurança.

## 43. Modelo TLA+

Variáveis mínimas:

```text
sequence
reserved
outbox
senderState
receiverState
received
applicationInbox
leases
acks
```

Ações mínimas:

```text
Reserve
Encrypt
PersistFrame
ClaimFrame
Send
ReceiveNew
ReceiveDuplicate
Acknowledge
ExpireLease
CrashSender
CrashReceiver
Recover
RollbackAttempt
```

Invariantes:

```text
NoSequenceReuse
OneFramePerRecordID
ImmutableFrame
NoDoubleDelivery
FailureDoesNotAdvanceReceiver
AckDoesNotChangeFrame
CommittedPrefixAgreement
```

---

# Parte X. Experimentos prioritários

## 44. Baseline obrigatório

Comparar:

```text
A. ML-KEM + KDF + AEAD + transcrição
```

com:

```text
B. A + Code + transporte topológico + inversão + invariantes
```

## 45. Métricas

- latência de cifragem;
- latência de decifragem;
- custo do transporte;
- tamanho do frame;
- memória do estado;
- profundidade da fila;
- contenção de locks;
- custo de deduplicação;
- tempo de recuperação;
- taxa de conflitos;
- capacidade de detectar falhas;
- estimativa de \(\Delta I\).

## 46. Testes de falha

Injetar queda:

1. antes da reserva;
2. após reserva;
3. após derivação;
4. após cifragem;
5. antes da outbox;
6. após outbox;
7. durante transmissão;
8. após recepção;
9. antes da confirmação do receptor;
10. após confirmação e antes do ACK;
11. após ACK e antes da atualização do emissor.

## 47. Testes de concorrência

Executar vários workers e verificar:

- nenhuma reserva duplicada;
- nenhum frame reivindicado simultaneamente;
- leases independentes;
- retransmissão estável;
- ausência de alteração do frame;
- ausência de processamento duplo.

## 48. Testes topológicos

- condição de cadeia;
- inversibilidade;
- ida e volta;
- órbitas;
- estabilizadores;
- subespaços invariantes;
- colisões de palavras;
- distinguishers;
- vazamento de comprimento;
- linearização.

## 49. Testes de mutação

Alterar separadamente:

- versão;
- suíte;
- sessão;
- direção;
- época;
- sequência;
- transcrição;
- metadata;
- ciphertext;
- tag;
- padding;
- frame hash;
- transporte serializado.

Resultado esperado:

```text
rejeição uniforme
nenhum avanço de estado
nenhuma entrega à aplicação
```

---

# Parte XI. Decisões sugeridas para o próximo protótipo

## 50. Perfil v0.4 sugerido

- ML-KEM por biblioteca externa validada;
- HKDF ou KDF formalmente fixada;
- uma AEAD fixada com política de nonce documentada;
- perfil unidirecional estrito inicialmente;
- versão H1 da camada topológica;
- uma reserva pendente por direção;
- nonce implícito derivado;
- registros de tamanho fixo;
- PostgreSQL para estado persistente;
- outbox imutável;
- inbox idempotente;
- TLA+ para máquina de estados;
- duas implementações estruturais independentes;
- nenhuma alegação de post-compromise security.

## 51. Ordem de implementação

1. congelar tipos e formatos;
2. criar esquema SQL;
3. implementar reserva;
4. implementar outbox;
5. implementar triggers;
6. implementar worker de lease;
7. implementar receptor deduplicador;
8. criar vetores de teste sem criptografia real;
9. modelar falhas;
10. integrar AEAD;
11. integrar KEM;
12. integrar transporte H1;
13. comparar com baseline;
14. revisar segurança;
15. documentar resultados negativos.

---

# Parte XII. Erros a evitar

## 52. Recifrar durante retransmissão

Proibido. O sistema deve reenviar o frame persistido.

## 53. Atualizar `frame_bytes` por UPSERT

Proibido. O conflito deve comparar hashes e falhar se forem diferentes.

## 54. Liberar plaintext antes do commit

Proibido. Primeiro persistir estado e inbox, depois liberar para processamento.

## 55. Reutilizar contador abandonado

Proibido. Contador reservado é consumido.

## 56. Compartilhar cadeia entre direções

Proibido. Envio e recebimento devem ter domínios separados.

## 57. Depender apenas do trigger

Insuficiente. Usar privilégios, constraints e auditoria.

## 58. Confundir tamanho de órbita com segurança

Proibido. Órbita mede diversidade, não indistinguibilidade.

## 59. Afirmar segurança quântica da topologia

Não demonstrado. A base pós-quântica vem do KEM escolhido e de suas hipóteses.

## 60. Usar a construção em produção

Não recomendado antes de implementação, análise formal, criptoanálise independente e auditoria.

---

# Parte XIII. Critérios de continuidade ou abandono

## 61. Continuar se

- a implementação stateful puder ser formalizada;
- os invariantes forem verificáveis;
- a camada topológica oferecer benefício mensurável;
- o custo for aceitável;
- não surgirem distinguishers graves;
- a comparação com baseline justificar a complexidade.

## 62. Simplificar se

- a topologia apenas duplicar um hash chain;
- a versão π1 for excessivamente complexa;
- a homologia expuser invariantes úteis ao atacante;
- a serialização canônica for difícil;
- a latência ou memória forem excessivas.

## 63. Abandonar a hipótese topológica como componente criptográfico se

- a mensagem puder ser classificada por invariantes públicos;
- o transporte não acrescentar propriedade operacional;
- a complexidade aumentar riscos sem benefício;
- uma construção convencional obtiver o mesmo resultado de forma mais simples.

O abandono de uma hipótese não invalida o trabalho. Um resultado negativo rigoroso pode ser uma contribuição científica.

---

# Parte XIV. Checklist para retomada futura

## 64. Antes de escrever código

- [ ] Ler o histórico integral.
- [ ] Ler este arquivo.
- [ ] Identificar a versão da especificação.
- [ ] Separar prova, hipótese e decisão de engenharia.
- [ ] Fixar o perfil experimental.

## 65. Antes de integrar criptografia real

- [ ] Formatos canônicos congelados.
- [ ] Reserva transacional testada.
- [ ] Outbox imutável testada.
- [ ] Deduplicação testada.
- [ ] Modelo de rollback definido.
- [ ] Invariantes formalizados.
- [ ] Vetores de teste publicados.

## 66. Antes de alegar segurança

- [ ] Prova de correção completa.
- [ ] Modelo multi-sessão.
- [ ] Limites de consultas.
- [ ] Limites de uso de chaves e nonces.
- [ ] Análise de comprimento e metadata.
- [ ] Criptoanálise externa.
- [ ] Comparação com baseline.
- [ ] Revisão de originalidade.

---

# Parte XV. Registro de decisões

## 67. Decisões aceitas

- Confidencialidade ancorada no KEM e AEAD.
- Topologia usada como semântica de trajetória.
- Versão H1 antes da versão π1.
- Estado separado por direção.
- Nonce derivado com sessão, direção, época, sequência e transcrição.
- Reserva confirmada antes da cifragem.
- Outbox com frame final imutável.
- Retransmissão dos mesmos bytes.
- Deduplicação por RecordID e hash.
- Entrega à aplicação somente após confirmação persistente.

## 68. Decisões pendentes

- AEAD concreta;
- KDF concreta e parâmetros;
- formato final de contexto;
- política de autenticação das identidades;
- complexo celular experimental;
- família de transportes;
- política de padding;
- retenção da outbox e inbox;
- mecanismo externo antirrollback;
- linguagem da implementação principal;
- biblioteca de ML-KEM.

## 69. Questões abertas

1. A camada topológica oferece alguma propriedade que um hash chain não oferece?
2. Qual noção formal captura melhor a integridade de trajetória?
3. Como estimar \(\Delta I\) sem viés excessivo?
4. Quais invariantes topológicos vazam mais informação?
5. Qual família de mapas de cadeia oferece diversidade sem custo excessivo?
6. A versão π1 oferece benefício suficiente para justificar sua complexidade?
7. Como inserir nova entropia para recuperação pós-comprometimento?
8. Como formalizar rollback completo do dispositivo?

---

# Parte XVI. Referências técnicas de acompanhamento

Estas referências devem acompanhar a continuação bibliográfica:

1. NIST FIPS 203, padrão ML-KEM.
2. NIST SP 800-227, recomendações para KEMs.
3. NIST SP 800-38D e revisões aplicáveis, caso GCM seja considerado.
4. RFC 5869, HKDF.
5. RFC 5116, interface AEAD e requisitos de nonce.
6. RFC 8452, AES-GCM-SIV como referência de resistência a mau uso de nonce.
7. Documentação do PostgreSQL sobre transações, triggers, `UPDATE ... RETURNING`, `ON CONFLICT`, bloqueios e `SKIP LOCKED`.
8. Literatura sobre ações de grupos e isomorfismo de reticulados.
9. Literatura de ataques a criptografia baseada em tranças.
10. Análises formais de protocolos ratcheting.
11. Referências de topologia algébrica, homotopia discreta e homologia celular.

---

# Parte XVII. Nota de encerramento

O projeto atingiu uma mudança conceitual importante. A formulação inicial buscava segurança na deformação caótica de um espaço. A formulação atual é mais rigorosa:

- o KEM estabelece o segredo;
- a KDF separa funções;
- a AEAD protege o registro;
- o transporte topológico representa a trajetória;
- a transcrição vincula a sequência;
- a reserva evita repetição;
- a outbox garante retransmissão estável;
- a inbox garante aplicação idempotente;
- \(\Delta I\) mede vazamento estrutural.

A prioridade não deve ser tornar a proposta mais complexa. Deve ser demonstrar, com provas e experimentos, quais propriedades adicionais a camada topológica realmente oferece.

Em futuras versões, toda modificação deverá registrar:

```text
versão
motivação
alterações
hipóteses
provas afetadas
riscos introduzidos
resultados experimentais
questões pendentes
```

Esse procedimento permitirá continuar o trabalho sem perder as conclusões corretas nem reintroduzir ideias já descartadas.
