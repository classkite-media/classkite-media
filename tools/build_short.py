import sys,subprocess,json,urllib.parse,os
d,vo,name=sys.argv[1],json.loads(sys.argv[2]),sys.argv[3]
D=[round(max(3.8,v+1.2),2) for v in vo]; D[-1]=round(D[-1]+0.8,2)
st=[0]
for x in D: st.append(st[-1]+x)
dur=round(st[-1],2)
os.chdir(d)
url=os.path.abspath('short.html')+'#'+urllib.parse.quote(json.dumps(D))
subprocess.run(f"NODE_PATH=$(npm root -g) node /home/claude/classkite-media/tools/render.js '{url}' frames full",shell=True,check=True)
n=len(vo)
ins=' '.join(f'-i l{i}.wav' for i in range(n))
fc=';'.join(f'[{i}]adelay={int((st[i]+0.3)*1000)}:all=1[a{i}]' for i in range(n))+';'+''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur}'
r=lambda c:subprocess.run(c,shell=True,check=True)
r(f'ffmpeg -y -loglevel error {ins} -filter_complex "{fc}" -t {dur} voice.wav')
r(f'python3 /home/claude/classkite-media/tools/music.py music.wav {dur+1}')
r(f'ffmpeg -y -loglevel error -i voice.wav -i music.wav -filter_complex "[1]volume=0.35[m];[0]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" -t {dur} -ar 48000 mix.wav')
r(f'ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.png -i mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart {name}.mp4')
print(name,dur,D)
