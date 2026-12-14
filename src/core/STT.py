# Wisdom CoWork Agent - It can do every task on desktop without u lifting a finger, just tell it what to do and it will do it for you. It can open apps, search the web, and even control your system settings. It's like having a personal assistant that never sleeps!
# Copyright (C) 2026 Tanmay Hathile
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
import os
import sys
import time
import keyboard
import numpy as np
import pyaudio
from faster_whisper import WhisperModel

if sys.platform == "win32":
    venv_path = sys.prefix
    # paths to cuda libs for ctranslate2 
    nvidia_bin_dirs = [
        os.path.join(venv_path, "Lib", "site-packages", "nvidia", "cublas", "bin"),
        os.path.join(venv_path, "Lib", "site-packages", "nvidia", "cudnn", "bin"),
    ]
    for d in nvidia_bin_dirs:
        if os.path.exists(d):
            os.add_dll_directory(d)
            os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]

# Global Audio Settings - Don't change these unless you know what you're doing
AUDIO_FORMAT = pyaudio.paInt16
NUM_CHANNELS = 1
SAMPLE_RATE = 16000
BUFFER_SIZE = 1024


class PushToTalkSTT:
    def __init__(self, model_size="base.en", device="cuda", compute_type="float16", hotkey="space"):
        # init faster whisper 
        print(f"Loading model {model_size} on {device}...")
        
        try:
            self.model = WhisperModel(model_size, device=device, compute_type=compute_type)
            print("Loaded fine on GPU!")

        except Exception as err:
            print(f"Oops, GPU load failed: {err}. Falling back to CPU.")
            # fallback to cpu if cuda acts up
            self.model = WhisperModel("base.en", device="cpu", compute_type="int8")

        self.pyaud = pyaudio.PyAudio() # need to call terminate later!!
        self.hotkey = hotkey
        self.model_size = model_size

    # This one works like those auto-stop taps at the malls
    def listen_hold_to_talk(self):
        # Records audio while holding key down
        print(f"\nReady. Hold down [{self.hotkey}] and speak...")

        keyboard.wait(self.hotkey)
        print("Recording... keep holding...")

        # open stream
        stream = self.pyaud.open(
            format=AUDIO_FORMAT,
            channels=NUM_CHANNELS,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=BUFFER_SIZE,
        )

        audio_chunks = []

        try:
            while keyboard.is_pressed(self.hotkey):
                try:
                    chunk_data = stream.read(BUFFER_SIZE, exception_on_overflow=False)
                    audio_chunks.append(chunk_data)

                except Exception as e:
                    print(f"error reading stream: {e}")
                    break

            for _ in range(3):
                try:
                    chunk_data = stream.read(BUFFER_SIZE, exception_on_overflow=False)
                    audio_chunks.append(chunk_data)

                except Exception:
                    break

            print("Key released, transcribing...")
        finally:
            stream.stop_stream()
            stream.close()

        return self._transcribe_frames(audio_chunks)

    # This is a normal tap
    def listen_toggle_to_talk(self):
        print(f"\nPress [{self.hotkey}] once to start, once to stop.")

        while not keyboard.is_pressed(self.hotkey):
            time.sleep(0.05)

        # wait for release so it doesn't immediately toggle off
        while keyboard.is_pressed(self.hotkey):
            time.sleep(0.05)

        print("Recording started! Talk away...")

        stream = self.pyaud.open(
            format=AUDIO_FORMAT,
            channels=NUM_CHANNELS,
            rate=SAMPLE_RATE,
            input=True,
            frames_per_buffer=BUFFER_SIZE,
        )

        audio_chunks = []

        try:
            while True:
                data = stream.read(BUFFER_SIZE, exception_on_overflow=False)
                audio_chunks.append(data)

                if keyboard.is_pressed(self.hotkey):
                    # debounce a bit
                    while keyboard.is_pressed(self.hotkey):
                        time.sleep(0.05)

                    break

            print("Stopped recording. Processing...")
        finally:
            stream.stop_stream()
            stream.close()

        return self._transcribe_frames(audio_chunks)

    def _transcribe_frames(self, frames, initial_prompt="Discord, Spotify, Chrome, Visual Studio Code, Notepad, Calculator, Steam, Terminal"):
        if len(frames) == 0:
            return ""

        # join all bytes and convert to numpy array 
        raw_data = b"".join(frames)
        audio_arr = np.frombuffer(raw_data, dtype=np.int16).astype(np.float32) / 32768.0

        duration_sec = len(audio_arr) / SAMPLE_RATE
        peak_amp = float(np.max(np.abs(audio_arr))) if audio_arr.size > 0 else 0.0
        print(f"Captured {duration_sec:.2f}s | peak amplitude: {peak_amp:.4f}")

        # run whisper model
        segments, info = self.model.transcribe(
            audio_arr,
            beam_size=5,
            language="en",
            initial_prompt=initial_prompt,
            vad_filter=False
        )

        # combine segments into single string
        text = ""
        for seg in segments:
            text += seg.text + " "
            
        return text.strip()

    def close(self):
        # cleanup pyaudio instance
        self.pyaud.terminate()


if __name__ == "__main__":
    # testing out right ctrl since spacebar gets triggered by other stuff sometimes
    stt = PushToTalkSTT(model_size="base.en", device="cuda", hotkey="right ctrl")

    try:
        while True:
            # remember you can use listen_toggle_to_talk too
            result_text = stt.listen_hold_to_talk()
            
            if result_text != "":
                print(f'\nGot text: "{result_text}"\n')
                
                if "exit" in result_text.lower() or "stop" in result_text.lower():
                    print("Exiting loop...")
                    break

    except KeyboardInterrupt:
        print("Interrupted by user, cleaning up.")
        
    finally:
        stt.close()

# If you ever want to test this, just uncomment these blocks
# if __name__ == "__main__":
#     speak = PushToTalkSTT()

#     speak()