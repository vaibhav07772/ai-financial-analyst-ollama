# ai-financial-analyst-ollama
Offline AI-powered startup investment analyzer using Ollama, RAG, and multi-agent architecture. Evaluates startups based on LTV/CAC ratio, risk analysis, and intelligent decision-making without any API cost.

# 💰 AI Financial Analyst (Offline - Ollama + RAG + Multi-Agent)

An AI-powered startup investment analysis system that works **fully offline** using **Ollama (LLMs)**, **RAG (Retrieval-Augmented Generation)**, and a **Multi-Agent architecture** to generate intelligent investment decisions.

---

## 🚀 Features

- 📊 LTV/CAC Ratio Calculation (Unit Economics)
- 🤖 Multi-Agent AI System (CrewAI)
- 🔍 RAG-based Market Insights using CSV dataset
- 🧠 Smart Investment Decision:
  - ✅ INVEST
  - ❌ NOT INVEST
  - ⚠️ MAYBE INVEST
- 💻 Interactive UI using Streamlit
- 🔒 Fully Offline (No API required)

---

## 🧠 How It Works

### 1️⃣ User Input
User provides:
- Startup Name
- Revenue (₹/month)
- CAC (Customer Acquisition Cost)
- LTV (Lifetime Value)

---

### 2️⃣ Financial Metric
The system calculates:

**LTV/CAC Ratio = LTV ÷ CAC**

---

### 3️⃣ RAG (Retrieval-Augmented Generation)

- Loads startup dataset (CSV)
- Converts text into embeddings
- Stores vectors using FAISS
- Retrieves similar startup data for context

---

### 4️⃣ Multi-Agent Processing

| Agent | Role |
|------|------|
| Research Agent | Startup & market analysis |
| Financial Agent | Unit economics evaluation |
| Risk Agent | Risk identification |
| Decision Agent | Final investment decision |

---

### 5️⃣ Final Output

LTV/CAC Ratio: 2.0

Analysis:

Moderate performance
Needs optimization

Risks:

Low margins
Competition

Final Decision:
⚠️ MAYBE INVEST

Reason: Needs improvement before scaling


---

## 📁 Project Structure


ai-financial-analyst-ollama/
│
├── app.py
├── agents.py
├── tasks.py
├── crew.py
├── rag.py
├── requirements.txt
└── startup_funding.csv


---

## ⚙️ Installation & Setup

### 1. Clone Repository
```bash
git clone https://github.com/vaibhav07772/ai-financial-analyst-ollama.git
cd ai-financial-analyst-ollama

2. Create Environment
conda create -n myans python=3.10
conda activate myans

3. Install Requirements
pip install -r requirements.txt

4. Install Ollama
Download and install from: https://ollama.com

5. Pull Model
ollama pull llama3

6. Run Application
streamlit run app.py

📊 Decision Logic
LTV/CAC Ratio	Decision
> 3	✅ INVEST
1 – 3	⚠️ MAYBE INVEST
< 1	❌ NOT INVEST

💡 Example
LTV	CAC	Ratio	Decision
3000	500	6.0	✅ INVEST
1600	800	2.0	⚠️ MAYBE
1000	1500	0.66	❌ NOT INVEST


🔥 Tech Stack
Python
Streamlit
CrewAI
Ollama (Local LLM)
FAISS (Vector Database)
Pandas

🔮 Future Improvements
📊 Graph Visualization (Revenue vs CAC)
📄 PDF Report Generation
📁 Upload Custom Dataset
🤖 Chatbot Interface
👨‍💻 Author

Vaibhav Singh
Aspiring NLP Engineer & Data Scientist 🚀

