# PIXEL — Estado verificável do projeto

**Data da revisão:** 2026-10-11  
**Versão do pacote executável:** 0.1.0  
**Decisão:** **pronto para desenvolvimento / demonstração técnica**, **não pronto para produção**.

## Baseline

A pasta compartilhada continha apenas `README.md`, `LEIA-ME.md` e `.gitignore`. Os 42 artefatos mencionados no índice e o repositório GitHub indicado não puderam ser recuperados automaticamente porque o repositório exige autenticação. Portanto, esta entrega não afirma ter executado o código histórico.

## Matriz de componentes

| Componente | Estado | Evidência | Risco residual |
|---|---|---|---|
| CLI de provas RIC | implementado | `pixel_cli.py`, `test_pixel_cli.py` | cobre somente o modelo enumerativo |
| Enumeração de grafos | implementado | `prove_ric(4)` verifica 64 grafos | não modela imagens reais |
| Invariante de Euler | implementado e testado | `evidence/ric-proof.json` | prova matemática local, não segurança |
| Invariância sob renomeação | implementado e testado | `evidence/ric-proof.json` | assinatura não é código criptográfico |
| Manifesto SHA-256 | implementado | `pixel_cli.py manifest` | manifesto local pode ser substituído junto com os arquivos |
| Codificador/decodificador de glifos | ausente | nenhum fonte recuperado | não há canal de imagem executável |
| Criptografia/KEM/AEAD | ausente | não incluído nesta entrega | não alegar confidencialidade |
| RIC em imagens | ausente | somente documentação histórica no índice | rotação e ruído permanecem não resolvidos |
| API, UI, autenticação | ausente | nenhum serviço presente | não expor em rede |
| CI remoto | não verificado | badge no README, workflow ausente localmente | resultados remotos não foram reproduzidos |

## Critério de pronto

O pacote passa nos testes locais documentados e é adequado para desenvolvimento, aula, auditoria exploratória e geração de evidência reproduzível. Não deve ser chamado de certificado de segurança, produto criptográfico ou sistema de esteganografia robusto.
