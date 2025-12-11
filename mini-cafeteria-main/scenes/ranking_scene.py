from PPlay.gameimage import GameImage
from scenes.ranking_utils import carregar_ranking

def ranking_scene(janela):
    teclado = janela.get_keyboard()

    try:
        fundo = GameImage("assets/fundo.png")
    except:
        fundo = None

    ranking = carregar_ranking()

    while True:
        if fundo:
            fundo.draw()
        else:
            janela.set_background_color((200, 200, 200))

        janela.draw_text("TOP 10 RANKING", 280, 80, size=36, color=(255, 255, 0), bold=True)

        y = 150
        if ranking:
            for i, (nome, pts) in enumerate(ranking):
                janela.draw_text(f"{i+1}. {nome} — R$ {pts:.2f}", 250, y, size=28, color=(255, 255, 255))
                y += 40
        else:
            janela.draw_text("Nenhum registro ainda!", 300, 200, size=28, color=(255, 255, 255))

        janela.draw_text("Pressione ESC para voltar ao menu", 240, 650, size=22, color=(255, 255, 255))

        if teclado.key_pressed("ESC"):
            while teclado.key_pressed("ESC"):
                    janela.update()
            return "menu"

        janela.update()
