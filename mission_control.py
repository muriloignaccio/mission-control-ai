# Mission Control AI - GS 2026.1
# Pensamento Computacional e Automação com Python

NOME_MISSAO = "Artemis II"
NOME_EQUIPE = "Equipe Zeus"

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional"
]

# cada linha = um ciclo: [temperatura, comunicação, bateria, oxigênio, estabilidade]
dados_missao = [
    [23, 94, 90, 98, 95],
    [26, 85, 76, 95, 88],
    [32, 58, 48, 90, 68],
    [37, 45, 33, 86, 58],
    [40, 25, 16, 77, 38],
    [30, 52, 35, 88, 62],
    [29, 66, 47, 91, 72]
]

mensagens = [
    ["Temperatura estável", "Temperatura elevada", "Risco de superaquecimento"],
    ["Comunicação estável", "Comunicação instável", "Comunicação em nível crítico"],
    ["Energia estável", "Bateria abaixo do recomendado", "Bateria em nível crítico"],
    ["Oxigênio adequado", "Oxigênio abaixo do ideal", "Oxigênio em nível crítico"],
    ["Estabilidade adequada", "Estabilidade reduzida", "Estabilidade crítica"]
]

def mensagem(i, status):
    if status == "NORMAL":
        return mensagens[i][0]
    elif status == "ATENÇÃO":
        return mensagens[i][1]
    else:
        return mensagens[i][2]

def analisar_temperatura(valor):
    if valor > 35:
        return "CRÍTICO"
    elif valor < 18 or valor > 30:
        return "ATENÇÃO"
    else:
        return "NORMAL"


def analisar_comunicacao(valor):
    if valor < 30:
        return "CRÍTICO"
    elif valor < 60:
        return "ATENÇÃO"
    else:
        return "NORMAL"


def analisar_bateria(valor):
    if valor < 20:
        return "CRÍTICO"
    elif valor < 50:
        return "ATENÇÃO"
    else:
        return "NORMAL"


def analisar_oxigenio(valor):
    if valor < 80:
        return "CRÍTICO"
    elif valor < 90:
        return "ATENÇÃO"
    else:
        return "NORMAL"


def analisar_estabilidade(valor):
    if valor < 40:
        return "CRÍTICO"
    elif valor < 70:
        return "ATENÇÃO"
    else:
        return "NORMAL"


def classificar_ciclo(linha):
    return [
        analisar_temperatura(linha[0]),
        analisar_comunicacao(linha[1]),
        analisar_bateria(linha[2]),
        analisar_oxigenio(linha[3]),
        analisar_estabilidade(linha[4])
    ]


def calcular_risco(status):
    pontos = 0
    for s in status:
        if s == "CRÍTICO":
            pontos += 2
        elif s == "ATENÇÃO":
            pontos += 1
    return pontos


def classificacao_do_ciclo(risco):
    if risco <= 2:
        return "MISSÃO ESTÁVEL"
    elif risco <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"


def gerar_recomendacao(status):
    recomendacoes = [
        "Verificar controle térmico da missão.",
        "Tentar restabelecer contato com a base.",
        "Ativar modo de economia de energia.",
        "Acionar protocolo de suporte à vida.",
        "Reduzir operações não essenciais."
    ]
    if status.count("CRÍTICO") >= 3:
        return "Ativar modo de segurança e priorizar suporte à vida, energia e comunicação."
    for i in range(5):
        if status[i] == "CRÍTICO":
            return recomendacoes[i]
    if "ATENÇÃO" in status:
        return "Monitorar sistemas em atenção e preparar plano de contingência."
    return "Manter operação normal e continuar monitoramento."


def analisar_tendencia(riscos):
    if riscos[-1] > riscos[0]:
        return "A missão apresentou tendência de piora."
    elif riscos[-1] < riscos[0]:
        return "A missão apresentou tendência de melhora."
    else:
        return "A missão permaneceu estável em relação ao início."


def area_mais_afetada(matriz):
    soma = [0, 0, 0, 0, 0]
    for linha in matriz:
        status = classificar_ciclo(linha)
        for i in range(5):
            if status[i] == "CRÍTICO":
                soma[i] += 2
            elif status[i] == "ATENÇÃO":
                soma[i] += 1
    return soma


def gerar_relatorio_final():
    print("=" * 55)
    print("MISSION CONTROL AI")
    print("=" * 55)
    print(f"Missão: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}")
    print(f"Quantidade de ciclos analisados: {len(dados_missao)}")

    riscos = []
    for i in range(len(dados_missao)):
        linha = dados_missao[i]
        status = classificar_ciclo(linha)
        risco = calcular_risco(status)
        riscos.append(risco)

        print(f"\nCICLO {i + 1}")
        print("-" * 55)
        print(f"Temperatura: {linha[0]}°C | {status[0]} | {mensagem(0, status[0])}")
        print(f"Comunicação: {linha[1]}% | {status[1]} | {mensagem(1, status[1])}")
        print(f"Bateria: {linha[2]}% | {status[2]} | {mensagem(2, status[2])}")
        print(f"Oxigênio: {linha[3]}% | {status[3]} | {mensagem(3, status[3])}")
        print(f"Estabilidade: {linha[4]}% | {status[4]} | {mensagem(4, status[4])}\n")

        print(f"Pontuação de risco do ciclo: {risco}")
        print(f"Classificação do ciclo: {classificacao_do_ciclo(risco)}")
        print(f"Recomendação: {gerar_recomendacao(status)}")

    print("\n" + "=" * 55)
    print("RELATÓRIO FINAL DA MISSÃO")
    print("=" * 55)

    print(f"Missão: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}\n")
    print(f"Quantidade de ciclos analisados: {len(dados_missao)}\n")

    maior = max(riscos)
    print(f"Ciclo mais crítico: Ciclo {riscos.index(maior) + 1}")
    print(f"Maior pontuação de risco: {maior}")
    print(f"Risco médio da missão: {round(sum(riscos) / len(riscos), 2)}")

    criticos = 0
    for r in riscos:
        if r >= 6:
            criticos += 1
    print(f"Quantidade de ciclos críticos: {criticos}\n")

    print("Tendência da missão:")
    print(f"{analisar_tendencia(riscos)}")

    soma = area_mais_afetada(dados_missao)
    print("\nPontuação acumulada por área:")
    for i in range(5):
        print(f"- {areas_monitoradas[i]}: {soma[i]} pontos")
    pior = soma.index(max(soma))
    print(f"\nÁrea mais afetada: \n{areas_monitoradas[pior]}")

    classificacao_final = classificacao_do_ciclo(round(sum(riscos) / len(riscos)))
    print(f"\nClassificação final: \n{classificacao_final}")

    print("\nConclusão:")
    if maior >= 6 and riscos[-1] < maior:
        print("A missão passou por instabilidade relevante e chegou a um ciclo crítico.")
        print("Apesar da recuperação parcial no final, ainda há sistemas em atenção,")
        print("então a equipe deve manter o plano de contingência ativo.")
    elif classificacao_final == "MISSÃO CRÍTICA":
        print("A missão terminou em estado crítico e exige acionamento imediato dos")
        print("protocolos de emergência antes de seguir com a operação.")
    else:
        print("A missão permaneceu estável durante a operação, sem riscos relevantes.")

gerar_relatorio_final()