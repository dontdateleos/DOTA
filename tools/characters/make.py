"""Draws the characters used on the app pages and writes them to assets/ch-*.webp.
Run from anywhere: python3 tools/characters/make.py   (needs playwright, pillow and Chrome)
Moving ones are strips of four frames side by side; site.css (.spr) steps through them.
hand.woff2 is Covered By Your Grace (SIL Open Font License), only used to draw the notes."""
import json,math,os,random,re,base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__));A=os.environ.get('OUT') or os.path.join(HERE,'../../assets/')
H=json.load(open(HERE+'/heads.json'))
K='#0D0D0D';O='#FF5A1F';G='#03D23B';C='#F3ECDC';Y='#FFC21A';P='#FF7BAC';B='#2F6BFF';PEN='#1B2FD0'
S=f'stroke="{K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
LINE=os.environ.get('LINE','0')=='1'  # LINE=1 puts a black line round the heads
WEAR=float(os.environ.get('WEAR','1'))  # how worn the ink is
def hd(k,x,y,s,f,rot=0,asleep=False):
    e=H[k]['e']
    if asleep:e=re.sub(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="[\d.]+"/>',lambda m:f'<rect x="{float(m[1])-20}" y="{float(m[2])-8}" width="36" height="16" rx="8"/>',e)
    return f'<g transform="translate({x} {y}) scale({s}) rotate({rot} 256 480)"><path d="{H[k]["d"]}" fill="{f}"{f' stroke="{K}" stroke-width="{6/s}" stroke-linejoin="round"' if LINE else ''}/><g class="e" fill="{K}" color="{K}">{e}</g></g>'
def limb(d,w=15):return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def shoe(x,y,rot=0,flip=1):return f'<g transform="translate({x} {y}) rotate({rot}) scale({flip} 1)"><path d="M-16 -22H12C16 -8 52 -10 56 12V20H-18Z" fill="{C}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M-18 13H56" stroke="{K}" stroke-width="6"/></g>'
def hand(x,y,r=13):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C}" stroke="{K}" stroke-width="6"/>'
def tx(x,y,s,t,f='SG',c=K):return f'<text x="{x}" y="{y}" style="font-family:{f};font-weight:700;font-size:{s}px" fill="{c}">{t}</text>'
def burst(cx,cy,r1,r2,n,a0=0,a1=360,w=.35,jit=.2,seed=1):
    R=random.Random(seed);o=''
    for i in range(n):
        a=math.radians(a0+(a1-a0)*(i+.5)/n);d=math.radians((a1-a0)/n)*w/2;e=r2*(1-R.random()*jit)
        o+=f'M{cx+r1*math.cos(a):.1f} {cy+r1*math.sin(a):.1f}L{cx+e*math.cos(a-d):.1f} {cy+e*math.sin(a-d):.1f}L{cx+e*math.cos(a+d):.1f} {cy+e*math.sin(a+d):.1f}Z'
    return f'<path d="{o}" fill="{K}"/>'
def star(x,y,r,f):return '<path d="M'+'L'.join(f'{x+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5):.1f} {y-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5):.1f}' for i in range(10))+f'Z" fill="{f}" {S}/>'
def bub(x,y,w,h):return f'<path d="M{x} {y}h{w}v{h}h{-w*.45}l-14 22l-4 -22H{x}Z" fill="{C}" {S}/>'
def dial(cx,cy,r,a):return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{C}" {S}/>'+''.join(f'<path d="M{cx} {cy-r+10}v9" {S} transform="rotate({i*30} {cx} {cy})"/>' for i in range(12))+f'<path d="M{cx} {cy}V{cy-r*.58}" {S} transform="rotate({a} {cx} {cy})"/><path d="M{cx} {cy}V{cy-r*.4}" {S} transform="rotate({120+a/12} {cx} {cy})"/><circle cx="{cx}" cy="{cy}" r="8" fill="{O}"/>'
# ---- moving ones: f is the frame, 0 to 3; frame 0 is what Reduce Motion shows
def runner(f):
    up=f%2;j=[0,10,4,14][f];b=''.join(f'<path d="M{x+j} {y}h{w}" stroke="{K}" stroke-width="7" stroke-linecap="round"/>' for x,y,w in[(28,205,54),(14,262,78),(34,318,48),(20,440,52),(40,492,38)])
    if up:b+=limb('M214 386C214 430 222 462 218 500',17)+limb('M224 386C254 414 240 446 200 448',17)+shoe(218,522)+shoe(186,452,58)
    else:b+=limb('M205 395C165 415 128 412 104 446',17)+shoe(102,454,62)+limb('M228 398C262 430 290 440 282 500',17)+shoe(286,522,-8)
    d=-10 if up else 0
    b+=f'<g transform="translate(0 {d})">'+(limb('M196 352C166 366 156 346 152 322',14)+hand(150,314,15)+limb('M236 350C262 366 282 348 284 322',14)+hand(285,314,15) if up else limb('M196 352C160 372 140 352 126 326',14)+hand(124,318,15)+limb('M236 350C268 372 296 356 306 318',14)+hand(308,312,15))+hd('hour',88,158,.48,G,8)+'</g>'
    return b+''.join(f'<path d="M{x-[0,8,2,10][f]} {y+[0,6,0,8][f]}q-10 16 0 22q10 -6 0 -22" fill="{C}" stroke="{K}" stroke-width="4"/>' for x,y in[(108,176),(92,208)])
