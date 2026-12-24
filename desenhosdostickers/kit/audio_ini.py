import subprocess,numpy as np,soundfile as sf,json
SR=48000
def ld(f,sp,pit=1,g=1):
    subprocess.run(f"ffmpeg -y -loglevel error -i {f}.wav -af rubberband=tempo={sp}:pitch={pit}:formant=preserved,aresample=48000 -ac 1 _{f}.wav",shell=True,check=True);a=sf.read(f'_{f}.wav')[0];return a*g,sp
