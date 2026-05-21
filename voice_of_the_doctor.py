#Step1: Setup Text to Speech–TTS–model with gTTS
import os
import platform
from gtts import gTTS

def text_to_speech_with_gtts_old(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)


input_text="Hi this is Ai with Rushan!"
#text_to_speech_with_gtts_old(input_text=input_text, output_filepath="gtts_testing.mp3")


#Step2: Use Model for Text output to Voice

import subprocess
import platform

def text_to_speech_with_gtts(input_text, output_filepath):
    language="en"

    audioobj= gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            # Swapped out SoundPlayer for MediaPlayer to support MP3, and added a short sleep buffer for loading time
            absolute_path = os.path.abspath(output_filepath)
            powershell_command = (
                f"Add-Type -AssemblyName PresentationCore; "
                f"$player = New-Object System.Windows.Media.MediaPlayer; "
                f"$player.Open('{absolute_path}'); "
                f"$player.Play(); "
                f"Start-Sleep -s 5;"
            )
            subprocess.run(['powershell', '-c', powershell_command])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


input_text="Hi this is Ai with Rushan, autoplay testing!"
text_to_speech_with_gtts(input_text=input_text, output_filepath="gtts_testing_autoplay.mp3")
