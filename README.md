# Complete Generative AI & LangChain Course Roadmap

Yeh repository **Generative AI & LangChain Ecosystem** ke poore course ka step-by-step roadmap aur study notes store karti hai — jisme **Python**, **Deep Learning for NLP**, **Transformers**, **LangChain**, **RAG**, **Fine-Tuning**, **Cloud Deployment (AWS & NVIDIA NIM)**, aur **Multi-Agent Systems (CrewAI)** ke saath **13+ End-to-End Projects** cover honge.

---

## Learning Flow (Course kaise aage badhega)

```mermaid
flowchart TD
    M1["1. Python Programming (Basics to Advanced) | 20 Dec 2026 – In Progress"] --> M2["2. Deep Learning for NLP (RNN, LSTM, GRU) | Pending"]
    M2 --> M3["3. Transformers, BERT & GenAI Basics | Pending"]
    M3 --> M4["4. LLMs & Inference (OpenAI, Llama 3, Gemma 2, Groq) | Pending"]
    M4 --> M5["5. LangChain Ecosystem (RAG, Vector DB, Agents) | Pending"]
    M5 --> M6["6. UI & Free Deployment (Streamlit) | Pending"]
    M6 --> M7["7. LLM Fine-Tuning (Quantization, LoRA, QLoRA) | Pending"]
    M7 --> M8["8. Cloud GenAI & Multi-Agents (AWS, NVIDIA NIM, CrewAI) | Pending"]
```

---

## Detailed Course Roadmap (Module-by-Module)

### Module 1: Python Programming (Basics to Advanced)
AI aur LLMs shuru karne se pehle Python ki strong foundation banana (beginner se advanced level tak):
- **Core Python:** Setup, Syntax, Variables, Control Flow, Functions, File Operations, aur OOP (Inheritance, etc.)
- **Data Libraries:** `NumPy`, `Pandas`

---

### Module 2: Deep Learning for NLP (LLMs se pehle ki Foundation)
LLMs aur multimodal models samajhne se pehle NLP ke core architectures, math intuition aur interview concepts seekhna:
- **RNN (Recurrent Neural Networks):** Theoretical + practical intuition, aur purane RNN ki limitations
- **LSTM & GRU:** Pichhle variant ki problems solve karne ke liye LSTM aur GRU kaise aaye
- **Bidirectional RNN:** Dono directions se context samajhna
- **Encoder–Decoder Architecture:** Poori mathematical intuition (interviews ke liye bahut important)
- **Attention Mechanism:** Sequence models ki bottleneck problem kaise solve hoti hai

---

### Module 3: Transformers, BERT & GenAI Basics
Modern LLMs ke core building blocks aur Generative AI ki samajh:
- **Transformers & BERT:** Self-attention aur modern language architectures ki foundation
- **Generative AI Basics:** Generative AI kya hai aur isse kya-kya real-world problems solve ki ja sakti hain

---

### Module 4: LLMs & Fast Inference (Paid + Open-Source)
Dono tarah ke (**Paid** aur **Open-Source**) models ke saath kaam karna:
- **Paid / Proprietary Models:** OpenAI (`GPT-4`, `GPT-4 Turbo`, `OpenAI Embeddings`)
- **Open-Source Models:**
  - Google: `Gemma` / `Gemma 2`
  - Meta: `Llama 3` & `CodeLlama` (Code Assistant banane ke liye)
  - `Mistral` & `Hugging Face` ecosystem (open-source aur hosted models)
- **Fast Inference:** `Groq` **LPU Inference Engine** (yeh kya hai aur GPUs se fast kaise kaam karta hai)

---

### Module 5: LangChain Ecosystem & Real-World Applications
LangChain ki main libraries (`langchain-core`, `langchain-community`, aur LangChain Tools) ki madad se real-world AI apps banana:
- **Core Concepts:** Chains, Prompts, Chatbots with Chat Message History, Vector Databases, aur Retrieval
- **Real Projects & Agents:**
  - **RAG (Retrieval-Augmented Generation)** Applications
  - **AI Search Engine**
  - **Text Summarization** Applications
  - **AI Agents** (jaise **Chat with SQL Database** — text ke through database se baat karna)

---

### Module 6: UI & Free Deployment
- **Streamlit** framework se clean aur interactive GenAI web apps banana
- Sirf **free resources** ka use karke applications ko deploy karna (koi paid deployment nahi)

---

