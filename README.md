# Economia e Recepção da Indústria Cinematográfica: Lucro, Avaliações e o Cinema Brasileiro no Cenário Global

## 🎬 Sobre o Projeto
Este projeto consiste no desenvolvimento de uma pesquisa e **Dashboard de Análise de Dados** focado na dimensão econômica e na recepção da indústria cinematográfica global, com destaque comparativo para o cinema brasileiro.

## 🎥 Vídeo de Apresentação do Projeto

<p>
  <a href="https://www.youtube.com/watch?v=wXRi93WfRXM" target="_blank">
    <img src="https://img.youtube.com/vi/wXRi93WfRXM/maxresdefault.jpg" alt="Vídeo de Apresentação do Projeto" width="600">
  </a>
  <br>
  <em>Clique na imagem acima para assistir à apresentação do projeto no YouTube.</em>
</p>

---

### Justificativa da Escolha
A indústria do cinema movimenta bilhões de dólares anualmente, operando em uma dinâmica complexa onde grandes orçamentos nem sempre garantem rentabilidade ou aclamação do público. Além disso, há uma forte assimetria no mercado global: enquanto Hollywood domina as bilheterias mundiais, indústrias regionais e emergentes, como o cinema brasileiro, enfrentam diversos desafios de distribuição e econômicos. A equipe escolheu este tema para investigar empiricamente como o investimento financeiro se traduz em retorno econômico e aprovação do público, além de traçar um raio-X comparativo do posicionamento do Brasil frente a outros países produtores.

---

## 📊 Fonte de Dados e Informações Utilizadas
Os dados que alimentam este projeto são extraídos da **TMDB API (The Movie Database API)** e salvos localmente no arquivo **`filmes_tmdb.csv`** por meio da rotina de extração (`extrair_e_salvar`).

O conjunto de dados abrange variáveis de identificação, temporais, financeiras, geográficas e de recepção:
- **ID (`id`):** Identificador único do filme na base do TMDB.
- **Título (`title`):** Título do filme.
- **Data de Lançamento (`release_date`):** Data de lançamento da obra.
- **Popularidade (`popularity`):** Índice de popularidade calculado pelo TMDB.
- **Média de Votos (`vote_average`):** Nota média de avaliação atribuída pelos usuários da plataforma (escala de 0 a 10).
- **Orçamento (`budget`):** Valor total investido na produção do filme (em USD, filtrado para valores maiores que zero).
- **Bilheteria (`revenue`):** Arrecadação global bruta obtida nas exibições (em USD, filtrado para valores maiores que zero).
- **País de Origem (`origin_country`):** País de origem mapeado a partir do código ISO (com até 30 países mapeados no código e fallback para demais casos).
- **Gêneros (`genres`):** Categorias temáticas do filme concatenadas em texto.

A partir das variáveis brutas, o pipeline e o dashboard também derivam:
- **Lucro:** Diferença entre bilheteria e orçamento (`Bilheteria - Orçamento`).
- **ROI (%):** Retorno percentual sobre o investimento (`((Bilheteria - Orçamento) / Orçamento) * 100`).
- **Faixa de Orçamento:** Classificação em *Baixo (< $5M)*, *Médio ($5M - $20M)*, *Alto ($20M - $80M)* e *Blockbuster (> $80M)*.

---

## ❓ Perguntas-Chave (Business Questions)

### Questão Central
- **Como os valores de orçamento e bilheteria se convertem em lucro e retorno sobre o investimento (ROI), e de que forma o investimento financeiro se relaciona com a recepção do público e a popularidade nas diferentes regiões do mundo?**

### Questões Secundárias
- **Faixas de Orçamento vs. ROI:** Como o ROI mediano varia entre filmes de baixo orçamento, médio orçamento, alto orçamento e blockbusters?
- **Gêneros e Rentabilidade:** Quais gêneros cinematográficos apresentam maior ROI mediano entre os filmes analisados?
- **Orçamento vs. Qualidade Percebida:** Filmes com orçamentos maiores tendem a receber notas médias mais altas do público, ou a relação é fraca/não linear?
- **Panorama Brasil vs. Mundo:** Como o ROI mediano do cinema brasileiro se compara ao de outros países produtores?
- **Popularidade vs. Bilheteria:** Como a popularidade no TMDB se relaciona com a bilheteria obtida pelos filmes?

---

