import gradio as gr
from backend.pipeline import AIAppPipeline
import os
from dotenv import load_dotenv

load_dotenv()

# Check if API token is set
if not os.getenv("SUNBIRD_API_TOKEN"):
    print("WARNING: SUNBIRD_API_TOKEN not found in environment variables.")

pipeline = AIAppPipeline()

def process_input(input_choice, text_input, audio_input, target_language):
    try:
        if input_choice == "Text":
            if not text_input or text_input.strip() == "":
                return "Error: Please provide text input.", "", "", None
            result = pipeline.run_pipeline('text', text_input, target_language)
        else:
            if not audio_input:
                return "Error: Please upload an audio file.", "", "", None
            
            # The pipeline handles audio transcription
            # We will check the duration from the API response inside run_pipeline or here
            result = pipeline.run_pipeline('audio', audio_input, target_language)
            
            # Check for duration constraint if possible (the API might have metadata)
            # For now, we rely on the pipeline to raise an exception or the API to report it.
            
        return (
            result.get("original_text", ""),
            result.get("summary", ""),
            result.get("translated_summary", ""),
            result.get("audio_url", None)
        )
    except Exception as e:
        return f"Error: {str(e)}", "", "", None

# Gradio UI with premium look
with gr.Blocks(title="Sunbird AI GenAI App") as demo:
    gr.Markdown("""
    # 🌞 Sunbird AI GenAI Application
    ### Seamlessly transcribe, summarize, and translate audio or text into Ugandan local languages.
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### Input Settings")
            input_type = gr.Radio(["Text", "Audio"], label="Choose Input Method", value="Text")
            
            text_input = gr.Textbox(
                label="Enter Text to Summarize", 
                placeholder="Paste your text here...", 
                lines=8, 
                visible=True
            )
            audio_input = gr.Audio(
                label="Upload Audio (Max 5 minutes)", 
                type="filepath", 
                visible=False
            )
            
            def update_input(choice):
                if choice == "Text":
                    return gr.update(visible=True), gr.update(visible=False)
                else:
                    return gr.update(visible=False), gr.update(visible=True)
            
            input_type.change(update_input, inputs=input_type, outputs=[text_input, audio_input])
            
            target_lang = gr.Dropdown(
                ["Luganda", "Runyankole", "Ateso", "Lugbara", "Acholi"], 
                label="Select Target Ugandan Language", 
                value="Luganda"
            )
            
            submit_btn = gr.Button("🚀 Process Pipeline", variant="primary")
            
        with gr.Column(scale=1):
            gr.Markdown("### Output Results")
            original_output = gr.Textbox(label="Original Text / Transcript", lines=4, interactive=False)
            summary_output = gr.Textbox(label="English Summary", lines=4, interactive=False)
            translated_output = gr.Textbox(label="Translated Summary", lines=4, interactive=False)
            audio_output = gr.Audio(label="Audio Synthesis (Translated)", interactive=False)

    gr.Markdown("""
    ---
    *Powered by Sunbird AI - Sunflower LLM, STT, and TTS APIs.*
    """)

    submit_btn.click(
        process_input,
        inputs=[input_type, text_input, audio_input, target_lang],
        outputs=[original_output, summary_output, translated_output, audio_output]
    )

if __name__ == "__main__":
    # Create .env if it doesn't exist (template)
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write("SUNBIRD_API_TOKEN=your_token_here\n")
    
    demo.launch(theme=gr.themes.Soft())


