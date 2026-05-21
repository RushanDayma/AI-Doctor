# AI Doctor with Vision and Voice 🩺🤖

An interactive, multi-modal medical assistant application designed to replicate a real-time vocalized clinical consultation. The system allows users to capture vocalized symptoms through a microphone while simultaneously uploading a diagnostic image (such as a skin rash or localized inflammation). Processing both inputs synchronously through state-of-the-art visual and linguistic AI models, the application delivers instant speech-to-text transcription alongside a natural, spoken audio assessment.

---

## 🚀 System Architecture & Core Components

The application pipeline is segmented into four decoupled components designed to orchestrate low-latency audio capture, high-fidelity visual processing, context-aware reasoning, and immediate speech synthesis:

### 1. Brain of the Doctor
This module serves as the core intelligence layer of the application. It establishes secure access protocols with high-performance inference APIs and features an image-handling pipeline that safely converts raw diagnostic pictures into data-safe string tokens. These tokens are packaged to bypass network layer mutations, enabling a cutting-edge multimodal Large Language Model (LLM) to perform localized, high-resolution visual evaluation of medical anomalies.

---

### 2. Voice of the Patient
This module acts as the front-end intake mechanism for auditory telemetry. It bridges Python to the hardware microphone array, executing dynamic acoustic calibrations to isolate and filter out ambient environmental noise before recording. Once an uninterrupted voice sample is locked, it processes the raw data streams into optimized, high-fidelity compressed audio files using advanced sub-system audio decoders. These payloads are then streamed straight into a lightning-fast Automatic Speech Recognition (ASR) engine to ensure perfect text transcription.

---

### 3. Voice of the Doctor
This sub-system acts as the acoustic synthesizer for the response loop, converting generated text metrics directly into continuous audio streams. To circumvent application freezing and lagging during playback, it bypasses standard wrapper layers and establishes native operating system execution channels. By communicating directly with the hardware media architecture (leveraging deep integration patches for Windows PowerShell Media Player subsystems, macOS audio playback protocols, and native Linux audio engines), it plays the generated audio files instantly.

---

### 4. Interactive User Interface (Setup UI)
The web-orchestration layer anchors all processing blocks into a single interface. It injects a highly structured system prompt that strips away typical conversational AI patterns—banning the generation of numbers, special symbols, markdown styling, and bulleted text lists. The interface processes the incoming audio paths and graphic files concurrently, feeding them through a unified visual layout that presents the transcribed patient text, the doctor’s diagnostics, and an instant playback widget simultaneously.
<img width="1887" height="873" alt="image" src="https://github.com/user-attachments/assets/533c03e4-a076-46e6-a125-e78db72cf172" />

---

## 🛠️ Tech Stack & Architecture Map

| Layer | Technology | Primary Purpose |
| :--- | :--- | :--- |
| **Interface & Engine** | Gradio | Single-page asynchronous application layout and web hosting |
| **Cognitive Core** | Meta Llama (via Groq Inference) | Advanced multi-modal vision analysis and clinical logic |
| **Acoustic Intake** | SpeechRecognition & Groq Whisper | Microphone handling and high-speed ASR transcription |
| **Audio Processing** | Pydub & FFmpeg Binaries | Raw file compression and MP3 stream encoding |
| **Vocal Synthesis** | gTTS (Google Text-to-Speech) | Text-to-Speech vocal waveform generation |
| **Hardware Link** | System Subprocesses & PortAudio | OS-level zero-latency audio playback routing |

---

## ⚙️ Installation & Configuration Prerequisites

Ensure your host environment satisfies the native hardware dependencies and library packages outlined below before executing the system launch:

### 1. System Binary Requirements
Because the audio engine interacts with low-level media pipelines, the following software binaries must be available in your system's Environment Variables (`PATH`):
* **FFmpeg:** Required for structural audio conversion and MP3 encoding.
* **PortAudio:** Required for PyAudio to hook directly into your local microphone.

### 2. Global Secret Configuration
Generate an authorized API credential via your dashboard and export it to your local environment shell:
```bash
export GROQ_API_KEY="your_secure_api_key_here"
```
---
### 3. Python Package Environment Installation
Install the necessary package layers using your favorite package terminal manager:

```bash
pip install groq speechrecognition pydub gTTS gradio pyaudio
```

---

### 4. Running the Application
Kick off the orchestration application loop from your root project directory:

```bash
python gradio_app.py
```
---
