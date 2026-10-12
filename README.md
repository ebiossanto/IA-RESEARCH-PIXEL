# PIXEL

![RIC tests](https://github.com/ebiossanto/PIXEL/actions/workflows/ric-tests.yml/badge.svg)

> **Esteganografia em Glifos / Cifra Topológica** — introduzir uma mensagem dentro da própria
> mensagem usando os pixels dos caracteres e outras características do texto (geometria Bézier,
> grafos de adjacência, homologia persistente).

**Repositório privado** — autor da ideia: *Euzebio Soares Dos Santos*.

📄 **Índice completo do projeto: [`LEIA-ME.md`](LEIA-ME.md)** — visão geral, status de cada
documento, ordem de leitura, o que foi apagado e o próximo passo concreto.

## Estrutura (início → meio → fim)

| Pasta | Conteúdo |
|---|---|
| [`01_INICIO_Origem/`](01_INICIO_Origem/) | A ideia original e as primeiras versões |
| [`02_DESENVOLVIMENTO/`](02_DESENVOLVIMENTO/) | Frentes **A** (ΔH-KEM), **B** (Glifos/Bézier), **C** (Alçapão/RIC) + código Python + material bruto |
| [`03_PROVAS_e_RESULTADOS/`](03_PROVAS_e_RESULTADOS/) | Síntese rigorosa com provas e errata; resultados experimentais vigentes; recuperação dos materiais de 12/10 + `execucoes/` |
| [`04_PLANO_ATE_A_CONCLUSAO/`](04_PLANO_ATE_A_CONCLUSAO/) | Plano de continuidade, dicas de desenvolvimento e próximos passos |
| [`05_PRODUCAO_E_CERTIFICACAO/`](05_PRODUCAO_E_CERTIFICACAO/) | Critérios formais de certificação, lacunas produção × verificação, revisão criptográfica, material recebido 11/10 |
| [`scripts/`](scripts/) + [`evidencias/`](evidencias/) + [`tests/`](tests/) | Verificação executável: recuperação do codec, auditoria A-01…A-13, ensaios de canal, cadeia de custódia (Ed25519) |
| [`dissipação de informação/`](dissipação%20de%20informação/) | Linha de pesquisa separada (Teoria da Dimensão Estrutural) com erratas geradas por script |

## Executar o código

```powershell
# Python 3.12 + numpy + Pillow (+ matplotlib)
cd 02_DESENVOLVIMENTO\C_Alcapao_RIC\ric
python main.py -n 5 -q 8 --seed 42     # experimento com grafos
python run_image_test.py               # experimento com imagens (lento)

cd ..\..\B_Glifos
python prototipo_centroides_bezier.py  # evidência do centroide subpixel
```

## Desenvolvimento

- **`main`** — estado revisado do trabalho (documentos + provas).
- **`dev`** — linha de desenvolvimento: novos experimentos, código e correções entram aqui e
  são mesclados em `main` quando consolidados.
- **CI (GitHub Actions)** — a cada *push* roda em `ubuntu-latest` com Python 3.11 e 3.12:
  sintaxe de todos os módulos → **26 testes do núcleo** → relatório completo do RIC →
  protótipo Bézier.

```powershell
cd 02_DESENVOLVIMENTO\C_Alcapao_RIC\ric
pip install -r requirements.txt
python run_tests.py        # suíte de testes (stdlib, ~2 s)
python main.py -n 4 -q 8 --seed 42
```

Os testes cobrem invariantes matemáticas verificadas para **todos** os 64 grafos em 4 vértices:
fórmula de Euler `β₁ = |E| − |V| + β₀`, teorema de órbita-estabilizador `|Orb|·|Stab| = |G|`,
invariância da assinatura topológica sob permutação, métrica de distância de incidência e a
garantia de correção de 1 erro (`d_min = 3 ⇒ t = 1`).

## Verificação executável (12/10/2026)

```powershell
# venv local: Python 3.12.10 (numpy, Pillow, cryptography, pytest)
.venv\Scripts\python.exe scripts\recupera_codec_pyc.py --check          # 9 .pyc validados
.venv\Scripts\python.exe -m pytest "02_DESENVOLVIMENTO\B_Glifos\test_recuperado_pytest.py" -v -rs
$env:PIXEL_RIGOR="1"; .venv\Scripts\python.exe -m pytest "02_DESENVOLVIMENTO\B_Glifos\test_recuperado_pytest.py"   # 23 passed
.venv\Scripts\python.exe scripts\auditoria_codec.py                      # A-01…A-13 → evidencias/
.venv\Scripts\python.exe scripts\ensaio_rotacao_glifos.py                # exit 1 = rotação REFUTADA
.venv\Scripts\python.exe -m pytest tests/ -v                             # 9 testes da cadeia
.venv\Scripts\python.exe scripts\cadeia_custodia.py verificar --tudo
```

Resultados de 12/10 (evidências em `evidencias/` e `03_PROVAS_e_RESULTADOS/execucoes/`):

- codec recuperado **só de `.pyc`** (fontes perdidos) → suíte verde `20+3` / `23` com `PIXEL_RIGOR=1`;
- **suíte final combinada (codec + cadeia): 29 passed, 3 skipped**, exit 0;
- **rotação refutada**: θ=0 decodifica, 1° (global ou por-glifo) já recusa o bloco Reed-Solomon;
- **indistinguibilidade refutada** por estatística trivial de massa de tinta (A-09);
- **auditoria A-01…A-13**: 11 PASS, 0 FAIL, 2 REFUTADOS (A-09 ALTO, A-10 BAIXO) — exit 1;
- **matriz de canais focada**: 8 canais, **1 correto** (só PNG sem perda); controle verde, exit 0;
- cadeia de custódia: manifesto SHA-256 encadeado + Ed25519, 9 testes (5 falsificações + 2 regressões);

## Aviso

Construção **experimental, não auditada — não indicada para produção**.
Consulte [`03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md`](03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md)
antes de alegar qualquer propriedade de segurança.

**Não alegar hoje** (ver [`05_PRODUCAO_E_CERTIFICACAO/CRITERIOS_FORMAIS_DE_CERTIFICACAO.md`](05_PRODUCAO_E_CERTIFICACAO/CRITERIOS_FORMAIS_DE_CERTIFICACAO.md)):
robustez a rotação/impressão/JPEG, indistinguibilidade esteganográfica, certificação
de terceira parte. Os fontes do codec existem apenas como bytecode recuperado (`.pyc`):
executável, mas **não auditável linha a linha**.
