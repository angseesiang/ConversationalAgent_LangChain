from flask import Flask, request, jsonify, render_template, session
from transformers import GPT2LMHeadModel, GPT2Tokenizer, pipeline
from langchain_huggingface import HuggingFacePipeline  # new home for this class
import torch
import uuid

app = Flask(__name__)
app.secret_key = "change-this-secret"  # required for Flask session cookies

# ---------- Model / pipeline ----------
model_name = "gpt2"

tokenizer = GPT2Tokenizer.from_pretrained(model_name)
# ensure pad token exists to avoid warnings with generation
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

model = GPT2LMHeadModel.from_pretrained(model_name)

# Use GPU if available, else CPU (-1). If you want to force CPU, set device=-1.
device = 0 if torch.cuda.is_available() else -1

generation_pipeline = pipeline(
    task="text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=50,
    temperature=0.7,
    top_p=0.9,
    repetition_penalty=1.2,
    device=device,  # -1: CPU, 0: first GPU
)

# Wrap in LangChain's HF pipeline LLM
llm = HuggingFacePipeline(pipeline=generation_pipeline)

# ---------- Very simple per-session chat memory ----------
# We concatenate a short transcript into a single prompt for a text model like GPT-2.
stores: dict[str, list[str]] = {}  # session_id -> ["User: ...", "Assistant: ...", ...]

def get_sid() -> str:
    if "sid" not in session:
        session["sid"] = str(uuid.uuid4())
    return session["sid"]

# ---------- Routes ----------
@app.route("/")
def home():
    get_sid()  # ensure a session exists
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    sid = get_sid()
    convo = stores.setdefault(sid, [])

    # Build a simple prompt suitable for a text-generation model
    # Keep the history short to avoid context bloat
    recent = convo[-8:] if len(convo) > 8 else convo
    transcript = "\n".join(recent + [f"User: {user_message}", "Assistant:"])
    try:
        # IMPORTANT: pass a STRING to the LLM (not a dict)
        raw = llm.invoke(transcript)
        reply = raw if isinstance(raw, str) else str(raw)
        # Trim any leading prompt echoes if present
        reply = reply.strip()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    # Save compact turns
    convo.append(f"User: {user_message}")
    convo.append(f"Assistant: {reply}")

    return jsonify({"response": reply})

if __name__ == "__main__":
    print(f"Device set to use {'cuda:0' if device == 0 else 'cpu'}")
    app.run(debug=True)

