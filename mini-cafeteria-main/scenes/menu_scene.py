from PPlay.gameimage import GameImage

def menu_scene(janela):
    teclado = janela.get_keyboard()
    mouse = janela.get_mouse()

    # Carregar logo
    logo = GameImage("assets/logo.png")
    logo.x = (janela.width - logo.width) / 2
    logo.y = 100

    # Carregar botão iniciar
    botao_iniciar = GameImage("assets/botao_iniciar.png")
    botao_iniciar.x = (janela.width - botao_iniciar.width) / 2
    botao_iniciar.y = logo.y + logo.height + 40

    # novo botão
    botao_ranking = GameImage("assets/botao_ranking.png")  # CRIE ESSA IMAGEM
    botao_ranking.x = (janela.width - botao_ranking.width) / 2
    botao_ranking.y = botao_iniciar.y + botao_iniciar.height + 20

    while True:
        janela.set_background_color((244, 193, 128))  # fundo "café"

        # Desenhar logo e botão
        logo.draw()
        botao_iniciar.draw()
        botao_ranking.draw()

        # Verificar clique no botão
        if (mouse.is_over_object(botao_iniciar) and mouse.is_button_pressed(1)):
            return "game"   # inicia o jogo

        if (mouse.is_over_object(botao_ranking) and mouse.is_button_pressed(1)):
            return "ranking"   # abre o ranking (10 maiores pontuaçoes)

        # Verificar tecla ESC para sair
        if teclado.key_pressed("ESC"):
            return "quit"

        janela.update()
