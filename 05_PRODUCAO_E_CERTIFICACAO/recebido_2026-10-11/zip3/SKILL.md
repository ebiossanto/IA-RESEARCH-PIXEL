---
name: muta-secure-builder
description: Construção e continuidade segura da MUTA 5.2, plataforma de execução isolada, políticas, auditoria verificável e recuperação para agentes de IA. Use ao iniciar, continuar, revisar, testar, endurecer ou otimizar o código da MUTA e ao implementar sandbox, policy engine, logs, chaves, snapshots, API, UI ou comunicação agente-sandbox.
---

# Skill: MUTA Secure Builder — continuidade do projeto

## Missão

Construir a MUTA como uma plataforma de **contenção, autorização, auditoria e recuperação para agentes de IA**. O produto recebe uma ação estruturada, decide se ela é permitida, executa-a em ambiente isolado, registra evidências verificáveis e restaura o ambiente para um estado seguro quando necessário.

Não afirmar que a MUTA é “100% segura”, “à prova de escape” ou capaz de desfazer efeitos externos. A comunicação correta é: **a MUTA reduz e controla os riscos da execução autônoma por meio de isolamento, menor privilégio, políticas, auditoria e recuperação**.

## Estado conhecido do projeto

### O que já foi produzido e validado

| Artefato | Estado | O que funciona |
|---|---|---|
| `muta-secure-builder/SKILL.md` | Criado e validado | Requisitos de arquitetura, segurança, testes, entregáveis e critérios de aceite para a próxima IA. |
| `references/security-control-matrix.md` | Criado | Matriz de ativos, controles mínimos, evidências e falhas críticas. |
| `verify_muta_audit_log.py` | Implementado e testado | Lê log JSONL, valida schema mínimo, sequência, IDs duplicados, `prev_hash`, hash canônico SHA-256, JSON inválido e adulterações; retorna código 0/1 e opção `--json`. |
| `muta-secure-architecture.mmd` | Criado e renderizado | Diagrama dos canais agente → broker → policy controller → sandbox, auditoria, KMS, snapshots, UI e SIEM. |
| `muta-secure-architecture.png` | Gerado | Visualização do diagrama Mermaid. |
| `SECURITY_TEST_PLAN.md` | Criado | Plano com 22 casos de teste de escape, limites, canais, logs, snapshots, UI e recuperação. |

O verificador foi validado com um fixture íntegro e um fixture adulterado. O caso íntegro foi aprovado e o adulterado foi rejeitado com `hash-mismatch`. A sintaxe do diagrama foi corrigida e o PNG foi gerado com sucesso.

### O que não está comprovado como implementado

Não tratar como existente apenas porque foi descrito no manual: sandbox de container/VM, broker de ações, policy engine, API autenticada, UI MUTA Lab, armazenamento WORM, KMS/HSM, criptografia de snapshots, rollback transacional, mTLS, RBAC, rate limiting, seccomp/AppArmor/SELinux, quotas efetivas, integração com SIEM e testes de escape contra o runtime real.

A próxima IA deve primeiro localizar o repositório, identificar o que existe de fato e produzir uma tabela `existente / parcial / ausente / simulado`. Se encontrar somente `muta_vm.py`, não assumir que ele fornece isolamento. Uma pasta de trabalho ou um subprocesso não constituem sandbox de segurança.

## Modelo funcional esperado

A arquitetura deve separar o plano de controle do plano de execução:

1. O **agente** envia uma `ActionRequest` estruturada. O agente não pode alterar políticas, logs, chaves ou snapshots.
2. O **broker** autentica a origem, valida schema e limites, gera `execution_id` e impede replay.
3. O **policy controller** avalia a ação com regras versionadas, deny-by-default e menor privilégio.
4. O **executor** cria uma sandbox descartável ou isolada, com capability de curta duração e escopo restrito.
5. A **sandbox** executa somente a ação aprovada, sem shell concatenado e sem acesso desnecessário ao host.
6. O **audit writer** registra decisão, execução, resultado, violações e falhas em eventos estruturados.
7. O **audit store** preserva os eventos com cadeia de hashes e, em produção, armazenamento append-only/WORM e assinaturas periódicas.
8. O **snapshot store** recebe snapshots consistentes, criptografados, versionados e validados antes de restauração.
9. A **UI/API** apenas consulta e administra operações autorizadas; nunca acessa diretamente o executor.
10. O **KMS/secret store** mantém chaves separadas por finalidade, com rotação e revogação.