### Module 7: Open-Source LLMs ki Fine-Tuning (Google Colab)
**Google Colab** ke free resources par open-source LLMs ko customize aur fine-tune karna:
- **Quantization** (kam memory/GPU mein bade models chalana)
- **LoRA & QLoRA** techniques se open-source LLMs ko fine-tune karne ka hands-on experience

---

### Module 8: Cloud GenAI & Multi-Agents (AWS, NVIDIA NIM, CrewAI)
- **AWS GenAI Stack:**
  - **AWS Bedrock** (hosted open-source aur foundation models)
  - **AWS Lambda** & **API Gateway** (serverless GenAI APIs aur end-to-end projects)
  - **AWS SageMaker** (models ko deploy karna)
- **NVIDIA NIM:**
  - Cloud par hosted open-source models aur **LangChain** ke saath end-to-end projects banana
- **Multi-Agent Systems (CrewAI):**
  - **CrewAI** framework (apna independent framework, bina LangChain ke) se multi-agent AI applications banana, jahan ek se zyada AI agents milkar complex problems solve karte hain

---

## Tech Stack Ek Nazar Mein

| Category | Tools / Models / Frameworks |
| :--- | :--- |
| **Language & Data** | Python 3.12, Conda, NumPy, Pandas, Jupyter |
| **DL & NLP** | RNN, LSTM, GRU, Bi-RNN, Encoder–Decoder, Attention, Transformers, BERT |
| **LLMs & Platforms** | OpenAI (GPT-4 / Turbo, Embeddings), Gemma 2, Llama 3, CodeLlama, Mistral, Hugging Face, Groq (LPU) |
| **GenAI Frameworks** | LangChain (`langchain-core`, `langchain-community`, Tools), CrewAI |
| **UI & Deployment** | Streamlit, Free Hosting Resources |
| **Fine-Tuning** | Google Colab, Quantization, LoRA, QLoRA |
| **Cloud & Infra** | AWS Bedrock, AWS Lambda, API Gateway, AWS SageMaker, NVIDIA NIM |

---

## Progress Table

**`01_Basic_Python/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 001 | [001_Virtual_Environment_Setup.ipynb](./01_Basic_Python/001_Virtual_Environment_Setup.ipynb) | Virtual Environment, `python -m venv`, `virtualenv`, `conda create -p`, Comparison & Errors | 20 Dec 2026 | ✅ Done |
| 002 | [002_Syntax_and_Semantics.ipynb](./01_Basic_Python/002_Syntax_and_Semantics.ipynb) | Syntax & Semantics, Comments, Case Sensitivity, Indentation, Line Continuation, Dynamic Typing | 20 Dec 2026 | ✅ Done |
| 003 | [003_Variables.ipynb](./01_Basic_Python/003_Variables.ipynb) | Variables, Naming Conventions, Basic Types (`int`, `float`, `str`, `bool`), Type Conversion, Dynamic Typing, `input()` Calculator | 20 Dec 2026 | ✅ Done |
| 004 | [004_Data_Types.ipynb](./01_Basic_Python/004_Data_Types.ipynb) | Data Types Intro, `int`, `float`, `str` & Methods, `bool`, String + Int Typecasting Fix | 20 Dec 2026 | ✅ Done |
| 005 | [005_Operators.ipynb](./01_Basic_Python/005_Operators.ipynb) | Arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), Comparison (`==`, `!=`, `>`, `<`, `>=`, `<=`), Logical (`and`, `or`, `not`), Simple Calculator | 20 Dec 2026 | ✅ Done |

**`02_Python_Control_Flow/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 006 | [006_Conditional_Statements.ipynb](./02_Python_Control_Flow/006_Conditional_Statements.ipynb) | `if`, `if-else`, `if-elif-else`, Nested Conditionals, Table Creator, Calculator & Ticket Price | 20 Dec 2026 | ✅ Done |
| 007 | [007_Loops.ipynb](./02_Python_Control_Flow/007_Loops.ipynb) | `for` Loop & `range()`, String Loop, `while` Loop, `break`/`continue`/`pass`, Nested Loops, Sum & Prime Numbers | 20 Dec 2026 | ✅ Done |

