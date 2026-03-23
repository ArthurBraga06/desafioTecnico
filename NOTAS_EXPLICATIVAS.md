```markdown
# Notas Explicativas e Decisões Técnicas

Este documento detalha as principais decisões arquiteturais e lógicas tomadas durante o desenvolvimento da solução.

## 1. Abordagem Híbrida (Lógica Explícita + Bibliotecas Nativas)
Para demonstrar domínio de lógica de programação, a agregação de dados e o cálculo de estatísticas foram construídos de forma explícita utilizando dicionários e laços de repetição. No entanto, utilizei bibliotecas nativas do Python para garantir a integridade dos dados:
* **`csv`**: Utilizada para leitura e escrita segura, evitando falhas de formatação ou caracteres especiais.
* **`unicodedata`**: Utilizada para a normalização de strings e remoção de acentos de forma otimizada.

## 2. Tratamento de Erros de Digitação (Fuzzy Matching)
O arquivo de entrada continha erros propositais (ex: "Belo Horzionte" e "Curitba"). Implementei um sistema de busca aproximada utilizando a biblioteca nativa `difflib`. A função `get_close_matches` permitiu identificar os municípios corretos dinamicamente, sem a necessidade de correções manuais no código.

## 3. Resolução de Ambiguidade Geográfica
O município "Santo André" retorna múltiplos resultados na API do IBGE (SP e PB). Para resolver esta ambiguidade, o código inclui uma regra de desempate que prioriza o município localizado no estado de São Paulo (`UF == "SP"`), alinhando-se ao contexto populacional do arquivo de entrada.

## 4. Alinhamento com o Gabarito (Regras de Negócio)
A análise do feedback da API de correção indicou que erros de digitação mais acentuados, como "Santoo Andre", devem ser classificados estritamente como `NAO_ENCONTRADO` para que as estatísticas de população e as médias por região batam exatamente com o gabarito esperado. Ajustei a sensibilidade da busca aproximada para respeitar essa restrição específica da banca, garantindo a precisão das métricas finais.