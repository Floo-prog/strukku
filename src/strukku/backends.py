"""Vision backends. All inference is local; no cloud calls.

- MockBackend: deterministic canned answers keyed by sample id, for tests/demo
  on machines without the model. Clearly labelled, never presented as model output.
- TransformersBackend: qvac/VisionPsy2-850M via Hugging Face Transformers,
  following the official example (image before question, enable_thinking=False).
  Requires: pip install -r requirements-model.txt  (transformers>=5.9, torch>=2.4)
- LlamaServerBackend: local llama.cpp `llama-server` (GGUF + mmproj) exposing an
  OpenAI-compatible endpoint on 127.0.0.1. See README for the exact commands
  from the official qvac-visionpsy2 repository.
"""
from __future__ import annotations
import base64, json, os, urllib.request
from pathlib import Path

PROMPT = (
    "Read this receipt image. Reply with ONLY a JSON object, no markdown, with keys: "
    '"merchant" (string or null), "date" (string or null), '
    '"items" (list of {"name": string, "qty": number, "unit_price": number, "line_total": number}), '
    '"subtotal" (number or null), "tax" (number or null), "discount" (number or null), '
    '"total" (number or null), "currency" (string). '
    "Use plain numbers without thousand separators. If a field is unreadable, use null. "
    "Do not invent items that are not visible."
)

class MockBackend:
    name = "mock (NOT VisionPsy2 — canned answers for tests/demo)"
    def __init__(self, answers_path: str | Path):
        self.answers = json.loads(Path(answers_path).read_text())
    def ask(self, image_path: str | Path, prompt: str = PROMPT) -> str:
        key = Path(image_path).stem
        if key not in self.answers:
            raise KeyError(f"No canned answer for sample '{key}'")
        return self.answers[key]

class TransformersBackend:
    name = "qvac/VisionPsy2-850M via Transformers (local)"
    def __init__(self, model_id: str = "qvac/VisionPsy2-850M"):
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor
        self.torch = torch
        self.processor = AutoProcessor.from_pretrained(model_id)
        self.model = AutoModelForImageTextToText.from_pretrained(
            model_id, dtype=torch.bfloat16, device_map="auto")
    def ask(self, image_path: str | Path, prompt: str = PROMPT) -> str:
        messages = [{"role": "user", "content": [
            {"type": "image", "url": str(image_path)},
            {"type": "text", "text": prompt},
        ]}]
        inputs = self.processor.apply_chat_template(
            messages, add_generation_prompt=True, tokenize=True,
            return_dict=True, return_tensors="pt", enable_thinking=False,
        ).to(self.model.device)
        out = self.model.generate(**inputs, max_new_tokens=512, do_sample=False)
        return self.processor.decode(
            out[0, inputs["input_ids"].shape[1]:], skip_special_tokens=True)

class LlamaServerBackend:
    name = "qvac/VisionPsy2-850M-GGUF via local llama-server"
    def __init__(self, base_url: str | None = None):
        self.base_url = (base_url or os.environ.get(
            "LLAMA_SERVER_URL", "http://127.0.0.1:8080")).rstrip("/")
    def ask(self, image_path: str | Path, prompt: str = PROMPT) -> str:
        data = base64.b64encode(Path(image_path).read_bytes()).decode()
        ext = Path(image_path).suffix.lower().lstrip(".") or "png"
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
        payload = {
            "messages": [{"role": "user", "content": [
                {"type": "image_url",
                 "image_url": {"url": f"data:{mime};base64,{data}"}},
                {"type": "text", "text": prompt},
            ]}],
            "temperature": 0, "max_tokens": 512,
        }
        req = urllib.request.Request(
            f"{self.base_url}/v1/chat/completions",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as resp:
            body = json.loads(resp.read())
        return body["choices"][0]["message"]["content"]

def make_backend(kind: str, **kw):
    return {"mock": MockBackend, "transformers": TransformersBackend,
            "llama": LlamaServerBackend}[kind](**kw)