def chair(f):
    eat=f==2
    b=f'<path d="M62 330V150Q62 104 110 104H290Q338 104 338 150V330Z" fill="{G}" {S}/>'+hd('round',72,34,.5,O)+f'<rect x="58" y="292" width="284" height="80" fill="{G}" {S}/><path d="M26 376V244Q26 212 62 212T98 244V376ZM302 376V244Q302 212 338 212T374 244V376Z" fill="{G}" {S}/><path d="M44 378V390M356 378V390" {S}/>'
    b+=limb('M164 306C160 330 160 336 162 350')+limb('M232 306C230 330 232 336 236 350')+shoe(162,364)+shoe(238,364)
    b+=f'<path d="M160 236L170 308H240L250 236Z" fill="{C}" {S}/><path d="M182 240L186 304M205 240V304M228 240L224 304" stroke="{O}" stroke-width="10"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{C}" stroke="{K}" stroke-width="6"/>' for x,y in[(168,232),(190,220),(214,221),(240,232),(204,236)])
    b+=limb('M112 262C118 286 136 286 156 276',13)+hand(160,274)
    return b+(limb('M284 262C300 232 286 196 262 172',13)+hand(256,168)+f'<circle cx="240" cy="158" r="10" fill="{C}" stroke="{K}" stroke-width="5"/>' if eat else limb(f'M284 262C280 286 268 {286-f*3} 252 {276-f*4}',13)+hand(250,274-f*4))
def clock(f):
    return (burst(300,214,82,122,20,f*9,360+f*9,.4,.2,2)+limb('M128 312C126 340 122 350 122 366',16)+limb('M164 312C168 340 172 350 172 366',16)+shoe(118,371)+shoe(186,371)
     +limb('M92 262C58 268 40 292 62 318',14)+hand(68,322)+hd('bob',26,88,.46,Y)+dial(300,214,66,f*90)+limb('M190 270C214 292 236 284 248 262',14)+hand(250,258,14))
def sitter(k,c):
    def g(f):
        a,b=[((140,262),(174,270)),((150,258),(168,272)),((158,250),(160,272)),((150,258),(168,272))][f];ra,rb=[(0,0),(-12,6),(-24,12),(-12,6)][f]
        return limb('M74 208C40 214 34 170 44 150',13)+hd(k,0,8,.4,c)+limb(f'M88 206C122 196 142 204 140 228L{a[0]} {a[1]}')+limb(f'M110 206C150 194 176 204 174 232L{b[0]} {b[1]}')+shoe(a[0]-4,a[1]+14,ra)+shoe(b[0],b[1]+14,rb)
    return g
def nap(k,c,prop):
    def g(f):
        n=[3,1,2,3][f];z=''.join(tx(x,y,s,'z') for x,y,s in[(208,74,34),(232,44,46),(264,16,58)][:n])
        return f'<g transform="translate(26 0)">{prop}</g>'+limb('M118 176C160 168 190 184 232 180')+limb('M118 184C160 192 200 186 278 184')+f'<g transform="translate(240 174) rotate(-80)">{shoe(0,0)}</g><g transform="translate(292 176) rotate(-72)">{shoe(0,0)}</g>'+hd(k,-6,-18+[0,2,3,1][f],.42,c,-9,True)+limb('M146 140C176 150 176 176 196 184',13)+hand(200,184,12)+z
    return g
