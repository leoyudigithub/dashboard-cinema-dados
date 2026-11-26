# Economia e Recepção da Indústria Cinematográfica: Lucro, Avaliações e o Cinema Brasileiro no Cenário Global

## 🎬 Sobre o Projeto
Este projeto consiste no desenvolvimento de uma pesquisa e **Dashboard de Análise de Dados** focado na dimensão econômica e na recepção da indústria cinematográfica global, com destaque comparativo para o cinema brasileiro[cite: 3, 4].

### Justificativa da Escolha
A indústria do cinema movimenta bilhões de dólares anualmente, operando em uma dinâmica complexa onde grandes orçamentos nem sempre garantem rentabilidade ou aclamação do público. Além disso, há uma forte assimetria no mercado global: enquanto Hollywood domina as bilheterias mundiais, indústrias regionais e emergentes, como o cinema brasileiro, enfrentam diversos desafios de distribuição e econômicos. A equipe escolheu este tema para investigar empiricamente como o investimento financeiro se traduz em retorno econômico e aprovação do público, além de traçar um raio-X comparativo do posicionamento do Brasil frente a outros países produtores[cite: 3, 4].

---

## 📊 Fonte de Dados e Informações Utilizadas
Os dados que alimentam este projeto são extraídos da **TMDB API (The Movie Database API)** e salvos localmente no arquivo **`filmes_tmdb.csv`** por meio da rotina de extração (`extrair_e_salvar`)[cite: 3, 4].

O conjunto de dados abrange variáveis de identificação, temporais, financeiras, geográficas e de recepção:
- **ID (`id`):** Identificador único do filme na base do TMDB[cite: 3, 4].
- **Título (`title`):** Título do filme[cite: 3, 4].
- **Data de Lançamento (`release_date`):** Data de lançamento da obra[cite: 3, 4].
- **Popularidade (`popularity`):** Índice de popularidade calculado pelo TMDB[cite: 3, 4].
- **Média de Votos (`vote_average`):** Nota média de avaliação atribuída pelos usuários da plataforma (escala de 0 a 10)[cite: 3, 4].
- **Orçamento (`budget`):** Valor total investido na produção do filme (em USD, filtrado para valores maiores que zero)[cite: 3, 4].
- **Bilheteria (`revenue`):** Arrecadação global bruta obtida nas exibições (em USD, filtrada para valores maiores que zero)[cite: 3, 4].
- **País de Origem (`origin_country`):** País de origem mapeado a partir do código ISO (com até 30 países mapeados no código e fallback para demais casos)[cite: 3, 5].
- **Gêneros (`genres`):** Categorias temáticas do filme concatenadas em texto[cite: 3, 4].

A partir das variáveis brutas, o pipeline e o dashboard também derivam:
- **Lucro:** Diferença entre bilheteria e orçamento (`Bilheteria - Orçamento`)[cite: 4].
- **ROI (%):** Retorno percentual sobre o investimento (`((Bilheteria - Orçamento) / Orçamento) * 100`)[cite: 4, 5].
- **Faixa de Orçamento:** Classificação em *Baixo (< $5M)*, *Médio ($5M - $20M)*, *Alto ($20M - $80M)* e *Blockbuster (> $80M)*[cite: 4].

---

## ❓ Perguntas-Chave (Business Questions)

### Questão Central
- **Como os valores de orçamento e bilheteria se convertem em lucro e retorno sobre o investimento (ROI), e de que forma o investimento financeiro se relaciona com a recepção do público e a popularidade nas diferentes regiões do mundo?**[cite: 3, 4]

