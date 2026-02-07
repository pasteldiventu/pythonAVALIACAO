# ui/menu.py - Interface e menus do terminal

from services.anime_service import cadastrar_anime, listar_animes, excluir_anime


def exibir_menu_principal() -> None:
    """Exibe o menu principal do sistema."""
    print("\n" + "=" * 50)
    print("     CATÁLOGO DE ANIMES - MENU PRINCIPAL")
    print("=" * 50)
    print("  1. Cadastrar anime")
    print("  2. Listar animes")
    print("  3. Excluir anime")
    print("  4. Sair")
    print("=" * 50)


def executar_cadastro() -> None:
    """Executa o fluxo de cadastro de um novo anime."""
    print("\n--- CADASTRO DE ANIME ---")

    titulo = input("Título: ").strip()
    if not titulo:
        print("Erro: O título é obrigatório.")
        return

    estudio = input("Estúdio: ").strip()
    if not estudio:
        print("Erro: O estúdio é obrigatório.")
        return

    try:
        ano = int(input("Ano de lançamento: ").strip())
    except ValueError:
        print("Erro: O ano deve ser um número.")
        return

    genero = input("Gênero: ").strip()
    if not genero:
        print("Erro: O gênero é obrigatório.")
        return

    anime = cadastrar_anime(titulo=titulo, estudio=estudio, ano=ano, genero=genero)
    print(f"\nAnime cadastrado com sucesso! Código: {anime.cod}")


def executar_listagem() -> None:
    """Executa a listagem de todos os animes."""
    print("\n--- LISTAGEM DE ANIMES ---")

    animes = listar_animes()

    if not animes:
        print("Nenhum anime cadastrado.")
        return

    for anime in animes:
        print(f"\n  Código: {anime.cod}")
        print(f"  Título: {anime.titulo}")
        print(f"  Estúdio: {anime.estudio}")
        print(f"  Ano: {anime.ano}")
        print(f"  Gênero: {anime.genero}")
        print("-" * 40)


def executar_exclusao() -> None:
    """Executa o fluxo de exclusão de um anime pelo código."""
    print("\n--- EXCLUSÃO DE ANIME ---")

    try:
        cod = int(input("Informe o código do anime a excluir: ").strip())
    except ValueError:
        print("Erro: O código deve ser um número.")
        return

    sucesso, mensagem = excluir_anime(cod)

    if sucesso:
        print(f"\n{mensagem}")
    else:
        print(f"\nErro: {mensagem}")


def executar_menu_principal() -> bool:
    """
    Executa uma iteração do menu principal.
    Retorna True para continuar, False para sair.
    """
    exibir_menu_principal()
    opcao = input("Escolha uma opção (1-4): ").strip()

    if opcao == "1":
        executar_cadastro()
    elif opcao == "2":
        executar_listagem()
    elif opcao == "3":
        executar_exclusao()
    elif opcao == "4":
        print("\nEncerrando o sistema. Até logo!")
        return False
    else:
        print("\nOpção inválida. Tente novamente.")

    return True


def iniciar() -> None:
    """Inicia o sistema e executa o loop principal do menu."""
    print("\nBem-vindo ao Catálogo de Animes!")

    while executar_menu_principal():
        input("\nPressione Enter para continuar...")
