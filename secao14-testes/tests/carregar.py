"""Importa exercícios cujos nomes começam com número."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import ModuleType

RAIZ = Path(__file__).resolve().parents[2]


def carregar(caminho: str) -> ModuleType:
    """Importa um arquivo .py a partir da raiz do repositório."""
    arquivo = RAIZ / caminho
    spec = spec_from_file_location(arquivo.stem, arquivo)
    if spec is None or spec.loader is None:
        raise ImportError(caminho)
    modulo = module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo
