import math
from collections import Counter, defaultdict

palavras = "palavras5.txt"

def carregar_palavras(palavras):
    with open(palavras, "r", encoding="utf-8") as f:
        palavras = [linha.strip().lower() for linha in f if len(linha.strip()) == 5]
    return palavras

def gerar_feedback(palpite, resposta):

    resultado = ["B"] * 5
    resposta_restante = list(resposta)

    # PRIMEIRA PASSADA → Marcar verdes
    for i in range(5):
        if palpite[i] == resposta[i]:
            resultado[i] = "G"
            resposta_restante[i] = None

    # Contar letras restantes da resposta
    contador = Counter([c for c in resposta_restante if c is not None])

    # SEGUNDA PASSADA → Marcar amarelos
    for i in range(5):
        if resultado[i] == "G":
            continue
        letra = palpite[i]
        if contador[letra] > 0:
            resultado[i] = "Y"
            contador[letra] -= 1

    return "".join(resultado)


def calcular_entropia(palpite, respostas):

    padroes = defaultdict(int)

    for resp in respostas:
        padrao = gerar_feedback(palpite, resp)
        padroes[padrao] += 1

    total = len(respostas)
    entropia = 0

    for freq in padroes.values():
        p = freq / total
        entropia -= p * math.log2(p)

    return entropia

def avaliar_palavras(palavras):
    resultados = []

    print("Analisando palavras... isso pode levar alguns minutos.\n")

    total = len(palavras)
    for i, palavra in enumerate(palavras, start=1):
        ent = calcular_entropia(palavra, palavras)
        resultados.append((palavra, ent))

        if i % 50 == 0:
            print(f"Processadas {i}/{total} palavras...")

    return resultados

def main():
    palavras = carregar_palavras("palavras.txt")
    print(f"{len(palavras)} palavras carregadas.")

    resultados = avaliar_palavras(palavras)

    # Ordena pela entropia (maior é melhor)
    ordenadas = sorted(resultados, key=lambda x: x[1], reverse=True)

    print("\n=== 10 MELHORES PALAVRAS PARA COMEÇAR ===")
    for palavra, ent in ordenadas[:10]:
        print(f"{palavra} → entropia: {ent:.4f}")

    print("\n=== 10 PIORES PALAVRAS PARA COMEÇAR ===")
    for palavra, ent in ordenadas[-10:]:
        print(f"{palavra} → entropia: {ent:.4f}")


if __name__ == "__main__":
    main()
