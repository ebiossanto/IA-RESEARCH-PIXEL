# Plano de pendências até um produto de produção

**Versão:** 0.1 · **Data:** 2026-10-12 · **Critério de fechamento:** cada item só fecha
com **comando + evidência** (JSON/log versionado), nunca com afirmação textual.

> Ordenado por impacto × esforço. O "origem" aponta o achado que gerou a pendência —
> todos reproduzíveis pelos scripts em `scripts/`.

| ID | Pendência | Origem (acho) | Critério de aceitação (falseável) | Esforço | Status |
|---|---|---|---|---|---|
| **P-01** | Corrigir rotação ≥ 1° | `evidencias/ensaio_rotacao_glifos_2026-10-12.json` (C-03, saneamento θ=0 válido) | `scripts/ensaio_rotacao_glifos.py` sai com 0 em todos os ângulos ≤ 15° | Alto | 🔴 aberto |
| **P-02** | Tratar `MemoryError` na decodificação (11,3 GiB) | `matriz_canais_foco` → `ruido_sigma0.06` (11,3 GiB), `impressao_*` (1,25 GiB), A-05 (D-05) | decodificar nunca aloca acima de X MB: corte de caixa na segmentação + teste de regressão | Médio | 🔴 aberto |
| **P-03** | `ValueError: glifo sem tinta (M00 ≈ 0)` vira rejeição estruturada | `sal_e_pimenta_2%` (D-06) | nenhum `canal.aplicar`/`decodificar` propaga exceção crua; `decodificar` devolve `ok=False`+diagnóstico | Baixo | 🔴 aberto |
| **P-04** | Decisão sobre indistinguibilidade | A-09 **REFUTADO** (ALTO) | ou (a) errata removendo a alegação de todo o material público, ou (b) redesenho da modulação + A-09 PASS em 2 execuções independentes | Baixo/Alto | 🔴 aberto |
| **P-05** | Reescrever fontes `.py` do codec a partir do `dis` | fontes perdidos (só `.pyc`) | suíte verde com o `.py` novo **e** prova diferencial byte a byte contra o `.pyc` em 3 entradas fixas | Alto | 🟡 método pronto (`RECUPERACAO_E_RECONSTRUCAO_DAS_FONTES_PERDIDAS.md`) |
| **P-06** | Reescrever o teste perdido | `test_canonicizacao_reduz_rotacao_a_mesmo_phi` ausente do `.pyc` | teste novo presente na suíte e **verde** (hoje ele falhava em 03/10) | Baixo | 🔴 aberto |
| **P-07** | Ensaio de impressão **real** (impressora + scanner) | canais `impressao_*_sim` são simulação | ≥ 30 páginas × 2 impressoras × 2 resoluções com ≥ 95% de mensagens corretas | Alto | 🔴 aberto |
| **P-08** | Determinismo dos canais `impressao_*` | D-07: `n_glifos` variou 6 → 7 entre execuções idênticas | mesma seed ⇒ mesmo JSON byte a byte em 2 execuções | Baixo | 🔴 aberto |
| **P-09** | Limite de capacidade **antes** da rasterização | A-10 REFUTADO (BAIXO) | `codificar` acusa excesso antes da 1ª rasterização; teste de regressão no limite | Baixo | 🔴 aberto |
| **P-10** | Corpus pré-registrado com hash assinado | Gate 0 do `CRITERIOS_FORMAIS_DE_CERTIFICACAO.md` | manifesto de corpus assinado **antes** da execução dos ensaios de canal | Baixo | 🔴 aberto |
| **P-11** | Revisão criptográfica **independente** | Gate 0; `REVISAO_CRIPTOGRAFICA_E_SEGURANCA.md` §7 | relatório de terceiro com nome, escopo, data e reteste dos achados | Alto | 🔴 aberto |
| **P-12** | Fechar as 3 erratas da teoria da "dissipação de informação" | `verifica_teoria_estrutural.py` (exit 1) | script sai com 0 após correção dos `.md` (ou errata publicada) | Baixo | 🔴 aberto |
| **P-13** | Reexecutar a matriz histórica completa | `experimentos_2026-10-12.json` (14 canais, 5 corretos) vs `matriz_canais_foco` (8 canais, 1 correto) — divergência no `impressao_laser_sim` (512 vs 7 glifos) | um único script reproduz ambos os resultados, ou a divergência é explicada e documentada | Médio | 🔴 aberto |
| **P-14** | Commitar e versionar as evidências de 12/10 | `git status` (tudo untracked) | `git log` contém scripts + evidências + docs; `cadeia_custodia.py verificar --tudo` = 0 após o commit | Baixo | 🟢 **concluído 12/10** (commit na branch `dev`, árvore limpa; selo `manifesto_0002` regerado após a suíte final) |
| **P-15** | Rotação de página sem estouro de memória | C-01: `rotacao_5graus` ⇒ 1,01 GiB; ≥10° ⇒ 2,1–3,1 GB (`diagnostico_rotacao_pagina`) | rotação de 5° da página inteira com pico < 256 MB e reproduzindo `canal.rotacao` (delta ≤ 1/255) | Médio | 🔴 aberto |
| **P-16** | Hashes estáveis entre clones (autocrlf × cadeia) | `core.autocrlf=true` reescreveria LF→CRLF e invalidaria os SHA-256 assinados após um clone | `.gitattributes` com `* -text` + `verificar --tudo` = 0 após clone | Baixo | 🟢 **concluído 12/10** (`.gitattributes` aplicado; restam apenas o teste pós-clone) |
| **P-17** | Logs com nome único por execução | Dois jobs legados sobrescreveram `execucoes/auditoria_codec_2026-10-12.log` (2ª vez detectada pela cadeia: `verificar --tudo` = exit 1 + restauração por `git checkout`) | runner que grava `execucoes/<script>_<carimbo>.log` (ou `--data` obrigatório); reexecutar auditoria e limpar jobs antigos **nunca** mais altera log assinado | Baixo | 🔴 aberto |

## Ordem de execução sugerida

1. ~~**P-14** (versionar o que já existe)~~ — concluído 12/10.
2. **P-17, P-03, P-09, P-12, P-08** (baixo esforço, fecham achados abertos).
3. **P-04** (decisão de produto sobre indistinguibilidade — bloqueia qualquer texto externo).
4. **P-02** (memória) e **P-13** (evidência de canal coerente).
5. **P-01** (rotação — maior déficit funcional).
6. **P-05, P-06** (fonte legível + teste perdido) — pré-requisito de auditoria externa.
7. **P-07, P-10, P-11** (impressão real + corpus + revisor) — só fazem sentido juntos.

## Regra de ouro

Nenhum item fecha com "funcionou na minha máquina". Fecha com: comando exato, saída
(junit/JSON), hash do artefato e — para P-11 — assinatura de terceiro.
