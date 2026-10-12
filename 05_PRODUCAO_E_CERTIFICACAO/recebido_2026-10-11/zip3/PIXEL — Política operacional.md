# PIXEL — Política operacional

## Permitido

- Executar `python3 -m unittest -v`.
- Executar `python3 pixel_cli.py prove --vertices 4`.
- Gerar manifesto SHA-256 de uma cópia local do projeto.
- Usar os resultados em pesquisa, desenvolvimento e demonstração técnica.

## Proibido

- Interpretar o resultado como certificação de segurança ou patenteabilidade.
- Inserir segredos, dados pessoais ou arquivos de terceiros no protótipo.
- Expor a CLI em uma porta pública sem uma camada de autenticação e limites.
- Usar o manifesto local como prova de origem sem assinatura e cadeia de custódia.

## Controle de mudança

Cada versão deve registrar: data, versão, commit ou hash do pacote, comandos, ambiente Python e resultado. Uma falha em qualquer teste torna a evidência inválida até investigação.