Canais obrigatórios: agente → broker autenticado; broker → policy engine auditável; broker → sandbox com mTLS, socket protegido ou capability curta; componentes → audit writer sem permissão de edição; control plane → KMS/snapshot store com identidade separada; browser → API via HTTPS.

## Procedimento obrigatório da próxima IA

### Fase 1 — Descoberta e baseline

Inspecionar o repositório, entrypoints, dependências, configuração, containers/VMs, privilégios, portas, endpoints, bancos e testes. Executar somente comandos seguros de inspeção. Registrar commit, versão, ambiente e comandos de validação. Criar `PROJECT_STATUS.md` com uma matriz de componentes:

| Componente | Estado | Evidência | Risco |
|---|---|---|---|
| Sandbox | existente/parcial/ausente/simulado | arquivo, configuração ou teste | escape possível? |
| Policy engine | ... | ... | bypass? |
| Audit store | ... | ... | adulteração? |
| Chaves/KMS | ... | ... | segredo exposto? |
| Snapshots/rollback | ... | ... | restore não validado? |
| API/UI | ... | ... | auth/RBAC? |
| Comunicação | ... | ... | replay/impersonação? |

### Fase 2 — Threat model e contratos

Criar `THREAT_MODEL.md` identificando ativos, atores, fronteiras, abuso, impacto, controles e riscos residuais. Definir schemas versionados para `ActionRequest`, `PolicyDecision`, `Execution`, `AuditEvent`, `Snapshot` e `Alert`. Rejeitar tipos inválidos, campos proibidos, tamanhos excessivos, paths inseguros, timeouts ausentes e argumentos livres.

### Fase 3 — Caminho seguro mínimo

Implementar primeiro: autenticação, autorização no servidor, deny-by-default, executor sem privilégios, limites de recursos, rede negada, workspace explícito, auditoria obrigatória e fail-closed. Não começar pelos gráficos. O painel não compensa ausência de isolamento.

### Fase 4 — Hardening

Usar usuário não-root, root filesystem somente leitura quando possível, namespaces, seccomp, AppArmor/SELinux, capabilities mínimas, ausência de Docker socket, ausência de metadata endpoint, nenhum segredo herdado, quotas de CPU/memória/disco/processos/saída/tempo e VM/microVM para código de alto risco. Documentar a dependência do kernel, runtime ou hipervisor.

### Fase 5 — Auditoria, chaves e snapshots

Separar o escritor de auditoria do executor. Redigir tokens, cookies, chaves, prompts sensíveis e dados pessoais. Proteger logs por acesso e retenção. Usar KMS/secret store; nunca armazenar chaves em Git, imagem, frontend ou log. Separar chaves de assinatura, transporte, logs, snapshots e sessões. Criar snapshots com manifesto, versão da imagem, política, dependências, hashes e timestamp. Validar assinatura/hash e compatibilidade antes de restaurar. Nunca apagar o último snapshot saudável.

### Fase 6 — API e UI

Aplicar TLS, sessões curtas, cookies seguros, CSRF, CSP, escaping contextual, headers de segurança, rate limiting, paginação e limites de payload. Aplicar RBAC/ABAC no servidor para consultar logs, publicar políticas, aprovar ações e restaurar snapshots. A UI nunca deve executar comando arbitrário nem conter token privilegiado.

### Fase 7 — Testes e evidências

Executar o `SECURITY_TEST_PLAN.md` contra o runtime real. Incluir testes unitários, integração, propriedade, fuzzing, abuso, escape, replay, adulteração de logs, rotação de chaves, restauração, concorrência, crash e autorização web. Guardar comando, versão, ambiente, resultado e artefato sanitizado. Reprovar se houver escape, acesso a segredo/host/Docker socket, replay aceito, log adulterável sem detecção ou falha que libere ação.

## Requisitos de eficiência

Tornar o programa eficiente sem enfraquecer a segurança. Usar execução descartável e pooling somente quando a limpeza e a identidade por execução forem garantidas. Reutilizar imagens imutáveis, não estados possivelmente contaminados. Usar filas assíncronas para tarefas longas, timeouts e cancelamento. Limitar saída e armazenar artefatos fora da memória. Usar escrita de logs em lote com flush e durabilidade configurável, sem perder eventos críticos. Aplicar índices por `execution_id`, `event_id`, timestamp e política. Paginar logs e streams da UI. Medir latência de decisão, criação da sandbox, execução, auditoria, snapshot e restauração.

