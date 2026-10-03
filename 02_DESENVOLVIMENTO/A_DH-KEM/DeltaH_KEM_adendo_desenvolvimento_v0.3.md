# ΔH-KEM, adendo técnico v0.3

**Complemento ao documento de continuidade v0.2**  
**Foco:** nonces, separação de direções, persistência, rollback, formatos, invariantes e validação  
**Status:** especificação experimental, não auditada e não indicada para produção

---

## 1. Finalidade deste adendo

Este adendo transforma pontos ainda abstratos da versão 0.2 em decisões de engenharia verificáveis. As definições abaixo complementam e, quando houver conflito, substituem as formulações genéricas anteriores sobre `NonceDerive`, identificação de sessão, separação de direções e confirmação de estado.

## 2. Perfil criptográfico de referência

A versão de laboratório deve declarar um `suite_id` imutável, por exemplo:

```text
suite_id = "DeltaH-KEM-v0.3/ML-KEM-768/HKDF-SHA256/AEAD-TO-BE-FIXED/H1"
```

O nome da AEAD só poderá substituir `AEAD-TO-BE-FIXED` depois de definida a política de nonce, os limites de uso e a biblioteca adotada. Não se deve permitir negociação silenciosa de algoritmos.

O uso de um KEM deve seguir orientação normativa aplicável. A publicação NIST SP 800-227 descreve definições, propriedades, aplicações e recomendações para implementação e uso seguro de KEMs. A derivação de chaves deve usar uma KDF padronizada ou prevista pelo perfil, nunca uma função caseira.

## 3. Identificador canônico de sessão

Defina:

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

`lp(x)` significa codificação com prefixo de comprimento. Essa regra impede ambiguidades de concatenação.

## 4. Separação de direções

Cada direção deve possuir estado próprio:

\[
\mathsf{st}^{S\to R}_j
\quad\text{e}\quad
\mathsf{st}^{R\to S}_k.
\]

As raízes direcionais são derivadas com rótulos distintos:

\[
R^{S\to R}_0=\mathsf{Expand}(PRK,
\texttt{"DeltaH/root/S-to-R"}\parallel\mathsf{sessionID}),
\]

\[
R^{R\to S}_0=\mathsf{Expand}(PRK,
\texttt{"DeltaH/root/R-to-S"}\parallel\mathsf{sessionID}).
\]

O mesmo vale para transporte e padding. Assim, o contador 7 em uma direção não compartilha material com o contador 7 na direção contrária.

## 5. Derivação inicial extract-and-expand

\[
PRK=\mathsf{Extract}(salt,ss),
\]

com

\[
salt=H(
\texttt{"DeltaH/extract/v1"}\parallel
\mathsf{suiteID}\parallel
\mathsf{sessionID}
).
\]

Depois:

\[
R_0=\mathsf{Expand}(PRK,
\texttt{"DeltaH/root"}\parallel direction, L_R),
\]

\[
T_0=\mathsf{Expand}(PRK,
\texttt{"DeltaH/transport"}\parallel direction, L_T),
\]

\[
P_0=\mathsf{Expand}(PRK,
\texttt{"DeltaH/padding"}\parallel direction, L_P).
\]

A RFC 5869 especifica HKDF como uma KDF baseada em HMAC e organiza a derivação nas etapas Extract e Expand. Os rótulos acima são específicos do ΔH-KEM.

## 6. Política de nonce N1, recomendada para o protótipo

A chave do registro é:

\[
M_j=\mathsf{Expand}
\left(
R_{j-1},
\texttt{"DeltaH/message/v1"}\parallel
\mathsf{sessionID}\parallel
\mathsf{direction}\parallel
\mathsf{u64}(j)\parallel
h_{j-1},
L_M
\right).
\]

O nonce é:

\[
N_j=\mathsf{Expand}
\left(
M_j,
\texttt{"DeltaH/nonce/v1"}\parallel
\mathsf{sessionID}\parallel
\mathsf{direction}\parallel
\mathsf{u32}(epoch)\parallel
\mathsf{u64}(j)\parallel
h_{j-1},
L_N
\right).
\]

