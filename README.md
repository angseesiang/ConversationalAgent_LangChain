# 🤖 Conversational Agent (GPT-2 + Flask + LangChain)

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](#)
[![Flask](https://img.shields.io/badge/Flask-lightgrey)](#)
[![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-green)](#)
[![LangChain](https://img.shields.io/badge/LangChain-Integration-orange)](#)
[![PyTorch](https://img.shields.io/badge/PyTorch-red)](#)

This project implements a **conversational AI chatbot** using **GPT-2** with  
Hugging Face Transformers, LangChain integration, and a Flask web interface.  

The app provides:  
- A **Flask backend API** for handling chat requests.  
- A **responsive web interface** (`index.html`, `styles.css`, `scripts.js`) for interaction.  
- Simple **session-based memory** for conversational context.  

---

## 📖 Project Structure

- `app.py` – Flask backend serving GPT-2 responses  
- `index.html` – Chat UI template  
- `styles.css` – CSS for chat interface styling  
- `scripts.js` – Frontend JavaScript for handling user input & responses  
- `requirements.txt` – Python dependencies  
- `readme.md` – Project documentation  

---

## 🚀 Getting Started

### 1) Clone this repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2) Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Run the Flask application

```bash
python app.py
```

The app will start at:

👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 💻 Usage

- Open the app in your browser.  
- Type a message into the chat input field.  
- The assistant (powered by GPT-2) will generate and display a response.  

### Example Interaction

```
User: Hello, how are you?
Assistant: I'm very happy to have met your expectations. And thank you for coming here today! It's been an incredible journey in our company and we hope that it will inspire others who want to take their own lives or do something similar on a daily basis
```

⚠️ **Disclaimer:** The response above is an **unedited raw output** from GPT-2.  
Because GPT-2 is not safety-aligned, it may generate **inappropriate, unsafe, or nonsensical content**.  
This project is for **educational and experimental purposes only**.  

---

## 🛠️ Requirements

- Python 3.9+  
- Flask  
- LangChain  
- Hugging Face Transformers  
- PyTorch  
- SentencePiece  
- Accelerate  

All dependencies are listed in `requirements.txt`.

---

## 📌 Notes

- The chatbot uses **GPT-2** (`gpt2`) by default.  
- If a GPU is available, it will automatically be used; otherwise, it falls back to CPU.  
- A lightweight session memory stores recent exchanges for context.  
- Frontend is styled with custom CSS and communicates with Flask via Fetch.

---

## 📜 License

This project is for **educational purposes only**.
