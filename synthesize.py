from google.cloud import texttospeech

def synthesize_text(text, output_file):
    """Synthesizes speech from the input string of text."""
    client = texttospeech.TextToSpeechClient()

    input_text = texttospeech.SynthesisInput(text=text)

    # Note: the voice can be adjusted. See documentation for available voices.
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name="en-US-Journey-F" # Neural2 or Journey voices are high quality
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    response = client.synthesize_speech(
        request={"input": input_text, "voice": voice, "audio_config": audio_config}
    )

    with open(output_file, "wb") as out:
        out.write(response.audio_content)
        print(f'Audio content written to file "{output_file}"')

if __name__ == "__main__":
    text_to_speak = "Integrator online, hive ready."
    output_filename = "output.mp3"
    synthesize_text(text_to_speak, output_filename)