A KDF já deve produzir exatamente `L_N` bytes. Evitar truncamento informal fora da interface da KDF.

### Invariante crítico

Para toda repetição de uma mesma chave AEAD, os nonces devem ser distintos:

\[
K_i=K_j \land i\ne j
\quad\Longrightarrow\quad
N_i\ne N_j.
\]

Como a proposta deriva uma chave por registro, a condição operacional mais forte é:

```text
Para registros distintos a e b:
    (key_id[a], nonce[a]) != (key_id[b], nonce[b])
```

O risco dominante continua sendo rollback, que pode repetir simultaneamente a chave e o nonce.

## 7. Dados associados completos

Defina:

\[
AD_j=\mathsf{EncodeCanonical}(
version,
H(suiteID),
sessionID,
direction,
epoch,j,
h_{j-1},
H(metadata),
H(c_{kem})
).
\]

O ciphertext não precisa repetir todos os campos, mas a especificação deve indicar quais são transmitidos e quais são reconstruídos.

## 8. Reserva transacional e persistência

### Envio

```text
1. carregar estado confirmado S_j;
2. reservar atomicamente o índice j+1;
3. derivar chave, nonce e transporte em memória;
4. produzir ciphertext;
5. persistir ciphertext ou seu hash;
6. confirmar S_(j+1);
7. apagar S_j e temporários.
```

Se houver falha entre os passos 2 e 6, o índice reservado não deve ser reutilizado sem prova de que nenhuma cifra foi emitida.

### Recepção

```text
1. carregar S_j;
2. criar candidato S'_(j+1);
3. autenticar e decifrar;
4. validar formato, código e invariantes;
5. confirmar S'_(j+1) atomicamente;
6. somente então liberar a mensagem à aplicação.
```

A mensagem não deve ser entregue antes da persistência do novo estado. Caso contrário, uma queda após a entrega pode causar processamento duplicado.

## 9. Modelo explícito de rollback

Criptografia sozinha não detecta a restauração de uma fotografia completa e coerente do dispositivo. O ambiente precisa fornecer pelo menos um mecanismo externo, entre eles:

- contador monotônico protegido;
- log remoto autenticado;
- armazenamento antirrollback;
- checkpoints assinados;
- nova época após reinicialização não confiável.

Essa dependência deve constar do modelo de ameaças.

## 10. Invariantes formais

```text
counter_confirmed nunca diminui.
```

```text
cada callID é emitido no máximo uma vez.
```

```text
plaintext_released implica tag_verified.
```

```text
plaintext_released implica next_state_committed.
```

```text
AEAD_failure implica confirmed_state' = confirmed_state.
```

```text
send_key_id != receive_key_id para a mesma sessão e época.
```

```text
se emissor e receptor aceitaram o mesmo prefixo,
seus hashes de transcrição e transportes acumulados coincidem.
```

Esses invariantes devem ser modelados antes da integração completa, por exemplo em TLA+ com verificação de modelos.

## 11. Formato binário canônico

```text
version         : uint16 big-endian
suite_id_hash   : 32 bytes
session_id      : 32 bytes
direction       : uint8
                 # 0 = S->R, 1 = R->S
epoch           : uint32 big-endian
sequence        : uint64 big-endian
metadata_len    : uint32 big-endian
metadata        : metadata_len bytes
ciphertext_len  : uint32 big-endian
ciphertext      : ciphertext_len bytes
```

Todo campo deve ter faixa válida. Overflow de `epoch` ou `sequence` deve encerrar a sessão antes de reutilização.

## 12. Máquina de erros

Externamente, usar categorias mínimas:

```text
INVALID_RECORD
STATE_UNAVAILABLE
RESOURCE_LIMIT
```

Falhas de tag, padding, serialização, inversão e `Decode` devem convergir para `INVALID_RECORD`. Logs internos não devem conter chaves, plaintext ou representações topológicas secretas.

## 13. Limites contra negação de serviço

