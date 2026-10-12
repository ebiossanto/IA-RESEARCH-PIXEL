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
| [`03_PROVAS_e_RESULTADOS/`](03_PROVAS_e_RESULTADOS/) | Síntese rigorosa com provas e errata; resultados experimentais vigentes |
| [`04_PLANO_ATE_A_CONCLUSAO/`](04_PLANO_ATE_A_CONCLUSAO/) | Plano de continuidade, dicas de desenvolvimento e próximos passos |

## Executar o código

### Entrega executável atual

Esta cópia de trabalho contém uma CLI independente, sem dependências externas, para reproduzir
as invariantes enumerativas do protótipo RIC e gerar um manifesto SHA-256 dos artefatos:

```bash
python3 -m unittest -v
python3 pixel_cli.py prove --vertices 4
python3 pixel_cli.py manifest --root . --output evidence/MANIFEST.json
```

Consulte [`DELIVERY.md`](DELIVERY.md), [`PROJECT_STATUS.md`](PROJECT_STATUS.md) e
[`CERTIFICATION_EVIDENCE.md`](CERTIFICATION_EVIDENCE.md). Esta entrega é adequada para
desenvolvimento e demonstração técnica; **não é uma certificação de segurança nem um produto
pronto para produção**.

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

## Aviso

Construção **experimental, não auditada — não indicada para produção**.
Consulte [`03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md`](03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md)
antes de alegar qualquer propriedade de segurança.
