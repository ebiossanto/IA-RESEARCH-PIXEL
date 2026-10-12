# PIXEL — Modelo de ameaças

## Escopo

Esta versão valida propriedades combinatórias do protótipo RIC em grafos simples não direcionados. Ela não recebe conteúdo de usuário pela rede e não executa comandos arbitrários.

## Ativos

1. Integridade do código e dos relatórios.
2. Reprodutibilidade dos resultados.
3. Clareza sobre o que é prova, hipótese e limitação.

## Atores e abusos

| Ameaça | Exemplo | Mitigação presente | Residual |
|---|---|---|---|
| Resultado adulterado | editar um JSON de evidência | testes regeneráveis + SHA-256 | hash local não é assinatura externa |
| Entrada inválida | `--vertices 0` ou grande demais | validação 1–6 | limites não são sandbox |
| Confusão de escopo | vender invariância como segurança | avisos, status e limitações | depende do operador |
| DoS local | escolher `n=6` e consumir CPU | limite superior 6 | processo ainda pode ser pesado |
| Compromisso do host | script malicioso | não há executor de payload nesta versão | não usar como sandbox |

## Fora do escopo

Não são tratados: confidencialidade, autenticação, gestão de chaves, steganalysis, JPEG, impressão, rotação de imagem, escape de processo, isolamento de container/VM, API, RBAC, armazenamento WORM ou certificação por terceira parte.

## Regras de alegação

- Pode-se afirmar: “as invariantes enumeradas passaram para o conjunto testado”.
- Não se pode afirmar: “a cifra é segura”, “é invisível”, “é resistente a ataques” ou “é certificada”.
- Toda conclusão deve apontar para comando e artefato de evidência.
