# Análise de Sentimentos com Python e LLM Local

Projeto desenvolvido em Python para processar avaliações de usuários com um modelo de linguagem executado localmente em um servidor Debian com Ollama.

O sistema lê avaliações em diferentes idiomas, envia o conteúdo para um LLM local, traduz as resenhas para português, classifica os sentimentos e gera arquivos em JSON, CSV e TXT para análise posterior.

## Objetivo

Construir um pequeno pipeline de análise de sentimentos usando uma infraestrutura local, sem depender de uma API de IA em nuvem.

As avaliações são classificadas como:

- Positiva
- Negativa
- Neutra

## Tecnologias utilizadas

- Python
- Ollama
- Qwen 3.5 4B
- Debian Linux
- API REST
- Requests
- Pandas
- JSON
- CSV

## Estrutura do projeto

```text
analise-sentimentos-llm-local/
├── analise_parte_um.py
├── analise_parte_dois.py
├── analise_parte_tres.py
├── Resenhas_App_ChatGPT_limpo.txt
├── resenhasgpt.json
├── resenhasgpt.csv
├── juncao_de_texto_final.txt
├── requirements.txt
├── .gitignore
└── README.md
```

## Funcionamento

### Parte 1: geração do JSON

O arquivo `analise_parte_um.py`:

1. Lê as avaliações do arquivo TXT.
2. Envia as avaliações para o modelo `qwen3.5:4b`.
3. Acessa o Ollama por meio da API REST.
4. Solicita tradução para português e classificação dos sentimentos.
5. Salva a resposta no arquivo `resenhasgpt.json`.

O Ollama é executado em um servidor Debian separado, acessado pela rede local.

### Parte 2: transformação com Pandas

O arquivo `analise_parte_dois.py`:

1. Lê o arquivo JSON.
2. Acessa a lista armazenada na chave `reviews`.
3. Converte os registros em um DataFrame do Pandas.
4. Gera o arquivo `resenhasgpt.csv`.
5. Abre e exibe o CSV com o Pandas.

### Parte 3: contagem e união dos registros

O arquivo `analise_parte_tres.py`:

1. Lê o arquivo JSON.
2. Percorre a lista de resenhas.
3. Conta avaliações positivas, negativas e neutras.
4. Converte cada registro em texto.
5. Une os registros com um separador.
6. Salva o resultado em `juncao_de_texto_final.txt`.

## Resultado da execução

O conjunto analisado possui 24 avaliações:

- 6 positivas
- 7 negativas
- 11 neutras

## Instalação

Crie e ative um ambiente virtual:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
pip install -r requirements.txt
```

## Configuração do Ollama

Antes da execução, confirme que:

- O Ollama está ativo no servidor Debian.
- A porta `11434` está acessível pela rede local.
- O modelo `qwen3.5:4b` está instalado.
- O endereço do servidor está configurado em `analise_parte_um.py`.

Exemplo do endpoint:

```python
"http://IP_DO_SERVIDOR:11434/api/generate"
```

## Execução

Execute os scripts na ordem:

```powershell
py analise_parte_um.py
py analise_parte_dois.py
py analise_parte_tres.py
```

## Fluxo do projeto

```text
TXT
 ↓
Python
 ↓
API REST do Ollama
 ↓
Qwen 3.5 4B no servidor Debian
 ↓
JSON
 ↓
Pandas
 ↓
CSV
 ↓
Contagem e arquivo TXT final
```

## Aprendizados demonstrados

- Leitura e gravação de arquivos com Python
- Consumo de API REST com `requests`
- Integração com LLM local
- Geração e leitura de JSON
- Manipulação de listas e dicionários
- Criação de DataFrame com Pandas
- Exportação e leitura de CSV
- Organização de um pipeline simples de processamento de dados

## Observação

Os resultados de tradução e classificação podem variar entre execuções, pois são produzidos por um modelo de linguagem.

## Autor

Eduardo Rabelo
