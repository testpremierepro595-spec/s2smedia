import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin")
L=["Wait! How does a tiny metro card know where your journey starts, and ends?",
"Inside your card is a tiny chip that communicates wirelessly with the reader. Your entry station gets recorded.",
"As you travel, the system keeps track of your journey.",
"When you tap again at your destination, the system identifies your entry and exit stations.",
"It calculates the applicable fare, deducts it from your balance, and opens the gate.",
"One small card. An entire digital system working behind it."]
for i,t in enumerate(L,1):
    a,sr=k.create(t,voice="am_adam",speed=1.0,lang="en-us")
    sf.write(f"v{i}.wav",a,sr); print(i,len(a)/sr,sr)