**`03_Data_Structures_Using_Python/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 008 | [008_Lists.ipynb](./03_Data_Structures_Using_Python/008_Lists.ipynb) | Creating Lists, Indexing & Slicing, Modify, List Methods, `enumerate()`, List Comprehension | 20 Dec 2026 | ✅ Done |
| 009 | [009_Tuples.ipynb](./03_Data_Structures_Using_Python/009_Tuples.ipynb) | Creating Tuples, Indexing & Slicing, `+`/`*` Operations, Immutability, `count()`/`index()`, Packing/Unpacking, Nested Tuples | 22 Dec 2026 | ✅ Done |
| 010 | [010_Dictionaries.ipynb](./03_Data_Structures_Using_Python/010_Dictionaries.ipynb) | Creating Dicts, `[]`/`.get()`, Modify & `del`, Methods & Shallow `copy()`, Iteration, Nested Dicts, Comprehension, Frequency & Merge | 22 Dec 2026 | ✅ Done |
| 011 | [011_List_Real_World_Examples.ipynb](./03_Data_Structures_Using_Python/011_List_Real_World_Examples.ipynb) | To-Do List, Student Grades (`sum`/`max`/`min`), Inventory Manager, User Feedback Analyzer | 23 Dec 2026 | ✅ Done |

**`04_Functions_In_Python/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 012 | [012_Functions.ipynb](./04_Functions_In_Python/012_Functions.ipynb) | `def` & Docstring, Parameters, Default Parameters, `*args`, `**kwargs`, `return` (Single & Multiple) | 23 Dec 2026 | ✅ Done |
| 013 | [013_Functions_Examples.ipynb](./04_Functions_In_Python/013_Functions_Examples.ipynb) | Temperature Converter, Password Checker (`input()`), Shopping Cart (`₹`), Palindrome (`[::-1]`), Recursion Factorial, Word Frequency & Email Validator (`re`) | 23 Dec 2026 | ✅ Done |
| 014 | [014_Lambda_Functions.ipynb](./04_Functions_In_Python/014_Lambda_Functions.ipynb) | Lambda Syntax (`def` vs `lambda`), Single & Multiple Parameters, `map()` + `lambda` & Lazy Loading | 25 Dec 2026 | ✅ Done |
| 015 | [015_Map_Function.ipynb](./04_Functions_In_Python/015_Map_Function.ipynb) | `map()` Basics & Lazy Loading, `map()` + `lambda`, Multiple Iterables, Built-ins (`int`, `str.upper`), List of Dicts | 25–26 Dec 2026 | ✅ Done |
| 016 | [016_Filter_Function.ipynb](./04_Functions_In_Python/016_Filter_Function.ipynb) | `filter()` Basics & Lazy Loading, `filter()` + `lambda`, Multiple Conditions (`and`), List of Dicts | 26 Dec 2026 | ✅ Done |

**`05_Importing_Creating_Modules_And_Packages/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 017 | [017_Importing_Modules_and_Packages.ipynb](./05_Importing_Creating_Modules_And_Packages/017_Importing_Modules_and_Packages.ipynb) | `import math`, `dir()`/`help()`, Alias (`as`), `pip`/`numpy`, Custom Package (`__init__.py`), Sub-Packages & `test.py` | 26–27 Dec 2026 | ✅ Done |
| 018 | [018_Standard_Library_Overview.ipynb](./05_Importing_Creating_Modules_And_Packages/018_Standard_Library_Overview.ipynb) | `array`, `math`, `random`, `os` (`mkdir`/`makedirs`), `shutil`, `json`, `csv`, `datetime`, `time`, `re` | 27–29 Dec 2026 | ✅ Done |

**`06_File_Handling_In_Python/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 019 | [019_File_Operations.ipynb](./06_File_Handling_In_Python/019_File_Operations.ipynb) | Reading (`r`, `.read()`, `.strip()`), Writing/Appending (`w`, `a`, `writelines()`), Binary (`wb`, `rb`), `w+` & `seek(0)`, Copy & Word Count, Errors & Summary | 30 Dec 2026 | ✅ Done |

**`00_Test_Papers/`:**

