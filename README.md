# 🤖 SHL GenAI Assessment — Intelligent AI-Powered Application  

### 🧠 Scalable Generative AI System with Clean Architecture & Deployment Readiness  

**Author:** Sindhu Kodati  
**Bachelor of Technology — Computer Science and Engineering**  
**SR University**  
📧 *sindhukodati08@gmail.com*  

---

## 🚀 Overview  

**SHL GenAI Assessment** is a unified **Generative AI–based application** designed to demonstrate practical AI integration, clean software engineering practices, and deployment readiness.  

The system showcases the ability to build an **end-to-end AI-powered solution** with a focus on **modularity, scalability, and usability**, aligned with industry expectations for modern AI applications.

---

## 🧩 Features  

✅ **AI-Powered Responses** – Uses LLM-based models to generate intelligent outputs  
🖥️ **Interactive UI** – Built with Streamlit for an intuitive user experience  
🧠 **Modular Architecture** – Clean separation of logic, UI, and configuration  
⚙️ **Configurable & Extensible** – Easy to extend with new AI features  
🐳 **Dockerized Deployment** – Fully containerized for reproducibility  
📦 **Production-Ready Setup** – Structured for real-world deployment scenarios  

---

## ⚙️ Tech Stack  

| Category | Tools / Technologies |
|--------|---------------------|
| **Frontend** | Streamlit |
| **Backend** | Python |
| **AI / ML** | LLM-based models |
| **Data Handling** | Pandas, NumPy |
| **Containerization** | Docker |
| **Version Control** | Git, GitHub |

---

## 🧠 System Design — Modular Pipeline  

The **SHL GenAI System** follows a **modular and layered architecture** designed to ensure **clarity, scalability, and maintainability**.  
It is organized into **four core layers** — **Input**, **Processing**, **AI Logic**, and **Output**.

---

### 🔹 1. Input Layer  
- Accepts structured or unstructured user input through the Streamlit UI.  
- Performs basic validation and formatting before processing.  

---

### 🔹 2. Processing Layer  
- Cleans and preprocesses input data.  
- Handles transformations and prepares prompts or data structures for AI models.  

---

### 🔹 3. AI Logic Layer  
- Integrates LLM-based models for intelligent response generation.  
- Ensures prompt consistency and controlled output formatting.  
- Designed for easy replacement or extension of AI models.  

---

### 🔹 4. Output Layer  
- Displays AI-generated results in a clean, interactive Streamlit interface.  
- Ensures readability and usability for end users.  

---

## 🧪 Results & Discussion  

✅ Demonstrated **end-to-end AI application development**  
✅ Maintained **clean, readable, and modular code structure**  
✅ Achieved **smooth UI interaction** with real-time responses  
✅ Ensured **deployment reproducibility** using Docker  

This project successfully reflects practical GenAI usage aligned with assessment expectations.

---

## 📦 Installation  

### 1️⃣ Clone the Repository  
```bash
git clone https://github.com/sindhukodati/shl-genai-assessment.git
cd shl-genai-assessment
```
## 2️⃣ Create Virtual Environment (Optional)
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

## 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

## Run with Streamlit
```bash
streamlit run streamlit_app.py
```

## Run with Docker
```bash
docker build -t shl-genai .
docker run -p 8501:8501 shl-genai
```

## Open in Browser
👉 http://localhost:8501

---
## 🔗 Useful Links

- **GitHub Repository:** https://github.com/sindhukodati/shl-genai-assessment  
- **Streamlit Documentation:** https://docs.streamlit.io  
- **Docker Documentation:** https://docs.docker.com  
- **Python Documentation:** https://docs.python.org/3/  

---
## 🗂️ Project Structure
```text
shl-genai-assessment/
│
├── app/                 # Core application logic
├── frontend/            # UI / Streamlit components
├── streamlit_app.py     # Main Streamlit entry file
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker configuration
├── README.md            # Project documentation
└── .gitignore
```

---

## 📏 Rules & Guidelines

- This project represents **original work** created for assessment purposes.
- Do not expose API keys or sensitive credentials.
- Follow Python and Streamlit best practices when modifying code.
- Use Docker or virtual environments for consistent execution.
- Intended strictly for **learning and evaluation purposes**.

---

## 📚 Future Enhancements

- 🚀 Add advanced prompt optimization techniques
- 🧠 Integrate multiple LLM providers
- 📊 Add logging and monitoring
- 🌐 Deploy to cloud platforms (AWS / GCP / Hugging Face Spaces)

---

## 👏 Acknowledgements

This project reflects best practices in **Generative AI application development**, combining **AI, software engineering, and deployment workflows**.

Special thanks to the **open-source community** and AI research contributors for enabling modern GenAI systems.

---

## 📜 License

This project is **open-source** and available under the **MIT License**.
