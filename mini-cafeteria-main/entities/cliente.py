from PPlay.sprite import Sprite
from PPlay.gameimage import GameImage
import random

class Cliente:

    CARDAPIO = ["donuts", "agua", "refri", "suco", "bolo"]

    def __init__(self, x_saida, y_saida, x_destino, y_destino, max_itens_pedido=1):
        self.num_sprites = 4
        self.sprite = Sprite("assets/clientes.png", self.num_sprites)
        self.sprite.set_curr_frame(random.randint(0, self.num_sprites - 1))
        self.sprite.x = x_saida
        self.sprite.y = y_saida
        self.destino = (x_destino, y_destino)
        self.velocidade = 100
        self.chegou = False
        self.saindo = False
        self.entrada = True   # entrando pela primeira vez
        self.saiu = False

        # Balão de pedido
        self.balao = GameImage("assets/balao_pedido.png")

        # gera pedido
        self.pedidos = self.gerar_pedidos(max_itens_pedido)
        self.itens_imagens = self.carregar_itens_pedido()
        self.itens_entregues = []

        # pontuaçao do cliente
        precos = {"bolo": 7, "donuts": 5, "refri": 3, "agua": 2, "suco": 3}
        soma_itens = sum(precos[item] for item in self.pedidos)
        self.valor_total = round(soma_itens * 1.10,2)

    def gerar_pedidos(self, max_itens_pedido):
        # limite de qtd de item por fase
        qtd = random.randint(1, max_itens_pedido)
        return random.sample(self.CARDAPIO, qtd)

    def carregar_itens_pedido(self):
        # Carrega as imagens dos itens pedidos (para desenhar no balão)
        imagens = []
        for i, nome_item in enumerate(self.pedidos):
            caminho = f"assets/{nome_item}_{i + 1}.png"
            try:
                img = GameImage(caminho)
                imagens.append(img)
            except:
                print(f"Imagem não encontrada: {caminho}")
        return imagens

    def update(self, dt):
        # Atualiza movimentação do cliente

        if not self.chegou and not self.saindo:
            dx = self.destino[0] - self.sprite.x
            dy = self.destino[1] - self.sprite.y
            dist = (dx ** 2 + dy ** 2) ** 0.5
            if dist > 2:
                self.sprite.x += (dx / dist) * self.velocidade * dt
                self.sprite.y += (dy / dist) * self.velocidade * dt
            else:
                self.sprite.x, self.sprite.y = self.destino
                self.chegou = True
                if self.entrada:
                    self.entrada = False

        # quando recebeu tudo, inicia saída
        if self.chegou and not self.pedidos and not self.saindo:
            self.saindo = True
            self.destino = (-50, 700)
            self.chegou = False

        #  movimento de saída
        if self.saindo:
            dx = self.destino[0] - self.sprite.x
            dy = self.destino[1] - self.sprite.y
            dist = (dx ** 2 + dy ** 2) ** 0.5
            if dist > 2:
                self.sprite.x += (dx / dist) * self.velocidade * dt
                self.sprite.y += (dy / dist) * self.velocidade * dt
            else:
                self.sprite.x, self.sprite.y = self.destino
                self.saindo = False
                self.chegou = True
                self.saiu = True

    def draw(self):
        # Desenha o cliente e seus pedidos
        self.sprite.draw()

        # mostra o balão e os pedidos só quando o cliente está parado na fila
        if not self.saindo and not self.entrada:
            self.balao.x = self.sprite.x + self.sprite.width + 10
            self.balao.y = self.sprite.y - 20
            self.balao.draw()

            for img in self.itens_imagens:
                # centraliza cada imagem no balão (todas na mesma posição)
                img.x = self.balao.x + (self.balao.width // 2) - (img.width // 2)
                img.y = self.balao.y + (self.balao.height // 2) - (img.height // 2)
                img.draw()

    def remover_item(self, nome_item):
        # Remove item quando entregue corretamente
        if nome_item in self.pedidos:
            self.pedidos.remove(nome_item)
            self.itens_imagens = self.carregar_itens_pedido()
            return True
        return False

    def receber_item(self, item):
        # Cliente recebe um item — retorna True se foi correto
        if item in self.pedidos:
            self.remover_item(item)
            self.itens_entregues.append(item)
            print(f"Cliente recebeu {item}.")
            if not self.pedidos:
                self.saindo = True
                self.entrada = True  # força esconder o balão
            return True
        return False

    def atualizar_itens_imagens(self):
        # Atualiza a lista de imagens dos pedidos
        self.itens_imagens = []
        for i, nome_item in enumerate(self.pedidos):
            caminho = f"assets/{nome_item}_{i + 1}.png"
            try:
                img = GameImage(caminho)
                self.itens_imagens.append(img)
            except:
                print(f"Imagem não encontrada: {caminho}")
