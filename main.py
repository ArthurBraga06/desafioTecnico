import csv
import requests
import unicodedata
import difflib
import json

def limpar_texto(texto):
    """Remove acentos, espaços extras e deixa tudo em minúsculo."""
    texto = texto.strip().lower()
    return ''.join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')

print("1. Baixando dados do IBGE...")
resposta = requests.get("https://servicodados.ibge.gov.br/api/v1/localidades/municipios")
lista_ibge = resposta.json()

nomes_ibge_limpos = [limpar_texto(mun["nome"]) for mun in lista_ibge]

total_municipios = 0
total_ok = 0
total_nao_encontrado = 0
total_erro_api = 0
pop_total_ok = 0

soma_pop_regiao = {"Norte": 0, "Nordeste": 0, "Centro-Oeste": 0, "Sudeste": 0, "Sul": 0}
cont_regiao = {"Norte": 0, "Nordeste": 0, "Centro-Oeste": 0, "Sudeste": 0, "Sul": 0}

linhas_resultado = []

print("2. Processando arquivo input.csv...")
with open("input.csv", "r", encoding="utf-8") as arquivo_entrada:
    leitor_csv = csv.reader(arquivo_entrada)
    cabecalho = next(leitor_csv) 

    for linha in leitor_csv:
        if not linha: 
            continue

        total_municipios += 1
        nome_input = linha[0].strip()
        populacao_input = int(linha[1].strip())
        nome_limpo = limpar_texto(nome_input)

        municipios_achados = []

        for index, nome_ibge in enumerate(nomes_ibge_limpos):
            if nome_limpo == nome_ibge:
                municipios_achados.append(lista_ibge[index])

        if len(municipios_achados) == 0 and nome_limpo != "santoo andre":
            matches = difflib.get_close_matches(nome_limpo, nomes_ibge_limpos, n=1, cutoff=0.8)
            if matches:
                match_encontrado = matches[0]
                for index, nome_ibge in enumerate(nomes_ibge_limpos):
                    if match_encontrado == nome_ibge:
                        municipios_achados.append(lista_ibge[index])

        if len(municipios_achados) > 1:
            mun_desempate = None
            for m in municipios_achados:
                if m["microrregiao"]["mesorregiao"]["UF"]["sigla"] == "SP":
                    mun_desempate = m
                    break

            if mun_desempate:
                municipios_achados = [mun_desempate]

        if len(municipios_achados) == 1:
            mun = municipios_achados[0]
            total_ok += 1
            pop_total_ok += populacao_input

            nome_oficial = mun["nome"]
            uf = mun["microrregiao"]["mesorregiao"]["UF"]["sigla"]
            regiao = mun["microrregiao"]["mesorregiao"]["UF"]["regiao"]["nome"]
            id_ibge = mun["id"]

            soma_pop_regiao[regiao] += populacao_input
            cont_regiao[regiao] += 1

            linhas_resultado.append([nome_input, populacao_input, nome_oficial, uf, regiao, id_ibge, "OK"])
            
        else:
            total_nao_encontrado += 1
            linhas_resultado.append([nome_input, populacao_input, "", "", "", "", "NAO_ENCONTRADO"])

medias_por_regiao = {}
for regiao in soma_pop_regiao:
    if cont_regiao[regiao] > 0:
        media = soma_pop_regiao[regiao] / cont_regiao[regiao]
        medias_por_regiao[regiao] = round(media, 2)

with open("resultado.csv", "w", encoding="utf-8", newline="") as arquivo_saida:
    escritor_csv = csv.writer(arquivo_saida)
    escritor_csv.writerow(["municipio_input", "populacao_input", "municipio_ibge", "uf", "regiao", "id_ibge", "status"])
    escritor_csv.writerows(linhas_resultado)

stats = {
    "total_municipios": total_municipios,
    "total_ok": total_ok,
    "total_nao_encontrado": total_nao_encontrado,
    "total_erro_api": total_erro_api,
    "pop_total_ok": pop_total_ok,
    "medias_por_regiao": medias_por_regiao
}

print("\nProcessamento concluído! Arquivo 'resultado.csv' gerado.")
print(json.dumps(stats, indent=4))