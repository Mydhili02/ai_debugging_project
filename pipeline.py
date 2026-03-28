import whisper
from googletrans import Translator
from gtts import gTTS
from moviepy.video.io.VideoFileClip import VideoFileClip
from moviepy.audio.io.AudioFileClip import AudioFileClip

model = whisper.load_model("base")
translator = Translator()

def process_pipeline(input_path, output_path):

    print("1. Extracting audio...")
    video = VideoFileClip(input_path)
    audio_path = "temp.wav"
    video.audio.write_audiofile(audio_path)

    print("2. Speech to text...")
    result = model.transcribe(audio_path)
    text = result["text"]

    print("3. Translating...")
    translated = translator.translate(text, dest="hi").text

    print("4. Generating voice...")
    tts = gTTS(translated, lang="hi")
    tts.save("output_audio.mp3")

    print("5. Merging audio with video...")
    new_audio = AudioFileClip("output_audio.mp3")
    final_video = video.set_audio(new_audio)
    final_video.write_videofile(output_path)

    return text, translated