# Whatsapp Automation - Client CRM Bot

A vision-based desktop automation bot that integrates local LLMs to manage WhatsApp conversations autonomously.

## 🔥 Key Features
- **Visual Desktop Automation:** Uses `OpenCV` and `PyAutoGUI` to visually detect unread message indicators and navigate the WhatsApp Desktop UI.
- **Local LLM Intelligence:** Powered by **Ollama** running `Llama 3.2 (1B)` locally for privacy-focused, intelligent response generation.
- **Persona-Based AI:** Configurable system prompts allow the bot to adopt specific personalities (e.g., "Oyan AI", helpful assistant, or witty roaster).
- **Auto-Server Management:** Automatically initializes and manages the local Ollama inference server.
- **Clipboard Integration:** fast message retrieval and typing simulation using `Pyperclip`, mimicking human speed.

## 🛠️ Tech Stack
- **Vision:** `OpenCV`, `PyAutoGUI` (Template Matching)
- **AI Backend:** `Ollama` (running `Llama 3.2`)
- **System:** `Subprocess` management
- **Utilities:** `Pyperclip`

## 🚀 Usage
To start the bot:
```bash
python bot.py
```
*Note: Requires WhatsApp Desktop installed and Ollama set up.*
