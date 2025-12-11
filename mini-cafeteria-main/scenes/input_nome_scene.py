import pygame
import time
from PPlay.gameimage import GameImage

def _pplay_pressed_safe(teclado, key_name):
    try:
        return teclado.key_pressed(key_name)
    except Exception:
        return False

def input_nome_scene(janela):

    fundo = GameImage("assets/fundo.png")
    nome = ""
    cursor_tempo = 0.0
    delay_fallback = 0.0

    # proteção anti-duplicação
    last_char = None
    last_time = 0.0
    DUPLICATE_WINDOW = 0.18  # segundos — ajuste se quiser mais/menos sensível

    DEBUG_EVENTS = False

    if not pygame.get_init():
        pygame.init()

    try:

        try:
            pygame.key.start_text_input()
        except Exception:
            pass

        while True:
            dt = janela.delta_time()
            cursor_tempo += dt
            delay_fallback -= dt

            # desenho UI
            fundo.draw()
            janela.draw_text("Digite seu nome:", 300, 250, size=32, color=(255, 255, 0), bold=True)
            cursor = "_" if int(cursor_tempo * 2) % 2 == 0 else ""
            janela.draw_text(nome + cursor, 320, 330, size=32, color=(255, 255, 255), bold=True)
            janela.draw_text("Pressione ENTER para continuar", 230, 450, size=22, color=(255, 255, 255))

            # garantir eventos
            pygame.event.pump()
            events = pygame.event.get()

            if DEBUG_EVENTS:
                for ev in events:
                    print("EV:", ev)

            recebemos_evento = False
            recebeu_textinput = False

            for ev in events:
                # TEXTINPUT
                if ev.type == pygame.TEXTINPUT:
                    recebemos_evento = True
                    recebeu_textinput = True
                    text = getattr(ev, "text", "")
                    if text:
                        now = time.time()
                        for ch in text:
                            if len(nome) >= 12:
                                break
                            if not ch.isprintable():
                                continue
                            ch_up = ch.upper()

                            # anti-duplicação: se é o mesmo char e chegou muito rápido, ignora
                            if last_char == ch_up and (now - last_time) <= DUPLICATE_WINDOW:
                                # ignora duplicado
                                continue

                            nome += ch_up
                            last_char = ch_up
                            last_time = now
                    continue

                if ev.type == pygame.KEYDOWN and not recebeu_textinput:
                    recebemos_evento = True

                    # Backspace
                    if ev.key == pygame.K_BACKSPACE:
                        nome = nome[:-1]
                        # reset last_char to avoid backspace+repeat artifacts
                        last_char = None
                        last_time = 0.0
                        continue

                    # Enter
                    if ev.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                        if len(nome) > 0:
                            return nome
                        else:
                            continue

                    # Espaço
                    if ev.key == pygame.K_SPACE:
                        now = time.time()
                        ch_up = " "
                        if not (last_char == ch_up and (now - last_time) <= DUPLICATE_WINDOW):
                            if len(nome) < 12:
                                nome += " "
                                last_char = ch_up
                                last_time = now
                        continue

                    # Números
                    if pygame.K_0 <= ev.key <= pygame.K_9:
                        now = time.time()
                        ch_up = chr(ev.key)
                        if not (last_char == ch_up and (now - last_time) <= DUPLICATE_WINDOW):
                            if len(nome) < 12:
                                nome += ch_up
                                last_char = ch_up
                                last_time = now
                        continue

            if not recebemos_evento and not recebeu_textinput:
                teclado = janela.get_keyboard()

                # ENTER
                if _pplay_pressed_safe(teclado, "ENTER") or _pplay_pressed_safe(teclado, "RETURN"):
                    if len(nome) > 0:
                        while _pplay_pressed_safe(teclado, "ENTER") or _pplay_pressed_safe(teclado, "RETURN"):
                            janela.update()
                        return nome

                # BACKSPACE
                backspace_pressed = (
                    _pplay_pressed_safe(teclado, "BACKSPACE")
                    or _pplay_pressed_safe(teclado, "BACK")
                    or _pplay_pressed_safe(teclado, "DELETE")
                    or _pplay_pressed_safe(teclado, "DEL")
                )
                if backspace_pressed and len(nome) > 0:
                    nome = nome[:-1]
                    last_char = None
                    last_time = 0.0

                # Letras A-Z
                if delay_fallback <= 0:
                    for letra in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                        if _pplay_pressed_safe(teclado, letra):
                            if len(nome) < 12:
                                now = time.time()
                                ch_up = letra
                                if not (last_char == ch_up and (now - last_time) <= DUPLICATE_WINDOW):
                                    nome += ch_up
                                    last_char = ch_up
                                    last_time = now
                                delay_fallback = 0.12
                            break

                if _pplay_pressed_safe(teclado, "SPACE") and len(nome) < 12 and delay_fallback <= 0:
                    now = time.time()
                    ch_up = " "
                    if not (last_char == ch_up and (now - last_time) <= DUPLICATE_WINDOW):
                        nome += " "
                        last_char = ch_up
                        last_time = now
                    delay_fallback = 0.12

            janela.update()

    finally:
        try:
            pygame.key.stop_text_input()
        except Exception:
            pass
