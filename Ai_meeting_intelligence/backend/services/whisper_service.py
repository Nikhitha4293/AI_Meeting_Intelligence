import whisper

model = whisper.load_model("tiny")

def transcribe_audio(audio_path):

    print("Processing:", audio_path)

    result = model.transcribe(audio_path)

    print(result)

    return result["text"]