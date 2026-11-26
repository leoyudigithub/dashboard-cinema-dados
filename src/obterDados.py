#IMPORTS
import numpy as np
import pandas as pd
import requests

#CREDENCIAIS API
HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJlOGZjMDNhNWY5ZmVjNTUzZTk0ZWE3NTQ1OTE1ZmFiMSIsIm5iZiI6MTc5NDA5MTczMi4zNzYsInN1YiI6IjZhZWZhYWQ0YjQ3YmY1MjA4MzBkMzU0ZSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.KrfUs1hdrfWYV3HDO9gDFdmdy0AQ3-Z34t-fTGKlabA",
    "accept": "application/json",
}

#REQUSIÇÃO DA LISTA DE FILMES DA API
def obter_lista_filmes(pagina, pais=None):
  url = "https://api.themoviedb.org/3/discover/movie"
  params = {
      "include_adult": "false",
      "include_video": "false",
      "language": "en-US",
      "page": pagina,
      "sort_by": "popularity.desc",
  }
  if pais:
    params["with_origin_country"] = pais

  response = requests.get(url, headers=HEADERS, params=params)
  if response.status_code == 200:
    return response.json().get("results", [])
  else:
    print(f"Erro ao obter dados na página {pagina}")
    return []

#OBTER ORÇAMENTO
def obter_orcamento(detalhes):
  orcamento = detalhes.get("budget", 0) or 0
  return float(orcamento) if orcamento > 0 else 0.0

#OBTER BILHETERIA
def obter_bilheteria(detalhes):
  bilheteria = detalhes.get("revenue", 0) or 0
  return float(bilheteria) if bilheteria > 0 else 0.0


def formatar_moeda(valor):
  return f"US$ {valor:,.0f}" if valor > 0 else "US$ 0"

#OBTER PAÍS DE ORIGEM DO FILME
def obter_pais_origem(detalhes):
  pais_origem = detalhes.get("origin_country")

  def tratar_paises(pais):
    if not pais:
      return "Desconhecido"

    match pais[0]:
      case "US":
        return "Estados Unidos"
      case "IN":
        return "Índia"
      case "JP":
        return "Japão"
      case "CN":
        return "China"
      case "FR":
        return "França"
      case "GB":
        return "Reino Unido"
      case "KR":
        return "Coreia do Sul"
      case "CA":
        return "Canadá"
      case "DE":
        return "Alemanha"
      case "IT":
        return "Itália"
      case "ES":
        return "Espanha"
      case "BR":
        return "Brasil"
      case "MX":
        return "México"
      case "RU":
        return "Rússia"
      case "HK":
        return "Hong Kong"
      case "AU":
        return "Austrália"
      case "AR":
        return "Argentina"
      case "SE":
        return "Suécia"
      case "DK":
        return "Dinamarca"
      case "PL":
        return "Polônia"
      case "NL":
        return "Holanda"
      case "BE":
        return "Bélgica"
      case "NO":
        return "Noruega"
      case "IE":
        return "Irlanda"
      case "PH":
        return "Filipinas"
      case "ID":
        return "Indonésia"
      case "TH":
        return "Tailândia"
      case "NG":
        return "Nigéria"
      case "ZA":
        return "África do Sul"
      case "EG":
        return "Egito"
      case _:
        return "País desconhecido ou não listado"

  return tratar_paises(pais_origem)

#OBTER ROI
def calcular_roi_filmes(detalhes):
  orcamento = obter_orcamento(detalhes)
  bilheteria = obter_bilheteria(detalhes)
  if orcamento <= 0:
    return np.nan
  return float(np.round(((bilheteria - orcamento) / orcamento) * 100, 2))


def extrair_e_salvar():
  lista_para_tabela = []
  ids_vistos = set()

  #Quantidade de paginas de filmes globais e filmes brasileiros (utilizadas no projeto: 200 e 75)
  buscas = [(p, None) for p in range(1, 11)] + [(p, "BR") for p in range(1, 6)]

  for pagina, pais_filtro in buscas:
    for filme in obter_lista_filmes(pagina, pais_filtro):
      id_filme = filme.get("id")
      if id_filme in ids_vistos:
        continue
      ids_vistos.add(id_filme)

      url = f"https://api.themoviedb.org/3/movie/{id_filme}"
      response = requests.get(url, headers=HEADERS, params={"language": "en-US"})

      if response.status_code == 200:
        detalhes = response.json()
        orcamento = obter_orcamento(detalhes)
        bilheteria = obter_bilheteria(detalhes)

        if orcamento > 0 and bilheteria > 0:
          generos_lista = [g["name"] for g in detalhes.get("genres", [])]
          generos_str = (
              ", ".join(generos_lista) if generos_lista else "Não informado"
          )

          lista_para_tabela.append({
              "ID": id_filme,
              "Título": filme.get("title"),
              "Data de Lançamento": filme.get("release_date"),
              "Popularidade": filme.get("popularity"),
              "Média de Votos": filme.get("vote_average"),
              "Orçamento": orcamento,
              "Bilheteria": bilheteria,
              "ROI": calcular_roi_filmes(detalhes),
              "País de Origem": obter_pais_origem(detalhes),
              "Gêneros": generos_str,
          })
      else:
        print(f"Erro ao obter dados de filme com ID: {id_filme}")

    print(f"Página {pagina} (Filtro: {pais_filtro or 'Global'}) carregada.")

  df = pd.DataFrame(lista_para_tabela)
  df.to_csv("dados/filmes_tmdb.csv", index=False)
  print(f"\nArquivo 'filmes_tmdb.csv' salvo com {len(df)} filmes!")
  return df


if __name__ == "__main__":
  df = extrair_e_salvar()
