import streamlit as st
import requests
import os
import io
from google.cloud import texttospeech, speech

# Set credentials
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/Users/m/Documents/docs/accs/my-project-1765454705550-eeedf962b5d9.json"

st.title("Una: Conversational Hive PoC")

# --- Voice Interaction ---
audio_input = st.audio_input("Record your voice to talk to Una")

if audio_input:
    st.audio(audio_input)
    
    if st.button("Send to Una"):
        with st.spinner("Processing..."):
            # 1. Transcribe (STT)
            client_stt = speech.SpeechClient()
            audio_content = audio_input.read()
            audio = speech.RecognitionAudio(content=audio_content)
            config_stt = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                language_code="en-US",
            )
            response_stt = client_stt.recognize(config=config_stt, audio=audio)
            
            if not response_stt.results:
                st.error("Could not transcribe audio.")
                st.stop()
                
            transcript = response_stt.results[0].alternatives[0].transcript
            st.write(f"**You said:** {transcript}")
            
            # 2. Chat (Una Endpoint)
            una_endpoint = "http://127.0.0.1:8080/v1/chat/completions"
            payload = {
                "model": "gemma-4", # Adjust based on your model name
                "messages": [{"role": "user", "content": transcript}]
            }
            try:
                response_chat = requests.post(una_endpoint, json=payload)
                response_text = response_chat.json()["choices"][0]["message"]["content"]
                st.write(f"**Una:** {response_text}")
            except Exception as e:
                st.error(f"Error calling Una: {e}")
                st.stop()
            
            # 3. Synthesize (TTS)
            client_tts = texttospeech.TextToSpeechClient()
            input_text = texttospeech.SynthesisInput(text=response_text)
            voice = texttospeech.VoiceSelectionParams(language_code="en-US", name="en-US-Journey-F")
            audio_config = texttospeech.AudioConfig(audio_encoding=texttospeech.AudioEncoding.MP3)
            response_tts = client_tts.synthesize_speech(request={"input": input_text, "voice": voice, "audio_config": audio_config})
            
            # 4. Playback
            st.audio(response_tts.audio_content, format="audio/mp3")
