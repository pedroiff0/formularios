# Animações (Manim)

Animações das deduções dos formulários, em Manim Community Edition.

| Arquivo | Conteúdo | Cenas |
|---|---|---|
| `fisicaii/mha_amortecido.py` | Movimento Harmônico Amortecido | `Modelo`, `Deducao`, `Visualizacao`, `Regimes` |

## Setup

O ManimPango não publica wheel para Linux e compila a partir do código-fonte. Por isso precisa dos headers do sistema:

```bash
sudo apt-get install pkg-config libpango1.0-dev libcairo2-dev   # + ffmpeg e LaTeX (já instalados)
make anim-setup                                                 # cria .venv com manim
```

## Render

```bash
make anim-mha          # rascunho 480p15
make anim-mha Q=h      # final 1080p60
```

Cada cena é renderizada separadamente e depois concatenada em `fisicaii/mha_amortecido.mp4`, que fica fora do git.
