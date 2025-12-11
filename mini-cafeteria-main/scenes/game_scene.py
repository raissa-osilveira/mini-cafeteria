from PPlay.gameimage import GameImage
from entities.atendente import Atendente
from entities.cliente import Cliente

import time

def game_scene(janela, pontuacao_total=0, fase_atual=1):
    # meta das fases
    metas_fase = {1: 50, 2: 100, 3: 200}

    # parâmetros por fase
    tempo_total = 70
    tempo_inicial = time.time()
    limite_clientes = 2
    intervalo_clientes = 3  # segundos entre clientes

    # qtd de itens por fase
    if fase_atual == 1:
        max_itens_pedido = 1
    elif fase_atual == 2:
        max_itens_pedido = 2
    else:
        max_itens_pedido = 3

    fundo = GameImage("assets/fundo.png")
    teclado = janela.get_keyboard()
    atendente = Atendente(janela.width / 2, janela.height / 2)
    atendente.tipo = "none"

    # objetos do cenário
    balcao = GameImage("assets/balcao.png")
    balcao.x, balcao.y = 100, 460
    balcao.tipo = "balcao"

    maquina_agua = GameImage("assets/maquina_agua.png")
    maquina_agua.x, maquina_agua.y = 600, 100
    maquina_agua.tipo = "agua"

    maquina_refrigerante = GameImage("assets/maquina_refrigerante.png")
    maquina_refrigerante.x, maquina_refrigerante.y = 480, 100
    maquina_refrigerante.tipo = "refri"

    maquina_suco = GameImage("assets/maquina_suco.png")
    maquina_suco.x, maquina_suco.y = 360, 100
    maquina_suco.tipo = "suco"

    display_donuts = GameImage("assets/display_donuts.png")
    display_donuts.x, display_donuts.y = 200, 100
    display_donuts.tipo = "donuts"

    mesa_bolo = GameImage("assets/mesa_bolo.png")
    mesa_bolo.x, mesa_bolo.y = 800, 350
    mesa_bolo.tipo = "bolo"

    money = GameImage("assets/money.png")
    money.x, money.y = 700, 25

    lixeira = GameImage("assets/lixeira.png")
    lixeira.x, lixeira.y = 600, 650
    lixeira.tipo = "lixeira"

    planta = GameImage("assets/planta.png")
    planta.x, planta.y = 5, 300

    luminaria = GameImage("assets/luminaria.png")
    luminaria.x, luminaria.y = 5, 100


    objetos = [balcao, maquina_agua, maquina_refrigerante, maquina_suco, display_donuts, mesa_bolo, money, lixeira, planta, luminaria]



    # clientes
    clientes = []
    tempo_ultimo_cliente = 0
    pos_fila = [(5, 620), (5, 500)]
    pos_entrada = (0, 450)

    # --- CRIA APENAS O PRIMEIRO CLIENTE NO INÍCIO ---
    destino = pos_fila[0]
    primeiro = Cliente(pos_entrada[0], pos_entrada[1], destino[0], destino[1], max_itens_pedido)
    clientes.append(primeiro)

    while True:
        dt = janela.delta_time()

        # --- ESC → VOLTAR PARA O MENU ---
        if teclado.key_pressed("ESC"):
            # consome a tecla para não acionar nada no menu depois
            while teclado.key_pressed("ESC"):
                janela.update()
            return "menu"

        tempo_restante = tempo_total - (time.time() - tempo_inicial)

        # --- FIM DA FASE ---
        if tempo_restante <= 0:
            if pontuacao_total >= metas_fase[fase_atual]:
                print(f"Meta da fase {fase_atual} atingida! Indo para a próxima...")
                if fase_atual < len(metas_fase):
                    proxima_fase = fase_atual + 1

                    # --- Tela de transição entre fases ---
                    while True:
                        fundo.draw()
                        janela.draw_text(f"Fase {fase_atual} concluída!", 250, 250, size=36, color=(255, 255, 255),
                                         bold=True)
                        janela.draw_text(f"Pontuação: R$ {pontuacao_total:.2f}", 280, 310, size=28, color=(255, 255, 0),
                                         bold=True)
                        janela.draw_text("Pressione ESPAÇO para continuar", 210, 380, size=26, color=(255, 255, 255))
                        janela.update()

                        if teclado.key_pressed("space"):
                            # passa para a próxima fase
                            return game_scene(janela, pontuacao_total, proxima_fase)

                else:

                    while True:
                        fundo.draw()
                        janela.draw_text("Parabéns! Você completou todas as fases!", 120, 280, size=32,
                                         color=(255, 255, 0), bold=True)
                        janela.draw_text(f"Pontuação final: R$ {pontuacao_total:.2f}", 220, 340, size=28,
                                         color=(255, 255, 255))
                        janela.draw_text("Pressione ESPAÇO para sair", 260, 400, size=24, color=(255, 255, 255))
                        janela.update()
                        if teclado.key_pressed("space"):
                            return pontuacao_total
            else:
                while True:
                    fundo.draw()
                    janela.draw_text("💀 Fim de jogo!", 330, 250, size=40, color=(255, 0, 0), bold=True)
                    janela.draw_text(f"Você fez R$ {pontuacao_total:.2f}", 270, 320, size=30, color=(255, 255, 255))
                    janela.draw_text(f"Meta era R$ {metas_fase[fase_atual]:.2f}", 260, 370, size=26,
                                     color=(255, 255, 255))
                    janela.draw_text("Pressione ESPAÇO para reiniciar", 200, 430, size=24, color=(255, 255, 255))
                    janela.update()
                    if teclado.key_pressed("space"):
                        return None
        # cenário
        fundo.draw()
        for obj in objetos:
            obj.draw()

        # atendente
        atendente.update(teclado, dt, objetos, clientes)
        atendente.draw()

        # atualiza clientes (movimento, desenho)
        for c in clientes:
            c.update(dt)
            c.draw()

        # processa resultado da última tentativa de entrega (somente penalidade)
        if hasattr(atendente, "item_entregue") and atendente.item_entregue is not None:
            if atendente.item_entregue == "errado":
                pontuacao_total -= 5
                print(f"❌ Item errado! -5 reais. Total: R${pontuacao_total:.2f}")

            # limpa a flag após processar
            atendente.item_entregue = None

        # verifica saidas
        clientes_sairam = [c for c in clientes if getattr(c, "saiu", False)]
        if clientes_sairam:
            for c in clientes_sairam:
                # adiciona pontuação por cliente satisfeito
                if not hasattr(c, "pontuacao_registrada"):
                    c.pontuacao_registrada = True
                    pontuacao_total += c.valor_total
                    print(f"💰 Cliente satisfeito! +R${c.valor_total:.2f}  Total: R${pontuacao_total:.2f}")

                if c in clientes:
                    clientes.remove(c)

            # se ainda existir cliente (era o 2º), manda ele pra primeira posição
            if len(clientes) >= 1:
                cliente_frente = clientes[0]
                cliente_frente.destino = pos_fila[0]
                cliente_frente.chegou = False  # força movimentação até a nova posição

            # marca o tempo de saída — o próximo cliente só virá após o intervalo
            tempo_ultimo_cliente = 0

        # --- GERAR NOVO CLIENTE APÓS INTERVALO ---
        tempo_ultimo_cliente += dt
        if len(clientes) < limite_clientes and tempo_ultimo_cliente >= intervalo_clientes:
            # Só entra se todos os clientes atuais já estiverem parados (chegaram)
            if all(c.chegou for c in clientes):
                destino = pos_fila[len(clientes)]
                novo_cliente = Cliente(pos_entrada[0], pos_entrada[1],
                                       destino[0], destino[1],
                                       max_itens_pedido)
                clientes.append(novo_cliente)
                tempo_ultimo_cliente = 0

            # aqui você pode mudar os parâmetros de acordo com a fase:
            if fase_atual == 2:
                limite_clientes = 2
                intervalo_clientes = 2
                max_itens_pedido = 2
            elif fase_atual == 3:
                limite_clientes = 2
                intervalo_clientes = 1
                max_itens_pedido = 3
        # HUD
        minutos = int(tempo_restante // 60)
        segundos = int(tempo_restante % 60)
        janela.draw_text(f"Fase {fase_atual}", 350, 20, size=28, color=(255, 255, 255), bold=True)
        texto_tempo = f"{minutos:02d}:{segundos:02d}"
        janela.draw_text(texto_tempo, 100, 20, size=32, color=(255, 255, 255), bold=True)
        janela.draw_text(f"R$ {pontuacao_total:.2f}", 750, 48, size=36, color=(0, 0, 0), bold=True)

        janela.update()
