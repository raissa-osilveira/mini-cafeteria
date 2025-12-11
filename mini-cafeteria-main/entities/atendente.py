from PPlay.gameimage import GameImage

class Atendente:
    def __init__(self, x, y):
        # Sprites possíveis
        self.sprites = {
            "none": GameImage("assets/atendente.png"),
            "agua": GameImage("assets/atendente_agua.png"),
            "refri": GameImage("assets/atendente_refri.png"),
            "suco": GameImage("assets/atendente_suco.png"),
            "donuts": GameImage("assets/atendente_donuts.png"),
            "bolo": GameImage("assets/atendente_bolo.png")
        }

        self.item = "none"
        self.sprite = self.sprites[self.item]
        self.sprite.x = x
        self.sprite.y = y

        self.velocidade = 200

    # Checagem de colisão apenas para interação
    def check_collision(self, obj):
        return (self.sprite.x < obj.x + obj.width and
                self.sprite.x + self.sprite.width > obj.x and
                self.sprite.y < obj.y + obj.height and
                self.sprite.y + self.sprite.height > obj.y)

    # Troca o item e atualiza o sprite
    def set_item(self, item):
        self.item = item
        old_x, old_y = self.sprite.x, self.sprite.y
        self.sprite = self.sprites[item]
        self.sprite.x, self.sprite.y = old_x, old_y

    def update(self, teclado, dt, objetos, clientes):
        if teclado.key_pressed("left"):
            self.sprite.x -= self.velocidade * dt
        if teclado.key_pressed("right"):
            self.sprite.x += self.velocidade * dt
        if teclado.key_pressed("up"):
            self.sprite.y -= self.velocidade * dt
        if teclado.key_pressed("down"):
            self.sprite.y += self.velocidade * dt

        if teclado.key_pressed("space"):
            for obj in objetos:
                if not hasattr(obj, "tipo"):
                    continue

                if obj.tipo == "lixeira" and self.check_collision(obj):
                    if self.item != "none":
                        print("🗑️ Item descartado na lixeira.")
                        self.set_item("none")
                    break

                if obj.tipo == "balcao" and self.check_collision(obj):
                    if self.item != "none":

                        # tenta o cliente da frente primeiro
                        entregou_certo = False

                        if len(clientes) > 0:
                            cliente_frente = clientes[0]
                            if cliente_frente.chegou and not cliente_frente.saindo:
                                if cliente_frente.receber_item(self.item):
                                    entregou_certo = True

                        # Se não entregou no da frente, tenta o próximo
                        if not entregou_certo:
                            for cliente in clientes[1:]:
                                if cliente.chegou and not cliente.saindo:
                                    if cliente.receber_item(self.item):
                                        entregou_certo = True
                                        break

                        self.item_entregue = "correto" if entregou_certo else "errado"

                        self.set_item("none")
                    break


                # Pega itens da geladeira ou máquina
                elif self.item == "none" and obj.tipo in ["agua","refri","suco","donuts","bolo"] and self.check_collision(obj):
                    self.set_item(obj.tipo)
                    break

    # Desenha o sprite
    def draw(self):
        self.sprite.draw()
