import sys
import csv
import math

COLUNAS = [
    "ID", "millis", "pckt", "alt", "temp", "humi", "press",
    "gx", "gy", "gz", "ax", "ay", "az", "vz", "maxalt",
    "state", "hora", "data", "gps_alt", "lat", "lon",
    "sat", "pqd", "rssi"
]

def parse_linha(linha):
    linha = linha.strip()
    if not linha.startswith("#51,"):
        return None

    partes = linha.split(",")
    if len(partes) != 24:
        return None

    try:
        pacote = {
            "ID": int(partes[0].lstrip("#")),
            "millis": int(partes[1]),
            "pckt": int(partes[2]),
            "alt": float(partes[3]),
            "temp": float(partes[4]),
            "humi": float(partes[5]),
            "press": float(partes[6]),
            "gx": float(partes[7]),
            "gy": float(partes[8]),
            "gz": float(partes[9]),
            "ax": float(partes[10]),
            "ay": float(partes[11]),
            "az": float(partes[12]),
            "vz": float(partes[13]),
            "maxalt": float(partes[14]),
            "state": int(partes[15]),
            "hora": partes[16],
            "data": partes[17],
            "gps_alt": float(partes[18]),
            "lat": float(partes[19]),
            "lon": float(partes[20]),
            "sat": int(partes[21]),
            "pqd": int(partes[22]),
            "rssi": int(partes[23])
        }
    except ValueError:
        return None

    for chave, valor in pacote.items():
        if isinstance(valor, float) and math.isnan(valor):
            return None

    return pacote

def validar_pacote(pacote):
    if not (-100 <= pacote["alt"] <= 10000):
        return False
    if not (-40 <= pacote["temp"] <= 85):
        return False
    if not (300 <= pacote["press"] <= 1100):
        return False
    if not (-90 <= pacote["lat"] <= 90):
        return False
    if not (-180 <= pacote["lon"] <= 180):
        return False
    if not (0 <= pacote["sat"] <= 30):
        return False
    if not (-140 <= pacote["rssi"] <= 0):
        return False
    return True

def main():
    if len(sys.argv) < 2:
        print("Uso: python parser_telemetria.py <caminho_do_arquivo>")
        return

    caminho_entrada = sys.argv[1]
    caminho_saida = "dados_tratados.csv"

    try:
        arquivo = open(caminho_entrada, "r", encoding="utf-8")
        linhas = arquivo.readlines()
        arquivo.close()
    except FileNotFoundError:
        print("Erro: arquivo nao encontrado.")
        return

    print("Processando...\n")

    linhas_lidas = 0
    pacotes = 0
    validos = 0
    parse_err = 0
    valid_rej = 0
    ignoradas = 0
    pacotes_perdidos = 0
    dados_validos = []

    for linha in linhas:
        linhas_lidas += 1
        texto = linha.strip()

        if texto.startswith("[LOST]"):
            pedacos = texto.split()
            for pedaco in pedacos:
                if pedaco.isdigit():
                    pacotes_perdidos += int(pedaco)
                    break

        if not texto.startswith("#51,"):
            ignoradas += 1
            continue

        pacotes += 1
        pacote = parse_linha(texto)

        if pacote is None:
            parse_err += 1
            continue

        if validar_pacote(pacote):
            validos += 1
            dados_validos.append(pacote)
        else:
            valid_rej += 1

    with open(caminho_saida, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUNAS)
        escritor.writeheader()
        escritor.writerows(dados_validos)

    taxa_ok = (validos / pacotes * 100) if pacotes > 0 else 0

    print("Resumo:")
    print(f"  Linhas lidas:     {linhas_lidas}")
    print(f"  Pacotes:          {pacotes}")
    print(f"  Validos:          {validos}")
    print(f"  Parse err:        {parse_err}")
    print(f"  Valid rej:        {valid_rej}")
    print(f"  Taxa OK:          {taxa_ok:.0f}%")
    print(f"  Ignoradas:        {ignoradas}")
    print(f"  Pacotes perdidos: {pacotes_perdidos}")
    print(f"CSV tratado salvo em {caminho_saida}")

if __name__ == "__main__":
    main()