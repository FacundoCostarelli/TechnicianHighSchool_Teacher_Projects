import subprocess, os, sys, re
from PIL import Image
N = dict(link=15, fourier=10, am=15, dsb=13, det=11, rx=16, fm=16, ant=16, samp=14, pcm=8, tdm=40, intd=24, con=13, ofdm=18)
H = {k: int(re.search(r'S\.%s = \{ h: (\d+)' % k, open('assets/sims.js', encoding='utf8').read()).group(1)) for k in N}
LOOP = {'ant', 'tdm', 'intd', 'ofdm'}; MS = dict(ant=110, tdm=160, intd=170, ofdm=180)
D = os.path.abspath('.').replace('\\', '/'); os.makedirs('assets/gif', exist_ok=True); Z = 1.35
for k in (sys.argv[1:] or N):
    for L in ('es', 'en'):
        h = H[k] + (0 if k in LOOP else 38); rows = -(-N[k]//3); o = f'{D}/gifraw.png'
        if os.path.exists(o): os.remove(o)
        subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', f'--user-data-dir={D}/cprof', f'--force-device-scale-factor={Z}', f'--window-size=2592,{rows*h}', f'--screenshot={o}', f'file:///{D}/gif.html?{k}{"&en" if L == "en" else ""}'], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL, timeout=60)
        S = Image.open(o).convert('RGB'); F = [S.crop((round((2+(i % 3)*864)*Z), round((i//3)*h*Z), round((2+(i % 3)*864)*Z)+1161, round((i//3)*h*Z)+round(h*Z))) for i in range(N[k])]
        F[len(F)//2].save(f'assets/gif/{k}_{L}.png')
        pal = F[len(F)//2].quantize(128); pp = pal.getpalette(); pp = sum(([255]*3 if min(pp[i:i+3]) >= 243 else pp[i:i+3] for i in range(0, len(pp), 3)), []); pal.putpalette(pp); Q = [f.quantize(palette=pal, dither=0) for f in F]; du = [MS.get(k, 350)]*len(Q)
        if k not in LOOP: Q = Q + Q[-2:0:-1]; du = [900] + [350]*(N[k]-2) + [900] + [350]*(N[k]-2)
        if k == 'intd': du[-1] = 1500
        r = -1 if k == 'intd' else 0 if k in LOOP else len(F)//2; Q = Q[r:] + Q[:r]; du = du[r:] + du[:r]
        Q[0].save(f'assets/gif/{k}_{L}.gif', save_all=True, append_images=Q[1:], duration=du, loop=0, optimize=True)
        print(k, L, os.path.getsize(f'assets/gif/{k}_{L}.gif')//1024, flush=True)
