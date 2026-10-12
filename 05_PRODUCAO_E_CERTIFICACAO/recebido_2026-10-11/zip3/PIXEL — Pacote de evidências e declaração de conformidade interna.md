# PIXEL — Pacote de evidências e declaração de conformidade interna

## Identificação

- Produto: `pixel-ric-evidence`
- Versão: `0.1.0`
- Escopo: invariantes enumerativas do protótipo RIC
- Tipo: **evidência técnica interna reproduzível**
- Certificação independente: **não realizada**

## Provas executadas

| ID | Controle | Comando | Evidência | Critério |
|---|---|---|---|---|
| P-001 | fórmula de Euler | `python3 pixel_cli.py prove --vertices 4` | `evidence/ric-proof.json` | 64/64 PASS |
| P-002 | invariância sob renomeação | mesmo comando | `evidence/ric-proof.json` | 64 × 24 PASS |
| T-001 | testes automatizados | `python3 -m unittest -v` | saída do terminal | 3/3 PASS |
| I-001 | integridade de arquivos | `python3 pixel_cli.py manifest ...` | `evidence/MANIFEST.json` | hash presente por arquivo |

## Declaração

Declara-se que, no ambiente em que os comandos acima forem executados, o pacote demonstra as propriedades matemáticas enumeradas dentro do escopo definido. Esta declaração **não** é certificado de segurança, conformidade regulatória, robustez criptográfica, invisibilidade esteganográfica ou patenteabilidade.

Para uma certificação real, o próximo pacote deve incluir revisão independente, critérios normativos definidos, cadeia de custódia das evidências, assinatura digital e testes do codec de imagens contra um corpus pré-registrado.
