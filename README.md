# LangChain Agentic Calculator App

This is a **web-based application (app)** built using **Streamlit and LangChain** to demonstrate agentic tool execution with structured inputs.

⚠️ This project is **not a static website**.  
It is an **interactive application** that runs on a local/server runtime and performs real-time computations based on user input.

---

## 📱 Application, Not a Website

Although the app runs in a browser, it is **technically an application**, not a traditional website.

**Why this is an app:**
- Runs on a Python runtime (backend logic required)
- Executes business logic dynamically
- Uses LangChain tools for computation
- Requires environment setup and dependencies
- Provides interactive, stateful behavior

Unlike websites (HTML/CSS only), this app **cannot run without a backend process**.

---

## 🧠 What This App Does

The application takes:
- **3 numeric inputs**
- **2 operations** (`add`, `subtract`, `multiply`, `divide`)

Execution flow:
Step 1: result1 = operation1(number1, number2)
Step 2: result2 = operation2(result1, number3)


All calculations are executed using **LangChain StructuredTools**, ensuring deterministic and reliable results.

---

## 🏗 Technology Stack

- **Python**
- **Streamlit** (UI framework)
- **LangChain** (tool abstraction & execution)
- **Pydantic** (structured input validation)