Antes de alocar ou normalizar, validar:

- tamanho máximo de metadata;
- tamanho máximo de ciphertext;
- profundidade máxima de palavra topológica;
- quantidade máxima de registros por época;
- janela máxima fora de ordem;
- custo máximo de normalização;
- profundidade máxima de recursão.

## 14. Vetores de teste

Cada vetor de laboratório deve conter:

```json
{
  "suite_id": "...",
  "case_id": "roundtrip-0001",
  "kem_seed": "hex...",
  "context": "hex...",
  "direction": 0,
  "epoch": 0,
  "sequence": 1,
  "transcript_before": "hex...",
  "transport_selector": "hex...",
  "encoded_message": "hex...",
  "transported_message": "hex...",
  "message_key": "hex...",
  "nonce": "hex...",
  "associated_data": "hex...",
  "ciphertext": "hex...",
  "transcript_after": "hex..."
}
```

Esses valores devem usar apenas sementes públicas de teste. O modo de produção não pode exportar segredos.

## 15. Testes negativos

Para cada vetor válido, alterar separadamente:

- versão;
- suíte;
- sessão;
- direção;
- época;
- sequência;
- histórico;
- metadata;
- ciphertext;
- tag;
- comprimento;
- padding;
- representação topológica;
- síndrome opcional.

Resultado esperado: rejeição uniforme e estado confirmado inalterado.

## 16. Testes de propriedade

```text
Decode(InverseAction(Phi, Action(Phi, Code(m)))) == m
```

```text
Deserialize(Serialize(x)) == x
```

```text
Compose(Inverse(phi), phi) == Identity
```

```text
Boundary(k) * Action_k == Action_(k-1) * Boundary(k)
```

```text
mudança em sessionID, direction, epoch, sequence ou transcript
altera chave, nonce ou AD segundo o perfil
```

## 17. Testes diferenciais

Manter duas implementações independentes da camada estrutural. Para as mesmas entradas, ambas devem produzir:

- a mesma serialização;
- o mesmo transporte;
- a mesma inversa;
- o mesmo hash de transcrição.

Divergências bloqueiam a mudança de versão.

## 18. Comparação experimental justa

Baseline:

```text
ML-KEM + KDF + AEAD + hash de transcrição
```

Variante:

```text
baseline + Code + transporte + inversão + invariantes topológicos
```

Comparar:

- latência;
- memória;
- tamanho do registro;
- cobertura de detecção de falhas;
- complexidade;
- quantidade de estados de erro;
- distinguishers;
- vazamento estimado;
- dificuldade de auditoria.

A camada topológica só deve permanecer se demonstrar propriedade adicional mensurável.

## 19. Critérios para a versão 0.4

1. formato binário congelado para laboratório;
2. invariantes testáveis;
3. modelo com rollback, falha e concorrência;
4. vetores positivos e negativos publicados;
5. ausência de reutilização de `(key_id, nonce)` em testes de falha;
6. duas implementações estruturais compatíveis;
7. comparação concluída com o baseline;
8. hipóteses não provadas claramente marcadas.

## 20. Decisão recomendada para o próximo protótipo

Usar:

- perfil unidirecional estrito;
- versão H1 linear;
- estados separados por direção;
- nonce N1 derivado;
- registros de tamanho fixo;
- reserva transacional de sequência;
- vetores reproduzíveis;
- nenhuma alegação de post-compromise security;
- nenhuma exposição da representação transportada.

## 21. Referências adicionadas

1. NIST. **SP 800-227: Recommendations for Key-Encapsulation Mechanisms**. Setembro de 2025. https://csrc.nist.gov/pubs/sp/800/227/final
2. NIST. **SP 800-38D: Recommendation for GCM and GMAC**. https://csrc.nist.gov/pubs/sp/800/38/d/final
3. Krawczyk, H.; Eronen, P. **RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function (HKDF)**. https://www.rfc-editor.org/info/rfc5869/
4. Lamport, L. **TLA+ resources and tools**. https://lamport.azurewebsites.net/tla/tla.html
