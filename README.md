# Gemma CAE Core — Voice-Activated HyperMesh Copilot

Gemma CAE Core is an advanced, local-first voice assistant built for mechanical engineers to automate structural simulation preprocessing pipelines inside Altair HyperMesh. By bridging specialized computer-aided engineering (CAE) software with the open-weight power of Google's Gemma model, this tool eliminates tedious menu navigation, speeds up structural iterations, and introduces a truly hands-free cognitive engineering workspace.

---

## 🛠️ System Architecture & Workflow

The system runs entirely locally on the engineer's workstation to preserve strict data security and protect proprietary CAD geometry. It operates across three core modules:

1. **Vocal Capture & HUD Interface (`jarvis_main.py`):** Manages asynchronous microphone input streams, environment noise calibration, and drives a custom, borderless, semi-transparent Tkinter HUD (Heads-Up Display) that floats natively on top of the HyperMesh graphics window.
2. **Cognitive Routing Logic (`agent.py`):** Semantically interprets natural language engineering intents and maps commands directly to specialized automation targets or falls back to a localized Gemma model via Ollama.
3. **Mechanical Injection Engine (`tools.py`):** Hooks into the Windows OS layer, handles programmatic clipboard mapping, and types high-speed `exec(open(...))` macros directly into the active application viewport console lines.