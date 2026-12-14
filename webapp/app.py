import os, sys, json, time, urllib.request, urllib.parse
import torch
from flask import Flask, request, jsonify, send_from_directory
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

ROOT = os.path.dirname(os.path.abspath(__file__))
torch.set_num_threads(max(1, (os.cpu_count() or 4) // 2))
app = Flask(__name__)

MODELS = {
    "nllb-600m": "facebook/nllb-200-distilled-600M",
    "nllb-1.3b": "facebook/nllb-200-distilled-1.3B",
    "m2m100": "masakhane/m2m100_418M_fon_fr_rel_news",
    "google": None,
}
_loaded = {"key": None, "tok": None, "model": None}


def get_model(key):
    if _loaded["key"] == key and _loaded.get("model") is not None:
        return _loaded["tok"], _loaded["model"]
    _loaded["model"] = None
    import gc; gc.collect()
    mid = MODELS[key]
    name = mid.lower()
    tok = AutoTokenizer.from_pretrained(mid)
    dtype = torch.bfloat16 if any(s in name for s in ("3b", "7b")) else torch.float32
    model = AutoModelForSeq2SeqLM.from_pretrained(mid, dtype=dtype).eval()
    _loaded.update(key=key, tok=tok, model=model)
    return tok, model


def translate_hf(key, text):
    tok, model = get_model(key)
    name = MODELS[key].lower()
    kwargs = {}
    if "nllb" in name:
        tok.src_lang = "fon_Latn"; tok.tgt_lang = "fra_Latn"
        bos = tok.convert_tokens_to_ids("fra_Latn")
        if bos is not None and bos >= 0:
            kwargs["forced_bos_token_id"] = bos
        enc = tok(text, return_tensors="pt", padding=True, truncation=True, max_length=256)
    elif "m2m100" in name:
        enc = tok(text, return_tensors="pt", padding=True, truncation=True, max_length=256)
        bos = tok.convert_tokens_to_ids("__fra__")
        if bos is not None and bos >= 0:
            kwargs["forced_bos_token_id"] = bos
    else:
        enc = tok(text, return_tensors="pt", padding=True, truncation=True, max_length=256)
    with torch.no_grad():
        out = model.generate(**enc, max_new_tokens=160, do_sample=False, **kwargs)
    return tok.decode(out[0], skip_special_tokens=True)


def translate_google(text):
    q = urllib.parse.quote(text)
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=fon&tl=fr&dt=t&q={q}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=30).read())
    return "".join(seg[0] for seg in data[0] if seg[0])


@app.route("/")
def index():
    return send_from_directory(ROOT, "index.html")


@app.route("/api/models")
def models():
    return jsonify({"models": [
        {"id": "nllb-1.3b", "label": "NLLB-200 1.3B (open, CC-BY-NC)", "local": True},
        {"id": "nllb-600m", "label": "NLLB-200 600M (open, CC-BY-NC, rapide)", "local": True},
        {"id": "m2m100", "label": "Masakhane M2M-100 418M (fine-tuné)", "local": True},
        {"id": "google", "label": "Google Translate (endpoint gratuit)", "local": False},
    ]})


@app.route("/api/translate", methods=["POST"])
def translate():
    body = request.get_json(force=True)
    text = (body.get("text") or "").strip()
    key = body.get("model") or "nllb-600m"
    if not text:
        return jsonify({"error": "texte vide"}), 400
    if key not in MODELS:
        return jsonify({"error": "modèle inconnu"}), 400
    t0 = time.time()
    try:
        pred = translate_google(text) if key == "google" else translate_hf(key, text)
        return jsonify({"pred": pred, "model": key, "sec": round(time.time() - t0, 2)})
    except Exception as e:
        return jsonify({"error": str(e)[:300]}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8765, debug=False)
