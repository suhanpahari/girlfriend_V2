from llama_cpp import Llama
from .modes import MODES
from .utils import ensure_model_exists

class GirlfriendV2:
    def __init__(self, mode="friendly"):
        model_path = ensure_model_exists()
        self.llm = Llama(model_path=model_path, n_ctx=2048, n_threads=4)
        self.system_prompt = "You are a caring and helpful conversational partner."
        self.mode = MODES.get(mode, MODES["friendly"])

    def chat(self, msg: str) -> str:
        prompt = f"{self.system_prompt}\nMode: {self.mode}\nUser: {msg}\nAI:"
        out = self.llm(prompt, max_tokens=128, stop=["User:"], echo=False)
        return out["choices"][0]["text"].strip()

    def set_mode(self, mode: str):
        if mode in MODES:
            self.mode = MODES[mode]
