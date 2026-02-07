# services/__init__.py
from services.anime_service import cadastrar_anime, listar_animes, excluir_anime

__all__ = ["cadastrar_anime", "listar_animes", "excluir_anime"]
