# PIXEL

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

```powershell
# Python 3.12 + numpy + Pillow (+ matplotlib)
cd 02_DESENVOLVIMENTO\C_Alcapao_RIC\ric
python main.py -n 5 -q 8 --seed 42     # experimento com grafos
python run_image_test.py               # experimento com imagens (lento)

cd ..\..\B_Glifos
python prototipo_centroides_bezier.py  # evidência do centroide subpixel
```

## Aviso

Construção **experimental, não auditada — não indicada para produção**.
Consulte [`03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md`](03_PROVAS_e_RESULTADOS/Sintese_Rigorosa_e_Provas.md)
antes de alegar qualquer propriedade de segurança.
