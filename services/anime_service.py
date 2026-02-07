# services/anime_service.py - Regras de negócio do catálogo de animes

from models.anime import Anime
from persistence.file_handler import (
    ler_ultimo_codigo,
    salvar_proximo_codigo,
    ler_animes,
    salvar_animes,
)


def cadastrar_anime(titulo: str, estudio: str, ano: int, genero: str) -> Anime:
    """
    Cadastra um novo anime com código gerado automaticamente.
    Retorna o anime cadastrado.
    """
    ultimo_cod = ler_ultimo_codigo()
    novo_cod = ultimo_cod + 1

    anime = Anime(
        cod=novo_cod,
        titulo=titulo,
        estudio=estudio,
        ano=ano,
        genero=genero,
    )

    animes = ler_animes()
    animes.append(anime)
    salvar_animes(animes)
    salvar_proximo_codigo(novo_cod)

    return anime


def listar_animes() -> list[Anime]:
    """Retorna todos os animes cadastrados."""
    return ler_animes()


def excluir_anime(cod: int) -> tuple[bool, str]:
    """
    Exclui um anime pelo código.
    Retorna (True, mensagem) em caso de sucesso ou (False, mensagem) em caso de erro.
    """
    animes = ler_animes()

    for i, anime in enumerate(animes):
        if anime.cod == cod:
            animes.pop(i)
            salvar_animes(animes)
            return True, f"Anime com código {cod} excluído com sucesso."

    return False, f"Anime com código {cod} não encontrado."
