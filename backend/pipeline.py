from backend.sunbird_client import SunbirdClient
import os

class AIAppPipeline:
    def __init__(self, api_token=None):
        self.client = SunbirdClient(api_token)

    def run_pipeline(self, input_type, input_data, target_language):
        """
        Runs the full pipeline: Transcribe -> Summarise -> Translate -> Synthesise.
        
        input_type: 'text' or 'audio'
        input_data: text string or audio file path
        target_language: One of 'Luganda', 'Runyankole', 'Ateso', 'Lugbara', 'Acholi'
        """
        results = {
            "original_text": "",
            "summary": "",
            "translated_summary": "",
            "audio_url": "",
            "transcript": ""
        }

        # 1. Transcribe (if audio)
        if input_type == 'audio':
            stt_response = self.client.speech_to_text(input_data)
            
            # Check duration from API response
            duration_mins = stt_response.get("original_duration_minutes", 0)
            if duration_mins > 5:
                raise Exception(f"Audio file is too long ({duration_mins:.2f} minutes). Maximum allowed is 5 minutes.")
            
            results["transcript"] = stt_response.get("audio_transcription", "")
            results["original_text"] = results["transcript"]

        else:
            results["original_text"] = input_data

        if not results["original_text"]:
            raise Exception("No text provided or transcribed.")

        # 2. Summarise
        summarize_instruction = f"Please provide a concise summary of the following text: {results['original_text']}"
        summary_response = self.client.sunflower_simple(summarize_instruction)
        results["summary"] = summary_response.get("response", "")

        # 3. Translate
        translate_instruction = f"Translate the following summary to {target_language}: {results['summary']}"
        translation_response = self.client.sunflower_simple(translate_instruction)
        results["translated_summary"] = translation_response.get("response", "")

        # 4. Synthesise speech
        tts_response = self.client.text_to_speech(results["translated_summary"])
        results["audio_url"] = tts_response.get("audio_url", "")

        return results