BOTTLE=f'<path d="M330 194V120q0 -10 10 -10h20q10 0 10 10V194Z" fill="{B}" {S}/><rect x="338" y="92" width="24" height="18" fill="{K}"/>'
TUB=f'<path d="M330 192L318 146L374 134L386 184Z" fill="{C}" {S}/><path d="M340 146L349 186M358 142L367 184" stroke="{O}" stroke-width="10"/><circle cx="406" cy="184" r="10" fill="{C}" stroke="{K}" stroke-width="5"/><circle cx="430" cy="186" r="9" fill="{C}" stroke="{K}" stroke-width="5"/>'
CLOCK=dial(360,150,44,0)
def lost(f):
    a=[0,-3,-5,-2][f];y=[0,-7,-2,5][f]
    page=f'<g transform="translate({590+f*3} {196+y}) rotate({[8,3,-4,2][f]})"><path d="M0 0H64L88 24V112H0Z" fill="{C}" {S}/><path d="M64 0V24H88" fill="none" {S}/><circle cx="34" cy="50" r="6"/><circle cx="58" cy="50" r="6"/><path d="M22 80H66" {S}/></g>'
    arms=limb([f'M592 262C566 252 556 236 548 214','M592 262C562 262 550 256 536 248','M592 262C566 276 556 286 548 296','M592 262C562 262 550 256 536 248'][f],12)+limb(['M682 250C708 262 716 280 716 298','M682 250C712 250 724 246 736 238','M682 250C704 236 712 222 714 204','M682 250C712 250 724 246 736 238'][f],12)
    return (f'<path d="M262 232L548 {120+a*4}V{318+a*2}Z" fill="{Y}"/>'+arms+page
     +limb('M122 280C118 312 112 326 112 340',16)+limb('M160 280C168 312 176 324 178 340',16)+shoe(108,349)+shoe(182,349)+limb('M78 236C44 246 38 280 58 300',14)+hand(62,304)
     +hd('point',6,56,.46,P)+f'<g transform="rotate({a} 230 236)"><rect x="190" y="218" width="58" height="32" rx="6" fill="{B}" {S}/><path d="M248 218L278 204V264L248 250Z" fill="{C}" {S}/></g>'+limb('M150 250C168 268 184 264 200 252',14)+hand(206,248,14)
     +f'<path d="M524 340q18 -20 36 0t36 0t36 0t36 0t36 0t36 0" fill="none" {S} transform="translate({-f*9} 6)"/>')
MOVE={'runner':('4 146 352 400',352,runner),'chair':('10 0 380 396',380,chair),'clock':('30 60 396 336',396,clock),
 'nap-up':('-10 -40 414 244',414,nap('hour',G,BOTTLE)),'nap-pr':('-10 -40 478 244',478,nap('round',O,TUB)),'nap-dp':('-10 -40 446 244',446,nap('bob',Y,CLOCK)),
 'sit-up':('24 0 212 316',212,sitter('tall',B)),'sit-pr':('24 0 212 316',212,sitter('wide',G)),'sit-dp':('24 0 212 316',212,sitter('quiff',P)),
 'lost':('20 70 730 304',730,lost)}
