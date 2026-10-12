# PIXEL — Arquitetura da entrega 0.1

```text
operador
   |
   v
pixel_cli.py  --->  prove_ric(n)  --->  JSON de evidência
   |
   +----------->  make_manifest(root) ---> MANIFEST.json

unittest ---> invariantes matemáticas ---> status PASS/FAIL
```

## Princípios

1. **Determinismo:** a prova não depende de rede, relógio ou aleatoriedade.
2. **Escopo mínimo:** somente grafos simples e enumeração limitada.
3. **Fail-fast:** tamanhos fora do intervalo são rejeitados.
4. **Evidência explícita:** o JSON registra quantidade de casos, fórmulas e limitações.
5. **Separação entre prova e alegação:** passar o teste não produz certificação de segurança.

## Fronteira de confiança

O operador precisa confiar no interpretador Python, no sistema de arquivos e no código executado. O manifesto ajuda a comparar cópias, mas não substitui assinatura digital, revisão por pares ou armazenamento imutável.

## Evolução obrigatória antes de qualquer produto de imagem

Adicionar codec de glifos isolado, corpus versionado, testes de ruído/rotação/compressão, análise estatística, revisão criptográfica e assinatura externa das evidências. Não ativar uma API antes desses itens.
