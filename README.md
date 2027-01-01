<div align="center">

# Python to Jarvis

**Building a personal voice-controlled AI assistant on Windows from scratch.**

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Building%20in%20Public-00B4D8?style=for-the-badge)](#roadmap)
[![Version](https://img.shields.io/badge/Version-v0.1-2EA043?style=for-the-badge)](#current-features)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![Last Commit](https://img.shields.io/github/last-commit/Suryansh0209/python-to-jarvis?style=for-the-badge&color=6E40C9)](https://github.com/Suryansh0209/python-to-jarvis/commits/main)

[Demo](#demo) •
[Features](#current-features) •
[Quick Start](#quick-start) •
[Roadmap](#roadmap) •
[Project Structure](#project-structure) •
[Contributing](#contributing) •
[Author](#author)

</div>

---

## Demo

<div align="center">

![Jarvis Terminal Demo](./assets/demo.png)

</div>

<details>
<summary>View sample terminal transcript</summary>

```text
===================================
   JARVIS v0.1 - System Online
===================================
Boss, apna naam batao: Suryansh

Welcome back, Suryansh! Ready to build something cool today.

Aaj kya karna hai?
1. Coding seekhna
2. Crypto / AI ideas explore karna
3. Bas timepass
4. Sci-fi 3D buildings design karna

Apna choice batyie (1/2/3/4): 1

Jarvis: Solid move, Suryansh! 1 line of code at a time — Jarvis v1 soon.
```

</details>

---

## Current Features

Built in [`jarvis.py`](./jarvis.py) with **zero external dependencies** (pure Python standard library):

- **Interactive CLI Startup:** Launches `JARVIS v0.1 - System Online` in the terminal.
- **Personalized Greeting:** Captures the user's name via `input()` and responds dynamically with f-strings.
- **Command Routing:** Cleanly strips input and handles custom Hinglish response branches for coding, AI/crypto exploration, productivity nudges, and sci-fi 3D design — plus a graceful fallback for unknown choices.

| Core Concept | Usage in `jarvis.py` |
| :--- | :--- |
| `print()` & f-strings | Renders the startup banner and personalized Jarvis responses |
| Variables & `input()` | Captures the user's name and chosen command |
| `.strip()` | Sanitizes leading/trailing whitespace from terminal input |
| `if / elif / else` | Routes menu options `1`–`4` with a default fallback handler |

---

## Quick Start

### Prerequisites

- **Python 3.12+** installed on your machine ([Download Python](https://www.python.org/downloads/)).
- No third-party packages are required for `v0.1`.

### Clone & Run

```powershell
# 1. Clone the repository
git clone https://github.com/Suryansh0209/python-to-jarvis.git
cd python-to-jarvis

# 2. Launch Jarvis on Windows
py jarvis.py
```

> [!TIP]
> If `py` isn't available in your terminal yet, restart the terminal or run `python jarvis.py`. On macOS or Linux, run `python3 jarvis.py`.

---

## Roadmap

```mermaid
flowchart LR
    V01["v0.1<br/>Interactive CLI<br/>(Done)"] --> V02["v0.2<br/>Chat Loop, Functions<br/>& Utility Commands"]
    V02 --> V10["v1.0<br/>Voice Interface<br/>STT, TTS & Windows Actions"]
    V10 --> V20["v2.0<br/>AI Brain + Tools<br/>LLM API & Automation"]

    style V01 fill:#2ea043,stroke:#1b6e32,color:#ffffff
    style V02 fill:#00b4d8,stroke:#0077b6,color:#ffffff
    style V10 fill:#1f2937,stroke:#374151,color:#f9fafb
    style V20 fill:#1f2937,stroke:#374151,color:#f9fafb
```

| Version | Focus | Status |
| :--- | :--- | :---: |
| **`v0.1`** | Interactive CLI foundation (input, variables, conditionals) | ✅ Done |
| **`v0.2`** | Continuous chat loop, functions, and basic utility commands | ⏳ Up Next |
| **`v1.0`** | Voice interface (speech-to-text, text-to-speech, Windows actions) | 🔜 Planned |
| **`v2.0`** | AI brain + modular tools (LLM API, natural language commands, automation) | 🔜 Planned |

### Progress Checklist

- [x] **`v0.1`:** Interactive CLI foundation (`print`, variables, `input`, `if/elif/else`) — [`jarvis.py`](./jarvis.py)
- [ ] **`v0.2`:** Continuous chat loop, functions, and basic utility commands
- [ ] **`v1.0`:** Voice interface (speech-to-text, text-to-speech, Windows actions)
- [ ] **`v2.0`:** AI brain + modular tools (LLM API, natural language commands, automation)

---

## Project Structure

```text
python-to-jarvis/
├── assets/
│   └── demo.png      # Terminal demo screenshot
├── jarvis.py         # Main Jarvis assistant entrypoint (v0.1)
├── .gitignore        # Ignores __pycache__, *.pyc, .venv, and .env
└── README.md         # Documentation, quick start, and roadmap
```

---

## Contributing

Suggestions, ideas, and pull requests are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-idea`)
3. Commit your changes (`git commit -m "Add your idea"`)
4. Push to your branch (`git push origin feature/your-idea`)
5. Open a Pull Request

---

## Author

**Suryansh Pal** — B.Tech CSE (AI & Data Science) @ Dayananda Sagar University, Bengaluru

[![GitHub](https://img.shields.io/badge/GitHub-Suryansh0209-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Suryansh0209)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Suryansh%20Pal-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/suryansh-pal-09b6a6428/)