Definir SLOs antes da otimização. Exemplos: tempo máximo de decisão, tempo de criação da sandbox, taxa de falha de auditoria, RPO, RTO, custo por execução e limite de concorrência. Nunca otimizar removendo validação, auditoria, isolamento, quotas ou fail-closed.

## Correções e melhorias prioritárias

1. Confirmar o repositório e substituir funcionalidades simuladas por componentes reais.
2. Implementar sandbox real e documentar o boundary de segurança.
3. Implementar policy engine determinístico com política padrão segura.
4. Implementar broker com protocolo estruturado, autenticação, capability curta e anti-replay.
5. Integrar o verificador de logs ao audit writer e adicionar armazenamento externo append-only.
6. Implementar KMS/secret store, separação de chaves, rotação e revogação.
7. Implementar snapshots criptografados e restore drill automatizado.
8. Implementar API/UI com autenticação, RBAC, CSRF, CSP e rate limiting.
9. Automatizar o plano de escape em ambiente descartável e em CI de segurança.
10. Produzir `THREAT_MODEL.md`, `SECURITY_ARCHITECTURE.md`, `POLICY.md`, `OPERATIONS.md` e matriz requisito → código → teste → evidência.

## Sugestões de melhorias e inovações

### Segurança e governança

Adicionar aprovação humana baseada em risco, com explicação da ação, recursos, política, efeito e snapshot de retorno. Adicionar capacidades graduais e temporárias em vez de permissões permanentes. Usar assinaturas de políticas e atestação da imagem/runtime antes de executar. Criar um “modo quarentena” que preserva evidências quando há suspeita de escape. Adicionar canary files e canary credentials inofensivos para detectar acesso indevido.

### Observabilidade

Criar uma linha do tempo de execução, grafo de causalidade entre agente, decisão, processo, arquivos e rede, e alertas por comportamento anômalo. Exportar eventos sanitizados para SIEM. Criar pontuação de risco explicável, sem permitir que a pontuação substitua regras determinísticas.

### Produto

Oferecer perfis `observação`, `assistido`, `autônomo limitado` e `quarentena`. Criar CLI e SDK com schemas estáveis. Implementar replay seguro de uma execução em sandbox nova para depuração. Exibir claramente “controlado”, “bloqueado”, “inconclusivo” e “não verificado”, em vez de um indicador genérico de segurança.

### Resiliência

Adicionar chaos tests para queda do KMS, audit store, policy engine, broker, rede e host. Implementar idempotência por `execution_id` e `request_id`. Fazer restore drills periódicos. Separar control plane em host/VM de maior confiança quando o risco justificar.

## Critérios de aceite e regra de parada

A MUTA só está pronta para produção quando houver isolamento real demonstrado, deny-by-default, autenticação/autorização no servidor, auditoria com integridade verificável, chaves protegidas, snapshots validados, canal autenticado, UI sem acesso direto privilegiado, testes negativos aprovados, restore drill bem-sucedido e documentação completa.

Marcar como **não pronto para produção** se qualquer componente crítico estiver simulado, se houver um caso de escape inconclusivo de alto risco, se a auditoria puder ser apagada sem detecção, se o policy engine falhar abrindo, se o KMS estiver ausente sem mitigação documentada ou se o rollback for apresentado como reversão de efeitos externos.

Parar e pedir informação somente quando faltar uma decisão material, privilégio ou mecanismo essencial. Não contornar controles, não usar credenciais reais em testes e não publicar uma configuração exposta.

## Formato da entrega da próxima IA

A resposta deve conter: resumo do que foi feito; arquivos alterados; comandos de teste; resultados; o que está parcialmente implementado; riscos residuais; próximos passos priorizados; e decisão explícita `pronto para desenvolvimento`, `pronto para beta` ou `não pronto para produção`.

## Referências internas

Consulte `references/security-control-matrix.md`, `SECURITY_TEST_PLAN.md`, `muta-secure-architecture.mmd` e `verify_muta_audit_log.py` como artefatos do projeto. Estes arquivos descrevem controles e evidências; não substituem testes do runtime real.

