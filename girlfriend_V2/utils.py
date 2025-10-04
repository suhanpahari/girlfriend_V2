import os
import requests
from tqdm import tqdm
import shutil

def ensure_model_exists() -> str:
    """
    Downloads TinyLlama GGUF model automatically if not found.
    Returns the local file path.
    """
    model_dir = os.path.join(os.path.dirname(__file__), "model")
    os.makedirs(model_dir, exist_ok=True)
    model_path = os.path.join(model_dir, "tinyllama.gguf")

    if not os.path.exists(model_path):
        url = (
            "https://huggingface.co/TheBloke/"
            "TinyLlama-1.1B-Chat-GGUF/resolve/main/"
            "tinyllama-1.1b-chat.Q4_K_M.gguf"
        )
        print("🔽 Downloading TinyLlama model (~700MB)...")

        response = requests.get(url, stream=True)
        total = int(response.headers.get("content-length", 0))
        with open(model_path, "wb") as file, tqdm(
            desc="Downloading",
            total=total,
            unit="B",
            unit_scale=True,
            unit_divisor=1024,
        ) as bar:
            for chunk in response.iter_content(chunk_size=8192):
                size = file.write(chunk)
                bar.update(size)
        print("✅ Model download complete.")
    return model_path

def remove_model_files():
    """Deletes the downloaded model folder."""
    model_dir = os.path.join(os.path.dirname(__file__), "model")
    if os.path.exists(model_dir):
        shutil.rmtree(model_dir, ignore_errors=True)
        print("🗑️  Model files removed.")
    else:
        print("No downloaded model found.")