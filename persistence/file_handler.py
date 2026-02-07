# persistence/file_handler.py - Controle de leitura e escrita em arquivos de texto

import os
from models.anime import Anime

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
ARQUIVO_CODIGO = os.path.join(DATA_DIR, "ultimo_codigo.txt")
ARQUIVO_ANIMES = os.path.join(DATA_DIR, "animes.txt")
ENCODING = "utf-8"


def _garantir_data_dir():
    """Garante que o diretório data existe."""
    os.makedirs(DATA_DIR, exist_ok=True)


def ler_ultimo_codigo() -> int:
    """
    Lê o último código utilizado do arquivo.
    Retorna 0 se o arquivo não existir ou estiver vazio.
    """
    _garantir_data_dir()
    try:
        with open(ARQUIVO_CODIGO, "r", encoding=ENCODING) as f:
            conteudo = f.read().strip()
            return int(conteudo) if conteudo else 0
    except FileNotFoundError:
        return 0
    except ValueError:
        return 0


def salvar_proximo_codigo(cod: int) -> None:
    """Salva o próximo código a ser utilizado no arquivo."""
    _garantir_data_dir()
    with open(ARQUIVO_CODIGO, "w", encoding=ENCODING) as f:
        f.write(str(cod))


def ler_animes() -> list[Anime]:
    """
    Lê todos os animes do arquivo.
    Retorna lista vazia se o arquivo não existir ou estiver vazio.
    """
    _garantir_data_dir()
    animes = []
    try:
        with open(ARQUIVO_ANIMES, "r", encoding=ENCODING) as f:
            for linha in f:
                linha = linha.strip()
                if linha:
                    animes.append(Anime.deserializar(linha))
    except FileNotFoundError:
        pass
    return animes


def salvar_animes(animes: list[Anime]) -> None:
    """Salva a lista de animes no arquivo."""
    _garantir_data_dir()
    with open(ARQUIVO_ANIMES, "w", encoding=ENCODING) as f:
        for anime in animes:
            f.write(anime.serializar() + "\n")
