# persistence/__init__.py
from persistence.file_handler import (
    ler_ultimo_codigo,
    salvar_proximo_codigo,
    ler_animes,
    salvar_animes,
)

__all__ = [
    "ler_ultimo_codigo",
    "salvar_proximo_codigo",
    "ler_animes",
    "salvar_animes",
]
