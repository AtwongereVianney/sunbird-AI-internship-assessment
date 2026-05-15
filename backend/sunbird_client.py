import os
import requests
from dotenv import load_dotenv

load_dotenv()

class SunbirdClient:
    def __init__(self, api_token=None):
        self.api_token = api_token or os.getenv("SUNBIRD_API_TOKEN")
        self.base_url = "https://api.sunbird.ai"
        self.headers = {
            "Authorization": f"Bearer {self.api_token}"
        }

    def speech_to_text(self, audio_file_path, language="eng"):
        url = f"{self.base_url}/tasks/modal/stt"
        with open(audio_file_path, "rb") as audio_file:
            files = {"audio": audio_file}
            data = {"language": language}
            response = requests.post(url, headers=self.headers, files=files, data=data)
        
        if response.status_code != 200:
            raise Exception(f"STT Error: {response.text}")
        
        return response.json()

    def text_to_speech(self, text, speaker_id=248):
        url = f"{self.base_url}/tasks/modal/tts"
        payload = {
            "text": text,
            "speaker_id": speaker_id,
            "response_mode": "url"
        }
        response = requests.post(url, headers=self.headers, json=payload)
        
        if response.status_code != 200:
            raise Exception(f"TTS Error: {response.text}")
        
        return response.json()

    def sunflower_simple(self, instruction, model_type="qwen", temperature=0.3, system_message=None):
        url = f"{self.base_url}/tasks/sunflower_simple"
        data = {
            "instruction": instruction,
            "model_type": model_type,
            "temperature": temperature
        }
        if system_message:
            data["system_message"] = system_message
            
        response = requests.post(url, headers=self.headers, data=data)
        
        if response.status_code != 200:
            raise Exception(f"Sunflower Error: {response.text}")
        
        return response.json()
