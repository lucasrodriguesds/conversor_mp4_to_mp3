# Conversor de Vídeo para Áudio (Teams)

Este projeto foi desenvolvido para automatizar a conversão de arquivos de vídeo (gravações de reuniões do Teams) para arquivos de áudio (.mp3), visando preparar o material para posterior transcrição.

## Como funciona

O projeto utiliza um script Python que automatiza o uso do `ffmpeg`. O fluxo de trabalho é:

1. O script processa exclusivamente os arquivos de vídeo (.mp4, .mkv, .mov, .avi, .wmv, .webm) contidos na pasta chamada `Entrada`, localizada no mesmo diretório do executável.
   - Caso a pasta não exista, o script a criará automaticamente na primeira execução.
2. Ele cria uma subpasta chamada `audios_convertidos` dentro da pasta `Entrada` para manter a organização dos arquivos.
3. Para cada arquivo encontrado, ele executa o `ffmpeg` para extrair o áudio e convertê-lo para MP3.
4. O processo é otimizado para lidar com arquivos grandes (como gravações de 4GB) através de streaming, evitando o carregamento total do arquivo na memória RAM.

## Como foi criado

O projeto foi criado utilizando:
*   **Linguagem:** Python 3.13.
*   **Bibliotecas:** `subprocess` (para executar comandos no sistema), `pathlib` (para manipulação de caminhos de arquivos), `sys` (para argumentos de linha de comando).
*   **Empacotamento:** O script `converter.py` foi transformado em um arquivo executável (.exe) utilizando o **PyInstaller** com o parâmetro `--onefile` para garantir que o usuário precise apenas do arquivo .exe para executar a tarefa.

## Parâmetros utilizados no FFmpeg

No script `converter.py`, utilizamos os seguintes parâmetros no comando `ffmpeg` para garantir alta qualidade e eficiência:

*   `-y`: Sobrescreve arquivos de saída existentes sem solicitar confirmação.
*   `-i`: Especifica o arquivo de entrada.
*   `-vn`: Desativa o fluxo de vídeo (o comando foca apenas no áudio).
*   `-acodec libmp3lame`: Define o codec de áudio como LAME (padrão para MP3).
*   `-q:a 0`: Define a qualidade do áudio com Variable Bitrate (VBR) no nível 0, o que proporciona a **qualidade mais alta possível** para o encoder LAME, garantindo que a transcrição final seja o mais precisa possível.