### Questões Secundárias
- **Faixas de Orçamento vs. ROI:** Como o ROI mediano varia entre filmes de baixo orçamento, médio orçamento, alto orçamento e blockbusters?[cite: 4]
- **Gêneros e Rentabilidade:** Quais gêneros cinematográficos apresentam maior ROI mediano entre os filmes analisados?[cite: 3, 4]
- **Orçamento vs. Qualidade Percebida:** Filmes com orçamentos maiores tendem a receber notas médias mais altas do público, ou a relação é fraca/não linear?[cite: 4]
- **Panorama Brasil vs. Mundo:** Como o ROI mediano do cinema brasileiro se compara ao de outros países produtores?[cite: 3, 4]
- **Popularidade vs. Bilheteria:** Como a popularidade no TMDB se relaciona com a bilheteria obtida pelos filmes?[cite: 3, 4]

---

## 📈 Visualizações e Funcionalidades do Dashboard
O dashboard interativo em Streamlit (`app.py`) apresenta:
- **KPIs Principais:** Quantidade de filmes analisados, orçamento médio, bilheteria média e ROI mediano conforme os filtros ativos[cite: 4].
- **Gráfico 1 — Faixa de Orçamento x ROI Mediano:** Comparação do ROI mediano por faixa de orçamento com linha de referência em 0%[cite: 4].
- **Gráfico 2 — Gênero x ROI Mediano (Top 10):** Ranking dos 10 gêneros com maior ROI mediano (considerando múltiplos gêneros por filme)[cite: 4].
- **Gráfico 3 — Faixa de Orçamento x Nota Média:** Média das avaliações do público por faixa de orçamento[cite: 4].
- **Gráfico 4 — País de Origem x ROI Mediano:** Comparação entre países com pelo menos 2 filmes na base, destacando o Brasil em verde[cite: 4].
- **Gráfico 5 — Orçamento x Nota do Público:** Dispersão com linha de tendência e ajuste de escala de orçamento máximo[cite: 4].
- **Gráfico 6 — Popularidade x Bilheteria:** Dispersão com linha de tendência e ajuste de escala de popularidade máxima[cite: 4].
- **Filtros e Controles:** Filtro por país de origem, opção para ocultar ROIs extremos (`> 1000%`), sliders de escala para os gráficos de dispersão, botão para atualizar os dados da API e tabela formatada expansível[cite: 4].

---

## 🛠️ Tecnologias Utilizadas

O projeto foi desenvolvido utilizando as seguintes ferramentas, linguagens e bibliotecas:

### 🔌 API
- **[TMDB API (The Movie Database)](https://www.themoviedb.org/documentation/api):** Fonte oficial de dados para extração de metadados, orçamento, bilheteria, notas, popularidade, países e gêneros dos filmes[cite: 3, 4].

### 🐍 Linguagem
- **Python** (Versão 3.x) — Linguagem principal utilizada para a extração, tratamento dos dados e construção do dashboard[cite: 3, 4].

### 📚 Bibliotecas Python
- **[Pandas](https://pandas.pydata.org/):** Manipulação, agrupamentos, cálculos financeiros, categorização e leitura/escrita do CSV[cite: 3, 4].
- **[Requests](https://docs.python-requests.org/):** Consumo dos endpoints `/discover/movie` e `/movie/{id}` da API do TMDB[cite: 3, 4].
- **[Streamlit](https://streamlit.io/):** Construção da interface interativa, filtros, KPIs e exibição do dashboard[cite: 4].
- **[Matplotlib](https://matplotlib.org/):** Geração dos gráficos de barras, barras horizontais e dispersão com linha de tendência[cite: 4].
- **[NumPy](https://numpy.org/):** Suporte numérico, faixas de corte (`np.inf`), regressão linear (`polyfit`/`poly1d`) e arredondamentos[cite: 3, 4, 5].

---

## 🚀 Como Executar o Projeto

```bash
# Clone este repositório
git clone [https://github.com/seu-usuario/nome-do-repositorio.git](https://github.com/seu-usuario/nome-do-repositorio.git)

# Entre no diretório
cd nome-do-repositorio

# Instale as dependências
pip install -r requirements.txt

# (Opcional) Execute a extração inicial para gerar o filmes_tmdb.csv
python extracao.py

# Execute o dashboard
streamlit run app.py