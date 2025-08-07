import sounddevice as sd
import queue
import json
import pyperclip
import os
from vosk import Model, KaldiRecognizer
import time
#from deepsegment import DeepSegment

samplerate = 16000
q = queue.Queue()
#segmenter = DeepSegment('zh')

def callback(indata, frames, time_info, status):
    q.put(bytes(indata))

#model = Model("vosk-model-small-cn-0.22")
model = Model("vosk-model-cn-0.22")
recognizer = KaldiRecognizer(model, samplerate)

with sd.RawInputStream(samplerate=samplerate, blocksize=8000, dtype='int16',
                       channels=1, callback=callback):
    print("🎤 正在监听语音，识别后将粘贴到鼠标所在窗口（Ctrl+C 停止）")
    while True:
        data = q.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "").strip()
            if text:
#                text = segmenter.segment_long(text)
                print("📝 识别结果：", text)
                pyperclip.copy(text)
                time.sleep(0.3)  # 确保剪贴板已复制完毕
                os.system('osascript -e \'tell application "System Events" to keystroke "v" using command down\'')

