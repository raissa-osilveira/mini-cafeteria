import os

RANKING_FILE = "scenes/ranking.txt"

def carregar_ranking():
    # Carrega o ranking do arquivo e retorna uma lista de tuplas (nome, pontos).
    if not os.path.exists(RANKING_FILE):
        return []

    ranking = []
    with open(RANKING_FILE, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if ";" not in linha:
                continue
            nome, pontos = linha.split(";", 1)
            try:
                pontos = float(pontos)
            except ValueError:
                continue
            ranking.append((nome, pontos))

    return ranking


def salvar_pontuacao(nome, pontos):
    # Adiciona nova pontuação, ordena e mantém somente o top 10.
    ranking = carregar_ranking()
    ranking.append((nome, pontos))

    # Ordenar do maior para o menor
    ranking.sort(key=lambda x: x[1], reverse=True)

    # Manter só os 10 melhores
    ranking = ranking[:10]

    # Criar pasta scenes caso não exista
    os.makedirs(os.path.dirname(RANKING_FILE), exist_ok=True)

    # Salvar
    with open(RANKING_FILE, "w", encoding="utf-8") as f:
        for nome, pts in ranking:
            f.write(f"{nome};{pts}\n")
