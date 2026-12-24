out=np.zeros(SR*90);caps=[];K={};E={};t=0;sp={}
for id,w,a,b,g,cs in L:
    t+=g;A,q=S[w];s=A[int(a/q*SR):int(b/q*SR)].copy();n=300;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n)
    i=int(t*SR);out[i:i+len(s)]+=s;K[id]=round(t,3);d=len(s)/SR;E[id]=round(t+d,3);v=sp.setdefault('n' if w=='m' else w,np.zeros(SR*90));v[i:i+len(s)]=s
    for c in cs.split():
        x,y=c.split('@');caps.append([round(t+max(0,float(y)-a)/q,3),round(t+d+.12,3),x.replace('_',' '),'n' if w=='m' else w])
    t+=d
for i in range(len(caps)-1):caps[i][1]=min(caps[i][1],caps[i+1][0])
END=round(t+1.7,2);F=int(END*30)+2
env={k:[round(float(min(1,np.sqrt((v[int(f/30*SR):int((f+1)/30*SR)]**2).mean())/.13)),2) for f in range(F)] for k,v in sp.items()}
sf.write('vo.wav',out[:int(END*SR)],SR);json.dump(dict(K=K,E=E,END=END,caps=caps,env=env),open('t.json','w'),ensure_ascii=False);print(END,K)
