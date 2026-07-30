# Guia de Distribuição Interna

Este documento orienta sobre como distribuir as ferramentas de conversão de áudio internamente na empresa com segurança e confiabilidade.

## 1. Empacotamento
As ferramentas foram criadas como executáveis `.exe` utilizando o PyInstaller. Para distribuir:
- **Inclua o `ffmpeg.exe`**: Para evitar problemas de falta de dependências nas máquinas dos funcionários, recomenda-se distribuir o `ffmpeg.exe` (versão oficial) junto com o executável da ferramenta na mesma pasta. O script já está configurado para buscar o `ffmpeg.exe` localmente.

## 2. Segurança e Confiança (Prevenção de alertas)
O Windows pode exibir avisos de segurança ("O Windows protegeu o seu computador") ao executar programas criados via PyInstaller.
- **Assinatura Digital**: A recomendação formal é assinar digitalmente o `.exe` usando um certificado de código (Code Signing Certificate) da empresa. Isso remove os avisos do Windows SmartScreen.
- **Transparência**: Sempre disponibilize o código-fonte (`converter.py`) ao lado do executável. Isso permite que a equipe de TI ou qualquer usuário audite o script e verifique que ele executa apenas a conversão, sem realizar ações maliciosas.

## 3. Distribuição
Evite meios públicos (e-mail direto, nuvem pública).
- **Repositório Interno**: Utilize o servidor de arquivos da empresa, rede interna ou canal seguro.
- **Instruções**: Acompanhe o envio do executável sempre com o arquivo `ComoUsar.txt` e, se possível, este guia para a equipe de TI.
