from core.window_manager import create_window
from scenes.menu_scene import menu_scene
from scenes.game_scene import game_scene
from scenes.ranking_scene import ranking_scene
from scenes.input_nome_scene import input_nome_scene


def main():
    janela = create_window()

    while True:
        # primeiro mostra o menu e espera a escolha
        escolha = menu_scene(janela)

        if escolha == "game":
            # pede o nome ANTES do jogo começar
            nome_jogador = input_nome_scene(janela)

            # roda o jogo normalmente
            pontuacao = game_scene(janela)

            # salva no ranking
            if isinstance(pontuacao, (int, float)):
                from scenes.ranking_utils import salvar_pontuacao
                salvar_pontuacao(nome_jogador, pontuacao)

        elif escolha == "ranking":
            escolha = ranking_scene(janela)
            continue

        elif escolha == "menu":
            continue

        elif escolha == "quit":
            break

        else:
            continue

if __name__ == "__main__":
    main()
