import threading, pyaudio, numpy as np, matplotlib.pyplot as plt
import speech_recognition as sr
from speech_recognition import AudioData

stop = threading.Event()
def wait():
    input()
    stop.set()

def record(label):
    stop.clear()
    p = pyaudio.PyAudio()
    stream = p.open(rate= 16000, channels= 1, format= pyaudio.paInt16, input= True, frames_per_buffer= 1024)
    frames = []
    print(f'{label}')
    print('Press enter to stop')
    threading.Thread(target= wait, daemon= True).start()
    while not stop.is_set():
        frames.append(stream.read(1024))
    stream.stop_stream()
    stream.close()
    width = p.get_sample_size(format= pyaudio.paInt16)
    p.terminate()
    return b''.join(frames), 16000, width

def analyze(data, rate):
    samples = np.frombuffer(data, dtype=np.int16)
    return samples, len(samples) / rate, np.mean(np.abs(samples))

def transcribe(data, rate, width):
    try:
        audio = AudioData(data, rate, width)
        return sr.Recognizer().recognize_google(audio)
    except:
        return "Could not transcribe"
    
def main():
    audio1, rate, width = record('Recording 1 - Speak Normally')
    samples1, duration1, volume1 = analyze(audio1, rate)
    text1 = transcribe(audio1, rate, width)
    print('Press enter to record again')

    audio2, rate, width = record('Recording 2 - Change your voice')
    samples2, duration2, volume2 = analyze(audio2, rate)
    text2 = transcribe(audio2, rate, width)

    print('---Result---')
    print(f'Recording 1: {duration1}s, | Volume : {volume1}, | Text : {text1} ')
    print(f'Recording 2: {duration2}s, | Volume : {volume2}, | Text : {text2} ')

    louder = 'Recording 1' if volume1 > volume2 else "Recording 2"
    longer = 'Recording 1' if duration1 > duration2 else "Recording 2"

    print(f'{louder} was louder')
    print(f'{longer} was longer')

    plt.plot(samples1, label= 'Recording 1')
    plt.plot(samples2, label= 'Recording 2')
    plt.xlabel('Samples')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.show()

main()