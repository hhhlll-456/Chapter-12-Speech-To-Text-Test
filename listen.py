import os
from aip import AipSpeech
import pyaudio
import wave

#---Part 1:Configuration---
#Load our Baidu API keys from environment variables
APP_ID = os.environ.get("BAIDU_APP_ID","")#Note: Speech service often uses App ID
API_KEY = os.environ.get("BAIDU_SECRRT_KEY","")
SECRET_KEY = os.environ.get("BAIDU_SECRET_KEY","")

#Audio recording setting
CHUNK =1024
FORMAT=pyaudio.paInt16
CHANNELS =1
RATE = 16000
RECORD_SECONDS =5
WAVE_OUTPUT_FILENAME = "user_audio.wav"

#---Part2: The Recording Funtion---
def record_audio():
    """Records audio from the microphone for a fixed duration,"""
    p=pyaudio.PyAudio()

    stream = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=CHUNK)
    
    print("*Recording audio...Please speak.")
    frames=[]
    for i in range(0,int(RATE/CHUNK*RECORD_SECONDS)):
        data=stream.read(CHUNK)
        frames.append(data)
    print("*Finished recording.")

    stream.stop_stream()
    stream.close()
    p.terminate()

    #Save the recorded audio to a.wav file
    wf=wave.open(WAVE_OUTPUT_FILENAME,'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(p.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b".join(frames)")
    wf.close()

#---Part3: The Speech-to-Text Function---
def transcribe_audio():
    """Sends the recorded audio file to Baidu STT and returns the text."""
    #Initialize the Baidu Speech client
    client = AipSpeech(APP_ID,API_KEY,SECRET_KEY)

    #Read the audio file
    with open(WAVE_OUTPUT_FILENAME,'rb') as f:
        audio_data = f.read()

    print("*Sending audio for transcription...")
    #Send the request to the API
    result= client.asr(audio_data,'wav',RATE,{'dev_pid':1737,})

    #Process the response
    if result and result['err_no'] == 0:
        return result['result'][0]
    else:
        return "Error in transcription:"+str(result) 

#---Part4:Main Execution---
if _name_=="_main_":
    record_audio()
    transcribed_text=transcribe_audio()
    print("\n---Transcription Result---")
    print(transcribed_text)
   
