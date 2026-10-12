"""Colete a suíte de testes do codec recuperada a partir de bytecode.

Em 2026-10-12 o fonte ``testes_codec_glifos.py`` foi removido do disco (nunca esteve no
git). O artefato compilado foi restaurado como ``testes_codec_glifos.pyc`` pelo script
``scripts/recupera_codec_pyc.py --restore``. O pytest só coleta ``*.py``, portanto este
módulo reexporta os testes restaurados para que o pytest os execute.

**Como falsear a recuperação:** qualquer ``test_*`` vermelho aqui significa que a
recuperação a partir de bytecode não reproduz o comportamento esperado e as evidências
relacionadas devem ser revogadas.  A lista histórica de nodeids está em
``.pytest_cache/v/cache/nodeids``.
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
if str(AQUI) not in sys.path:
    sys.path.insert(0, str(AQUI))

import testes_codec_glifos as _suite  # noqa: E402

globals().update(
    {k: v for k, v in vars(_suite).items() if k.startswith("test_") and callable(v)}
)
