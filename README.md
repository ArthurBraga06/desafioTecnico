# Desafio Técnico - Integração IBGE

Este projeto é a solução para o desafio técnico da Nasajon. O script processa um arquivo `input.csv` com nomes de municípios, consulta a API de localidades do IBGE para validar e enriquecer os dados, e gera um arquivo `resultado.csv` junto com o cálculo das estatísticas exigidas.

## 🚀 Como executar o projeto

1. **Pré-requisitos:** Certifique-se de ter o Python 3 instalado na sua máquina.
2. **Instalar dependências:** O projeto requer a biblioteca `requests`. Instale-a executando o seguinte comando no terminal:
   ```bash
   pip install requests
Arquivos necessários: Garanta que o arquivo input.csv esteja na mesma pasta que o script main.py.

Execução: Rode o script principal no seu terminal:

Bash
python main.py
Após a execução, o arquivo resultado.csv será gerado no mesmo diretório e as estatísticas calculadas (JSON) serão exibidas no terminal.

Nota: Para detalhes sobre a arquitetura e as decisões técnicas tomadas, consulte o arquivo NOTAS_EXPLICATIVAS.md.