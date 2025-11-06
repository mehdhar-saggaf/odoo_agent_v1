def is_audio(filename: str) -> bool:
    return any(filename.lower().endswith(ext) for ext in ['.wav', '.mp3', '.m4a', '.ogg'])
