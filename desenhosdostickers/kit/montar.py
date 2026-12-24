"""Uso (dentro da pasta do video, que tem os WAVs, voz.py, cenas.js e som.py):
  python3 KIT/montar.py quadros a.jpg 0.5 3.2 ...   -> voz + folha de quadros (ate 8 por folha)
  python3 KIT/montar.py video saida.mp4             -> trilha + render + MP4 1080x1920 30 fps"""
import sys,os,subprocess,json,base64,io
KIT=os.path.dirname(os.path.abspath(__file__));P=os.getcwd()
def junta(ini,meio,fim,out):open(out,'w').write(open(f'{KIT}/{ini}').read()+'\n'+open(meio).read()+'\n'+open(f'{KIT}/{fim}').read())
def prep():
    junta('audio_ini.py','voz.py','audio_fim.py','_audio.py');subprocess.run([sys.executable,'_audio.py'],check=True)
    f=base64.b64encode(open(f'{KIT}/sg.woff2','rb').read()).decode()
    js=open(f'{KIT}/base.js').read()+open('cenas.js').read()+open(f'{KIT}/fim.js').read()
    open('anim.html','w').write("<!doctype html><meta charset=utf8><style>@font-face{font-family:SG;font-weight:700;src:url(data:font/woff2;base64,"+f+")}body{margin:0;font-family:Montserrat}</style><canvas id=c width=1080 height=1920></canvas><b style='font-family:SG'>a</b><i style='font-weight:900'>b</i><script>const D="+open('t.json').read()+";\n"+js+"</script>")
def pagina(p):
    ex='/usr/bin/google-chrome';b=p.chromium.launch(args=['--no-sandbox'],**({'executable_path':ex} if os.path.exists(ex) else {}));pg=b.new_page()
    pg.on('pageerror',lambda e:print('ERRO JS',e));pg.goto('file://'+P+'/anim.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400);return pg
def parte(i,a,e):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        pg=pagina(p);ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30 p{i}.part.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,e):ff.stdin.write(base64.b64decode(pg.evaluate(f'shot({f/30+1e-6})')))
        ff.stdin.close();assert ff.wait()==0;os.replace(f'p{i}.part.mp4',f'p{i}.mp4')
if sys.argv[1]=='parte':parte(*map(int,sys.argv[2:5]))
elif sys.argv[1]=='quadros':
    from playwright.sync_api import sync_playwright
    from PIL import Image
    prep()
    with sync_playwright() as p:
        pg=pagina(p);im=[Image.open(io.BytesIO(base64.b64decode(pg.evaluate(f'shot({t})')))).resize((432,768)) for t in sys.argv[3:]]
    n=min(4,len(im));S=Image.new('RGB',(432*n,768*(-(-len(im)//n))))
    for i,m in enumerate(im):S.paste(m,(i%n*432,i//n*768))
    S.save(sys.argv[2],quality=85)
else:
    prep();junta('mix_ini.py','som.py','mix_fim.py','_mix.py');subprocess.run([sys.executable,'_mix.py'],check=True)
    N=int(json.load(open('t.json'))['END']*30);h=N//2;ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i),str(a),str(b)]) for i,a,b in((0,0,h),(1,h,N))];assert all(q.wait()==0 for q in ps)
    open('l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n");o=sys.argv[2]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','l.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5,aresample=48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',o],check=True)
    subprocess.run(f"ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 {o}; ffmpeg -hide_banner -i {o} -af volumedetect -f null - 2>&1 | grep -E 'mean_v|max_v'",shell=True)
