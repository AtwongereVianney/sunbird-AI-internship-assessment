# Sunbird AI Internship Assessment - GenAI App

This repository contains the solution for the Sunbird AI Internship Assessment.

## Part 1: Programming Exercises
The basic programming exercises (Collatz sequence and distinct numbers) have been implemented in `exercises/basics.py`. All tests in `tests/test_basics.py` pass.

## Part 2: GenAI Application with Sunbird AI
A web application built with Gradio that implements a full AI pipeline:
**Input** (Text/Audio) -> **STT** -> **Summarize** -> **Translate** -> **TTS** -> **Output**

### Features:
- Text and Audio upload support.
- Automatic duration check for audio files (max 5 minutes).
- Translation into 5 Ugandan local languages.
- Playable audio summary in the local language.

## Architecture Overview
The application follows a sequential pipeline architecture:
1.  **Input**: Accept typed text or an uploaded audio file via a Gradio web interface.
2.  **Transcribe (STT)**: If the input is audio, it is sent to the Sunbird AI Speech-to-Text API (`/tasks/modal/stt`).
3.  **Summarise**: The text (original or transcribed) is sent to the Sunflower LLM (`/tasks/sunflower_simple`) with a summarization instruction.
4.  **Translate**: The summary is sent back to the Sunflower LLM (`/tasks/sunflower_simple`) with a translation instruction for the chosen local language.
5.  **Synthesise (TTS)**: The translated summary is converted to speech using the Sunbird AI Text-to-Speech API (`/tasks/modal/tts`).
6.  **Output**: The UI displays the original transcript/text, the English summary, the translated summary, and an audio player for the synthesis.

## Local Setup
Follow these steps to run the application locally:

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/<your-username>/internship-assessment.git
    cd internship-assessment
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    - Copy `.env.example` to `.env`.
    - Open `.env` and add your `SUNBIRD_API_TOKEN`.
    ```bash
    cp .env.example .env
    ```

5.  **Run the application**:
    ```bash
    # Ensure you are using the virtual environment's python
    .\venv\Scripts\python app.py
    ```

    The app will be available at `http://127.0.0.1:7860`.

## Environment Variables
| Variable | Description |
| :--- | :--- |
| `SUNBIRD_API_TOKEN` | Your unique API token from Sunbird AI for authentication. |

## Usage
1.  Open the web interface.
2.  Choose "Text" or "Audio" input method.
3.  Enter text or upload an audio file (max 5 minutes).
4.  Select a target local language (e.g., Luganda).
5.  Click "Process Pipeline".
6.  View the intermediate results and listen to the final audio summary.

## Deployed Link
[Insert your Hugging Face Space or Vercel link here]

## Known Limitations
- **Audio Duration**: Files longer than 5 minutes will be rejected by the pipeline.
- **Language Support**: Currently supports translation to Luganda, Runyankole, Ateso, Lugbara, and Acholi.
- **API Rate Limits**: The application is subject to Sunbird AI API rate limits.
