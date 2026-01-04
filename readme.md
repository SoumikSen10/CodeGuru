```markdown
# MultiLang Code Assistant (Local LLM)

A lightweight, locally hosted code assistant built using **Gradio** and **Ollama**, allowing users to interact with a code-focused Large Language Model (LLM) through a simple web interface.  
The application runs entirely on the local machine, ensuring privacy, low latency, and offline usability.

---

## 🚀 Features

- 🔹 Local LLM inference using Ollama  
- 🔹 Web-based UI powered by Gradio  
- 🔹 Supports multi-turn prompts with limited context memory  
- 🔹 No cloud APIs or external dependencies  
- 🔹 Designed to run on constrained systems (8 GB RAM)

---

## 🧠 Model Used

- **codeguru** (Ollama model)
- Internally based on Gemma architecture with code-focused fine-tuning
- Optimized for local code generation and reasoning tasks

> The model choice balances performance and system constraints for stable local inference.

---

## 🛠️ Tech Stack

- **Python**
- **Gradio** – frontend UI
- **Ollama** – local LLM runtime
- **Requests** – API communication

---

## 📂 Project Structure

```

MultiLang_CodeAssistant_CodeLama/
│
├── app.py              # Main Gradio application
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation

````

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/MultiLang_CodeAssistant_CodeLama.git
cd MultiLang_CodeAssistant_CodeLama
````

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Install & Run Ollama

Download and install Ollama from:

```
https://ollama.com
```

Pull the required model:

```bash
ollama pull codeguru
```

Start Ollama:

```bash
ollama serve
```

---

## ▶️ Running the Application

```bash
python app.py
```

The app will be available at:

```
http://127.0.0.1:7860
```

---

## 🧩 How It Works

1. User enters a prompt via the Gradio UI
2. The prompt is sent to the local Ollama API
3. The LLM generates a response based on recent prompt context
4. The response is displayed in the web interface

To avoid memory issues, only the **last 5 prompts** are retained in context.

---

## ⚠️ System Requirements

* **Minimum RAM:** 8 GB
* **Recommended RAM:** 16 GB for larger models
* **OS:** Windows / Linux / macOS
* **Python:** 3.9+

---

## 📌 Use Cases

* Local code generation and debugging
* Offline AI experimentation
* Learning LLM integration
* Resume and portfolio project

---

## 🔮 Future Enhancements

* Chat-style UI
* Model selection dropdown
* Streaming responses
* Reset conversation button
* Dockerized deployment