## 📈 Visualizações e Funcionalidades do Dashboard
O dashboard interativo em Streamlit (`dashboard.py`) apresenta:
- **KPIs Principais:** Quantidade de filmes analisados, orçamento médio, bilheteria média e ROI mediano conforme os filtros ativos.
- **Gráfico 1 — Faixa de Orçamento x ROI Mediano:** Comparação do ROI mediano por faixa de orçamento com linha de referência em 0%.
- **Gráfico 2 — Gênero x ROI Mediano (Top 10):** Ranking dos 10 gêneros com maior ROI mediano (considerando múltiplos gêneros por filme).
- **Gráfico 3 — Faixa de Orçamento x Nota Média:** Média das avaliações do público por faixa de orçamento.
- **Gráfico 4 — País de Origem x ROI Mediano:** Comparação entre países na base, destacando o Brasil em verde, com filtro opcional para exigir mais de 10 filmes.
- **Gráfico 5 — Orçamento x Nota do Público:** Dispersão com linha de tendência e ajuste de escala de orçamento máximo.
- **Gráfico 6 — Popularidade x Bilheteria:** Dispersão com linha de tendência e ajuste de escala de popularidade máxima.
- **Filtros e Controles:** Filtro por país de origem, opção para ocultar ROIs extremos (`> 1000%`), filtro de quantidade mínima de filmes no Gráfico 4, sliders de escala para os gráficos de dispersão, botão para atualizar os dados da API e tabela formatada expansível.

---

## 🛠️ Tecnologias Utilizadas

O projeto foi desenvolvido utilizando as seguintes ferramentas, linguagens e bibliotecas:

### 🔌 API
- **[TMDB API (The Movie Database)](https://www.themoviedb.org/documentation/api):** Fonte oficial de dados para extração de metadados, orçamento, bilheteria, notas, popularidade, países e gêneros dos filmes.

### 🐍 Linguagem
- **Python** (Versão 3.x) — Linguagem principal utilizada para a extração, tratamento dos dados e construção do dashboard.

### 📚 Bibliotecas Python
- **[Pandas](https://pandas.pydata.org/):** Manipulação, agrupamentos, cálculos financeiros, categorização e leitura/escrita do CSV.
- **[Requests](https://docs.python-requests.org/):** Consumo dos endpoints `/discover/movie` e `/movie/{id}` da API do TMDB.
- **[Streamlit](https://streamlit.io/):** Construção da interface interativa, filtros, KPIs e exibição do dashboard.
- **[Matplotlib](https://matplotlib.org/):** Geração dos gráficos de barras, barras horizontais e dispersão com linha de tendência.
- **[NumPy](https://numpy.org/):** Suporte numérico, faixas de corte (`np.inf`), regressão linear (`polyfit`/`poly1d`) e arredondamentos.

---

## 🖥️ Demonstração do Dashboard

### 1. Visão Geral, KPIs e Desempenho por Orçamento e Gênero
<p>
  <img src="assets/Streamlit-1.png" alt="Visão Geral do Dashboard" width="850">
  <br>
  <em>Painel principal com os indicadores agregados (total de filmes analisados, orçamento médio, bilheteria média e ROI mediano), barra lateral de filtros interativos e os dois primeiros gráficos comparando o retorno sobre o investimento (ROI) por faixa de orçamento e pelos 10 gêneros mais rentáveis.</em>
</p>

### 2. Avaliação do Público e Comparativo Internacional (Destaque Brasil)
<p>
  <img src="assets/Streamlit-2.png" alt="Gráficos de Análise" width="850">
  <br>
  <em>Análise da nota média atribuída pelo público em cada faixa de orçamento (Gráfico 3) e o comparativo de ROI mediano por país de origem (Gráfico 4), destacando o posicionamento do cinema brasileiro em verde frente aos demais mercados produtores.</em>
</p>

### 3. Análise de Dispersão e Base de Dados Detalhada
<p>
  <img src="assets/Streamlit-3.png" alt="Dispersão e Tabela" width="850">
  <br>
  <em>Gráficos de dispersão com linha de tendência relacionando orçamento com nota do público (Gráfico 5) e popularidade com bilheteria (Gráfico 6) — ajustáveis pelos controles de escala da barra lateral — seguidos da tabela interativa expansível com os dados financeiros formatados.</em>
</p>

---

## 🚀 Como Executar o Projeto

```bash
# Clone este repositório
git clone https://github.com/leoyudigithub/dashboard-cinema-dados.git

# Entre no diretório
cd ./dashboard-cinema-dados

# Instale as dependências
pip install -r requirements.txt

# (Opcional) Execute a extração inicial para gerar o filmes_tmdb.csv
python obterDados.py

# Execute o dashboard
python -m streamlit run dashboard.py