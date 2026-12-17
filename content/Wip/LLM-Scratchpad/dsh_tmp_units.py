import struct, collections, difflib

path = r"D:\wyash\Documents\MIDI\Old-Dog-Tray-Reharm.mid"
data = open(path,'rb').read()
pos=0
def rd(n):
    global pos
    b=data[pos:pos+n]; pos+=n; return b
def rv():
    global pos
    v=0
    while True:
        b=data[pos]; pos+=1; v=(v<<7)|(b&0x7F)
        if not (b&0x80): return v
assert rd(4)==b'MThd'
hlen=struct.unpack('>I',rd(4))[0]
fmt,ntrk,div=struct.unpack('>HHH',rd(6))
if hlen>6: rd(hlen-6)
tracks=[]
for t in range(ntrk):
    assert rd(4)==b'MTrk'
    ln=struct.unpack('>I',rd(4))[0]; end=pos+ln; evs=[]; run=None; ta=0
    while pos<end:
        ta+=rv(); st=data[pos]
        if st&0x80: pos+=1; run=st
        else: st=run
        if st==0xFF:
            mt=data[pos]; pos+=1; l=rv(); pl=data[pos:pos+l]; pos+=l
            evs.append((ta,'meta',mt,pl))
        elif st in (0xF0,0xF7):
            l=rv(); pl=data[pos:pos+l]; pos+=l
        else:
            hi=st&0xF0
            if hi in (0x80,0x90,0xA0,0xB0,0xE0):
                d1=data[pos]; d2=data[pos+1]; pos+=2; evs.append((ta,'chan',(hi,st&0x0F),(d1,d2)))
            else:
                d1=data[pos]; pos+=1; evs.append((ta,'chan',(hi,st&0x0F),(d1,)))
    pos=end; tracks.append(evs)

def notes_of(ti):
    op={}; out=[]
    for (t,k,a,b) in tracks[ti]:
        if k!='chan': continue
        cmd,ch=a
        if cmd==0x90 and b[1]>0: op.setdefault((ch,b[0]),[]).append((t,b[1]))
        elif cmd==0x80 or (cmd==0x90 and b[1]==0):
            q=op.get((ch,b[0]))
            if q: s,v=q.pop(0); out.append((s,t,b[0],v))
    out.sort(); return out

NN=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def nn(p): return f"{NN[p%12]}{p//12-1}"
OFF=7200; BAR=3840
mel=notes_of(0)

# full sequence with (bar, beat)
seq=[]
for (s,e,p,v) in mel:
    seq.append((s,(s-OFF)//BAR+1, ((s-OFF)%BAR)/960+1, p, e-s))

# Try to find the phrase boundary: where does the 12-bar verse end and the chorus start?
# Use the ABC structure: verse = 12 bars, chorus = 6 bars. So unit = 18 bars = 69120 ticks.
# Test: is the melody of unit 1 (ticks OFF..OFF+18*BAR) equal to unit 2?
def unit(u):
    t0 = OFF + u*18*BAR
    return [(round(b,2), p, d) for (s,b,bt,p,d) in [(s,(s-t0)//BAR+1,((s-t0)%BAR)/960+1,p,e-s) for (s,e,p,v) in mel] if 0 <= s-t0 < 18*BAR]

u0 = unit(0); u1 = unit(1); u2 = unit(2)
print("unit0 notes:", len(u0), "unit1:", len(u1), "unit2:", len(u2))
print("unit1 - unit2 diff:", list(difflib.unified_diff([str(x) for x in u1],[str(x) for x in u2], lineterm='', n=1)) or "IDENTICAL")
print()
print("unit0 - unit1 diff:", list(difflib.unified_diff([str(x) for x in u0],[str(x) for x in u1], lineterm='', n=1)) or "IDENTICAL")
print()
print("unit0 - unit2 diff:", list(difflib.unified_diff([str(x) for x in u0],[str(x) for x in u2], lineterm='', n=1)) or "IDENTICAL")

print("\n\n=== melody by bar within unit (bar offsets 1..18) ===")
for lbl,uu in (("U1(1-18)",u0),("U2(19-36)",u1),("U3(37-54)",u2)):
    print(f"\n{lbl}:")
    bybar=collections.defaultdict(list)
    for (b,p,d) in uu: bybar[int(b)].append((p,d))
    for b in sorted(bybar):
        print(f"  m{b:>2}: " + " ".join(f"{nn(p)}" for (p,d) in bybar[b]))

print("\n\n=== piano chords by bar within unit ===")
pf=notes_of(3)
for lbl,u in (("U1",0),("U2",1),("U3",2)):
    print(f"\n{lbl}:")
    t0=OFF+u*18*BAR
    bybar=collections.defaultdict(list)
    for (s,e,p,v) in pf:
        if t0 <= s < t0+18*BAR:
            bybar[(s-t0)//BAR+1].append((((s-t0)%BAR)/960+1,p))
    for b in sorted(bybar):
        items=sorted(bybar[b])
        grp=[]; last=None
        for (bt,p) in items:
            if last is None or abs(bt-last)>0.5: grp.append([bt,[]])
            grp[-1][1].append(p); last=bt
        s=" -> ".join("(b%.2f)[%s]"%(bt," ".join(nn(p) for p in sorted(set(ps)))) for bt,ps in grp)
        print(f"  m{b:>2}: {s}")

print("\n\n=== exact tick/beat listing for the SECONDS half (bars 31-52) melody ===")
for (s,e,p,v) in mel:
    b=(s-OFF)//BAR+1
    if b>=31:
        bt=((s-OFF)%BAR)/960+1
        print(f"  m{b:>2} b{bt:4.2f} {nn(p):>4} dur{e-s:>5}")
