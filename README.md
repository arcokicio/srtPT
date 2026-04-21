# 🎬 Tradutor de Legendas Local com IA (Ollama)

Este é um script em Python desenvolvido para traduzir arquivos de legenda (`.srt`) de forma automática utilizando uma Inteligência Artificial rodando localmente na sua máquina através do **Ollama**. 

Ele foi otimizado para não sobrecarregar a GPU com traduções óbvias, utilizando um filtro inteligente para tags de áudio comuns.

## ✨ Funcionalidades

* **Tradução Local:** Privacidade total e zero custo de API, usando modelos rodando na sua própria máquina.
* **Filtro Inteligente:** Tags comuns como `[Music]` ou `[Silence]` são traduzidas instantaneamente via código, poupando processamento da GPU.
* **Resiliência:** Se a IA falhar em algum bloco de texto, o script mantém a linha original em inglês e continua o processo sem quebrar.
* **Salvamento em Tempo Real:** O arquivo de saída é atualizado bloco a bloco. Se você precisar parar, não perde o que já foi traduzido.

## 🚀 Pré-requisitos

1.  [Python 3.x](https://www.python.org/) instalado.
2.  Biblioteca `requests` instalada (`pip install requests`).
3.  [Ollama](https://ollama.com/) instalado e rodando localmente.
4.  Um modelo de linguagem baixado no Ollama. O script usa o `translate:latest` por padrão, mas você pode alterar para modelos como `llama3`, `mistral`, etc.

## ⚙️ Como usar

1.  Coloque o arquivo de legenda original na mesma pasta do script (o padrão é `CS50X - c`).
2.  Abra o arquivo `script.py` e verifique a seção **CONFIGURAÇÕES** para ajustar os nomes dos arquivos e o modelo da IA, se necessário.
3.  Execute o script:
    ```bash
    python seu_script.py
    ```
4.  Acompanhe o progresso no terminal. Ao final, seu arquivo `legenda_ptbr.srt` estará pronto!

## 🛠️ Customização

Você pode adicionar novas tags automáticas no dicionário `TAGS_AUTOMATICAS` dentro do código para otimizar ainda mais o tempo de execução caso o seu vídeo tenha sons específicos frequentes.
