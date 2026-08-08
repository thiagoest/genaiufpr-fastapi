# 🧬 API de Geração de Embeddings Vetoriais (GenAI UFPR)

Uma API leve, robusta e eficiente desenvolvida em FastAPI e Sentence-Transformers para converter dados textuais em representações matemáticas densas ($v \in \mathbb{R}^d$), servindo como alicerce para aplicações de Inteligência Artificial Generativa e Buscas Semânticas (RAG).

🛠️ Detalhes Técnicos da Implementação

A aplicação foi estruturada focando em performance, simplicidade de deploy e baixo consumo de recursos computacionais:
-  Framework Web: FastAPI, escolhido por sua alta performance assíncrona, validação automática de dados via Pydantic e geração nativa de documentação interativa (Swagger UI).

- Motor de Embeddings: Biblioteca ```sentence-transformers```, utilizando pré-treinamento otimizado para CPU.

- Modelo Utilizado: ```all-MiniLM-L6-v2```. É um modelo compacto, rápido e altamente eficiente, que mapeia sentenças para um espaço vetorial denso de $384$ dimensões, ideal para tarefas de similaridade semântica.

- Servidor ASGI: Uvicorn para execução local e gerenciamento de recarregamento dinâmico (```--reload```).

## 📡 Endpoints e Formato de Resposta
POST /vetorizar
Recebe uma string de texto no corpo da requisição e retorna o vetor correspondente gerado pela rede neural.

Exemplo de Requisição (Request Body):
```JSON
{
  "texto": "Como fazer café?"
}
```
Exemplo de Resposta (Response Body):
```JSON
{
  "texto_original": "Como fazer café?",
  "dimensoes": 384,
  "embedding": [
    -0.0345, 0.0512, -0.1198, 
    // ... (total de 384 números decimais normalizados)
    0.0214
  ]
}
```
## 🚀 Como Executar o Projeto
#### Opção 1: Executando Localmente (Desenvolvimento)

1. Clonar o Repositório
``` bash
git clone https://github.com/SEU_USUARIO/genaiufpr-fastapi.git
cd genaiufpr-fastapi
```
2. Criar e Ativar o Ambiente Conda
``` bash
conda env create -f environment.yml
conda activate api_vetorial
```
3. Rodar o Servidor Local
``` bash
uvicorn app:app --reload
```

#### Opção 2: Executando via Docker
Se você possui o Docker instalado, todo o ambiente e as bibliotecas pesadas (PyTorch e modelos de IA) serão empacotados automaticamente dentro de um contêiner, sem alterar sua máquina local.

1. Construir a Imagem Docker

(Certifique-se de estar na pasta raiz do projeto onde está o ```Dockerfile```)

``` bash 
docker build -t api-vetorial
```
2. Rodar o Contêiner
``` bash
docker run -p 8000:8000 api-vetorial
```


## 🧪 Testando a API

Independentemente da opção escolhida, abra o navegador e acesse a documentação interativa:
👉 http://127.0.0.1:8000/docs


- Clique na rota POST /vetorizar.

- Clique em "Try it out".

- Insira o seu texto e clique em "Execute".

Desenvolvido como parte do programa de especialização em GenAI da UFPR.