FEAT={'up':[f'<path d="M8 238H60L78 205L102 268L122 238H292" fill="none" {S}/>'+burst(165,120,100,146,18)+hd('round',62,26,.42,G),
 limb('M112 210C80 190 70 140 72 92',13)+limb('M188 210C220 190 230 140 228 92',13)+hd('tall',72,82,.36,B)+f'<path d="M20 72H280" {S}/>'+''.join(f'<rect x="{x}" y="{y}" width="20" height="{h}" rx="6" fill="{O}" {S}/>' for x,y,h in[(18,34,78),(42,20,106),(238,20,106),(262,34,78)])+hand(78,74,14)+hand(222,74,14)+shoe(96,280,0,-1)+shoe(196,280),
 f'<circle cx="150" cy="172" r="98" fill="{C}" {S}/><rect x="134" y="38" width="32" height="34" fill="{K}"/><path d="M228 88l18 -18" {S}/>'+''.join(f'<path d="M150 84v14" {S} transform="rotate({i*30} 150 172)"/>' for i in range(12))+f'<path d="M150 172V100A72 72 0 0 1 212 208Z" fill="{G}" {S}/><circle cx="150" cy="172" r="9"/>',
 hd('wide',22,24,.5,O)+f'<g transform="translate(196 92) rotate(-28)"><rect x="-54" y="-20" width="108" height="40" rx="20" fill="{C}" {S}/><rect x="-18" y="-20" width="36" height="40" fill="{C}" {S}/><circle cx="-6" cy="-6" r="3"/><circle cx="6" cy="6" r="3"/><circle cx="6" cy="-6" r="3"/><circle cx="-6" cy="6" r="3"/></g>',
 f'<path d="M96 44q-14 18 0 36t0 36M150 34q-14 18 0 36t0 36M204 44q-14 18 0 36t0 36" fill="none" {S}/><circle cx="104" cy="156" r="30" fill="{O}" {S}/><circle cx="196" cy="156" r="30" fill="{P}" {S}/><circle cx="150" cy="146" r="34" fill="{C}" {S}/><circle cx="150" cy="146" r="14" fill="{Y}" {S}/><path d="M34 164H266C266 236 214 268 150 268S34 236 34 164Z" fill="{B}" {S}/><circle cx="130" cy="208" r="7"/><circle cx="168" cy="208" r="7"/>'],
'pr':[''.join(star(x,y,34,O if i<4 else C) for i,(x,y) in enumerate([(44,120),(98,92),(154,82),(210,92),(260,122)]))+hd('hour',72,140,.31,B)+burst(150,300,150,172,9,215,325,.3,0),
 hd('round',-14,112,.27,O)+hd('tall',78,112,.27,G)+hd('point',184,112,.27,P)+f'<path d="M8 256H292" {S}/><path d="M238 26V96M238 96l-15 -17M238 96l15 -17" fill="none" {S}/>',
 bub(22,20,96,58)+star(48,49,14,O)+star(88,49,14,O)+bub(178,30,96,58)+f'<path d="M196 52h58M196 68h36" {S}/>'+hd('wide',-16,108,.36,Y)+hd('quiff',122,112,.36,P),
 f'<circle cx="226" cy="196" r="66" fill="{C}" {S}/>'+''.join(f'<circle cx="{226+34*math.cos(a):.0f}" cy="{196+34*math.sin(a):.0f}" r="13"/>' for a in[i*1.2566-1.57 for i in range(5)])+f'<circle cx="226" cy="196" r="6"/>'+hd('round',-14,38,.46,O)+f'<path d="M52 104H182Q188 146 158 146Q138 146 128 132Q112 148 92 146Q58 146 52 104Z"/><rect x="104" y="117" width="28" height="11" rx="5" fill="{C}"/><rect x="146" y="117" width="26" height="11" rx="5" fill="{C}"/>',
 f'<path d="M150 14L110 52H190Z" fill="none" {S}/><rect x="40" y="52" width="220" height="222" fill="{Y}" {S}/><rect x="66" y="78" width="168" height="170" fill="{C}" {S}/><clipPath id="fr"><rect x="70" y="82" width="160" height="162"/></clipPath><g clip-path="url(#fr)">'+hd('spikes',56,84,.37,B)+'</g>'],
'dp':[f'<path d="M150 10L30 288H270Z" fill="{Y}" {S}/>'+hd('bob',58,88,.36,O)+''.join(f'<circle cx="{x}" cy="{y}" r="9"/>' for x in(34,266) for y in(50,110,170)),
 burst(150,190,104,142,22)+dial(150,190,86,0)+hd('wide',84,10,.26,G),
 f'<path d="M50 40H194L226 72V272H50Z" fill="{C}" {S}/><path d="M78 104H160M78 142H194M78 180H176M78 218H140" {S}/><g transform="translate(192 208) rotate(38)"><rect x="-17" y="-120" width="34" height="116" fill="{O}" {S}/><path d="M-17 -4L0 34L17 -4Z" fill="{Y}" {S}/><circle cx="-5" cy="-70" r="4"/><circle cx="8" cy="-70" r="4"/></g>',
 f'<path d="M232 20A52 52 0 1 0 276 96A44 44 0 0 1 232 20Z" fill="{Y}" {S}/>'+hd('tall',18,92,.38,G,-6,True)+tx(144,150,34,'z')+tx(160,112,46,'z')+f'<path d="M14 288V228Q14 200 60 204Q120 214 160 204Q240 190 286 216V288Z" fill="{B}" {S}/>',
 ''.join(f'<rect x="{18+i*39}" y="{270-h}" width="30" height="{h}" fill="{f}" {S}/>' for i,(h,f) in enumerate([(70,C),(110,C),(90,C),(140,G),(100,C),(50,C),(36,C)]))+hd('flat',92,38,.19,Y)+f'<path d="M8 272H292" {S}/>']}
