# PIXEL — Operação e reprodução

## Requisitos

- Python 3.11 ou superior.
- Nenhuma dependência externa.

## Execução rápida

```bash
cd /caminho/para/PIXEL
python3 -m unittest -v
python3 pixel_cli.py prove --vertices 4 | tee evidence/ric-proof.json
python3 pixel_cli.py manifest --root . --output evidence/MANIFEST.json
```

## Resultado esperado

- 3 testes aprovados.
- 64 grafos verificados para `n=4`.
- Invariantes `euler_beta1` e `signature_invariant_under_relabeling` com `PASS`.
- Manifesto contendo hashes SHA-256 dos arquivos.

## Diagnóstico

- `ModuleNotFoundError`: execute os comandos a partir da raiz do projeto.
- Falha em `euler_beta1`: interrompa a entrega; houve regressão matemática.
- Falha no manifesto: regenere-o depois de concluir todas as alterações.

## Reprodutibilidade

O relatório é determinístico para a mesma versão do código. O manifesto deve ser gerado por último, pois sua própria saída é excluída da lista de arquivos para evitar circularidade.