| # | Notebook File | Topics Covered | Date (Milestone) | Status |
| :--- | :--- | :--- | :--- | :--- |
| 001 | [001_Basic_Python_Test_Paper.ipynb](./00_Test_Papers/001_Basic_Python_Test_Paper.ipynb) | Basic Python Test (`001`–`005`: 25 Questions across 5 Topics) | 26 Dec 2026 | ✅ Done |
| 002 | [002_Control_Flow_Test_Paper.ipynb](./00_Test_Papers/002_Control_Flow_Test_Paper.ipynb) | Control Flow Test (`006`–`007`: 30 Questions across 6 Topics) | 26 Dec 2026 | ✅ Done |
| 003 | [003_Data_Structures_Test_Paper.ipynb](./00_Test_Papers/003_Data_Structures_Test_Paper.ipynb) | Data Structures Test (`008`–`011`: 30 Questions across 6 Topics) | 26 Dec 2026 | ✅ Done |
| 004 | [004_Functions_Test_Paper.ipynb](./00_Test_Papers/004_Functions_Test_Paper.ipynb) | Functions Test (`012`–`016`: 25 Questions across 5 Topics) | 26 Dec 2026 | ✅ Done |
| 005 | [005_Modules_And_Standard_Library_Test_Paper.ipynb](./00_Test_Papers/005_Modules_And_Standard_Library_Test_Paper.ipynb) | Modules, Packages & Standard Library Test (`017`–`018`: 30 Questions across 6 Topics) | 29 Dec 2026 | ✅ Done |

---

## Local Environment Setup (Apne Laptop par Chalane ke liye)

```powershell
# 1. Conda environment banayein aur activate karein (Python 3.12)
conda create -p venv python=3.12 -y
conda activate .\venv

# 2. Jupyter Notebook kernel support install karein
pip install ipykernel
```

---

## Daily Study Tracker

**Total Study Days:** `9` &nbsp;|&nbsp; **Missed Days:** `2` &nbsp;|&nbsp; **Current Streak:** `2 Days`

`🟢 Done` &nbsp; `🔵 Active` &nbsp; `🔴 Missed` &nbsp; `⚪ Upcoming`

### Weekly View — Dec 2026 – Jan 2027 (Week 5)

| Mon 28 | Tue 29 | Wed 30 | Thu 31 | Fri 1 | Sat 2 | Sun 3 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🔴 Missed | 🟢 Done | 🟢 Done | ⚪ Upcoming | ⚪ Upcoming | ⚪ Upcoming | ⚪ Upcoming |

### Daily Log

| Date | Status | Topics Covered |
| :--- | :---: | :--- |
| `20-Dec-26` (Sun) | 🟢 Done | Virtual Environment Setup (`001`), Syntax & Semantics (`002`), Variables & Typecasting (`003`), Data Types (`004`), Operators (`005`), Conditional Statements (`006`), Loops (`007`), Lists (`008`: Indexing, Slicing, Methods, `enumerate()`, Comprehension) |
| `21-Dec-26` (Mon) | 🟢 Done | Lists (`008`: Slicing Train analogy aur `index()`/`count()` improvements) |
| `22-Dec-26` (Tue) | 🟢 Done | Tuples (`009`), Dictionaries (`010`: `[]`/`.get()`, Modify, Methods & Shallow `copy()`, Nested, Comprehension, Frequency & Merge) |
| `23-Dec-26` (Wed) | 🟢 Done | Lists Real-World Examples (`011`), Functions (`012`: `def`, Default Params, `*args`, `**kwargs`, `return`), Functions Real-World Examples (`013`: Temperature, Password, Cart `₹`, Palindrome, Recursion, Word Freq, Email) |
| `24-Dec-26` (Thu) | 🔴 Missed | — |
| `25-Dec-26` (Fri) | 🟢 Done | Lambda Functions (`014`: Syntax, Single/Multiple Params, `map()` & Lazy Loading) |
| `26-Dec-26` (Sat) | 🟢 Done | `map()` Function (`015`: Basics, `lambda`, Multiple Iterables, Built-ins `int`/`str.upper`, List of Dicts), `filter()` Function (`016`: Basics, `lambda`, Multiple Conditions `and`, List of Dicts), Practice Test Papers (`00_Test_Papers`: `001`–`004` for Modules `01`–`04`) |
| `27-Dec-26` (Sun) | 🟢 Done | Modules & Packages (`017`: `import math`, `dir()`/`help()`, `as` Alias, `pip`/`numpy`, Custom Package `__init__.py`, Sub-Packages & `test.py`) |
| `28-Dec-26` (Mon) | 🔴 Missed | — |
| `29-Dec-26` (Tue) | 🟢 Done | Standard Library Overview (`018`: `array`, `math`, `random`, `os`, `shutil`, `json`, `csv`, `datetime`, `time`, `re`), Test Paper (`00_Test_Papers`: `005` for Module `05`) |
| `30-Dec-26` (Wed) | 🟢 Done | File Handling in Python (`019`: Reading `r`/`.read()`/`.strip()`, Writing/Appending `w`/`a`/`writelines()`, Binary `wb`/`rb`, `w+` & `seek(0)`, Copy & Word Count, Errors & Summary) |
