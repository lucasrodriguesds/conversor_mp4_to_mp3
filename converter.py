import subprocess
import sys
import shutil
from pathlib import Path

# Extensoes de video comuns do Teams
VIDEO_EXTENSIONS = {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".webm"}

def get_ffmpeg_path():
    """
    Tenta encontrar o ffmpeg na mesma pasta do executavel ou no PATH do sistema.
    """
    # Define a pasta onde o script/executavel esta rodando
    if getattr(sys, 'frozen', False):
        base_dir = Path(sys.executable).parent.resolve()
    else:
        base_dir = Path(__file__).parent.resolve()

    local_ffmpeg = base_dir / "ffmpeg.exe"
    
    if local_ffmpeg.exists():
        return str(local_ffmpeg)
    
    # Fallback para o PATH do sistema
    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg:
        return system_ffmpeg
        
    return None

def convert_folder(folder: Path, ffmpeg_path: str):
    """
    Converte arquivos de video na pasta especificada para MP3 com alta qualidade.
    """
    # Procura arquivos na pasta atual ou fornecida
    files = [f for f in folder.iterdir() if f.suffix.lower() in VIDEO_EXTENSIONS]

    if not files:
        print(f"Nenhum arquivo de video encontrado em: {folder.resolve()}")
        return

    # Cria pasta para saida para manter a organizacao
    output_dir = folder / "audios_convertidos"
    output_dir.mkdir(exist_ok=True)
    
    print(f"Encontrados {len(files)} arquivos para processar.")
    print(f"Os arquivos MP3 serao salvos em: {output_dir.resolve()}\n")

    for video in files:
        mp3_path = output_dir / (video.stem + ".mp3")

        if mp3_path.exists():
            print(f"Ja existe, pulando: {mp3_path.name}")
            continue

        print(f"Convertendo: {video.name} -> {mp3_path.name}")
        
        # ffmpeg: -vn (sem video), -acodec libmp3lame, -q:a 0 (qualidade VBR melhor)
        result = subprocess.run(
            [
                ffmpeg_path, "-y", "-i", str(video),
                "-vn", "-acodec", "libmp3lame", "-q:a", "0",
                str(mp3_path),
            ],
            capture_output=True, text=True,
        )

        if result.returncode != 0:
            print(f"Erro ao converter {video.name}: {result.stderr[-200:]}")
        else:
            print(f"OK: {mp3_path.name}")

if __name__ == "__main__":
    ffmpeg_path = get_ffmpeg_path()
    
    if not ffmpeg_path:
        print("Erro: ffmpeg.exe nao encontrado.")
        print("Por favor, coloque o 'ffmpeg.exe' na mesma pasta deste programa ou instale-o no sistema.")
        input("\nPressione Enter para sair...")
        sys.exit(1)

    # Define a pasta onde o executavel esta rodando
    if getattr(sys, 'frozen', False):
        script_dir = Path(sys.executable).parent.resolve()
    else:
        script_dir = Path(__file__).parent.resolve()
        
    input_folder = script_dir / "Entrada"
    
    # Cria a pasta caso ela nao exista
    input_folder.mkdir(exist_ok=True)
    
    # Usa a pasta padrao
    convert_folder(input_folder, ffmpeg_path)
    
    input("\nPressione Enter para sair...")
