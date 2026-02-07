# models/anime.py - Entidade Anime do catálogo


class Anime:
    """Entidade Anime com atributos: cod, titulo, estudio, ano, genero."""

    SEPARADOR = "|"

    def __init__(self, cod: int, titulo: str, estudio: str, ano: int, genero: str):
        self.cod = cod
        self.titulo = titulo
        self.estudio = estudio
        self.ano = ano
        self.genero = genero

    def serializar(self) -> str:
        """Serializa o anime em formato de texto para persistência."""
        return f"{self.cod}{Anime.SEPARADOR}{self.titulo}{Anime.SEPARADOR}{self.estudio}{Anime.SEPARADOR}{self.ano}{Anime.SEPARADOR}{self.genero}"

    @classmethod
    def deserializar(cls, linha: str) -> "Anime":
        """Deserializa uma linha de texto em um objeto Anime."""
        partes = linha.strip().split(Anime.SEPARADOR)
        if len(partes) != 5:
            raise ValueError(f"Linha inválida: {linha}")
        cod = int(partes[0])
        titulo = partes[1]
        estudio = partes[2]
        ano = int(partes[3])
        genero = partes[4]
        return cls(cod=cod, titulo=titulo, estudio=estudio, ano=ano, genero=genero)