CROWD=''.join(hd(*a) for a in[('spikes',150,40,.36,B),('flat',315,8,.38,P),('quiff',480,4,.38,G),('cap',660,46,.36,Y),('tall',30,66,.42,Y),('hour',225,84,.42,G),('round',400,76,.44,C),('wide',570,74,.44,B),('point',745,76,.42,P)])
GRIP=''.join(f'<rect x="{x}" y="{y}" width="24" height="{h}" rx="12" fill="{C}" {S}/>' for x,y,h in[(8,12,46),(32,6,54),(56,8,50)])
NOTE={'note-up':('easy does it',108),'note-pr':('a very long film',84),'note-dp':('one thing',118)}
def b64(p):return base64.b64encode(open(p,'rb').read()).decode()
CSS=f"@font-face{{font-family:SG;src:url(data:font/woff2;base64,{b64(HERE+'/../../assets/space-grotesk.woff2')});font-weight:300 700}}@font-face{{font-family:HW;src:url(data:font/woff2;base64,{b64(HERE+'/hand.woff2')})}}body{{margin:0;font-size:0}}.eyes *{{visibility:hidden}}.eyes .e *{{visibility:visible}}"
def ink(s,k=1):
    # wobble the edge, then wear the ink: fine grain, heavier where a slow, cloudy noise is high
    a='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0'
    return (f'<filter id="ink" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="{.045*k}" numOctaves="2" seed="{s}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{3.6/k}" result="d"/>'
     f'<feTurbulence type="fractalNoise" baseFrequency="{.42*k}" numOctaves="2" seed="8"/><feColorMatrix values="{a}" result="f"/><feTurbulence type="fractalNoise" baseFrequency="{.022*k}" numOctaves="2" seed="21"/><feColorMatrix values="{a}" result="l"/>'
     f'<feComposite in="f" in2="l" operator="arithmetic" k1="0" k2=".5" k3=".5" k4="0"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 -16 {10.6-.6*WEAR}" result="h"/><feComposite in="d" in2="h" operator="in"/></filter>')
def main():
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'));g=b.new_page()
        def draw(vb,body,w,seed=3):
            _,_,vw,vh=map(float,vb.split());h=round(w*vh/vw);g.set_viewport_size({'width':w,'height':h})
            g.set_content(f'<style>{CSS}</style><svg width="{w}" height="{h}" viewBox="{vb}">{ink(seed)}<g filter="url(#ink)">{body}</g><g class="eyes">{body}</g></svg>');g.evaluate('document.fonts.ready');g.wait_for_timeout(60)
            return Image.open(io.BytesIO(g.screenshot(omit_background=True)))
        def save(im,n):im.save(A+f'ch-{n}.webp',quality=82,method=6)
        for n,(vb,vw,f) in MOVE.items():
            fr=[draw(vb,f(i),round(vw*(1.5 if n=='lost' else 1.25)),3+i) for i in range(4)];w,h=fr[0].size;s=Image.new('RGBA',(w*4,h))
            for i,x in enumerate(fr):s.paste(x,(i*w,0))
            save(s,n);print(n,w,h)
        for k,l in FEAT.items():
            for i,x in enumerate(l):save(draw('-8 -8 316 316',x,280),f'{k}-{i+1}')
        save(draw('0 0 1000 262',CROWD,680),'crowd');save(draw('0 0 88 68',GRIP,132),'grip')
        for n,(t,s) in NOTE.items():save(draw('0 20 480 140',tx(6,110,s,t,'HW',PEN)+f'<path d="M4 134H460" {S}/>',480),n)
if __name__=='__main__':main()
