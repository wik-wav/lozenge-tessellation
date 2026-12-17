import struct, collections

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
hl=struct.unpack('>I',rd(4))[0]
fmt,ntrk,div=struct.unpack('>HHH',rd(6))
if hl>6: rd(hl-6)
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
DA=collections.Counter()
for (s,e,p,v) in mel: DA[e-s]+=1
print("melody duration histogram:", dict(sorted(DA.items())))

print("\n\n############ UNIT 1, BAR BY BAR, WITH 2-BAR PHRASE GROUPINGS ############")
bybar=collections.defaultdict(list)
for (s,e,p,v) in mel:
    b=(s-OFF)//BAR+1
    if b<=16:
        bybar[b].append((((s-OFF)%BAR)/960+1, p, e-s))
for b in range(1,17):
    items=sorted(bybar.get(b,[]))
    print(f"  m{b:>2}: " + "  ".join(f"{nn(p)}({d})" for (bt,p,d) in items))

print("\n############ 2-BAR PHRASE UNITS (unit 1) ############")
for ph in range(8):
    b0=ph*2+1
    notes=[]
    for b in (b0,b0+1):
        notes += sorted(bybar.get(b,[]))
    tot=sum(n[2] for n in notes)
    print(f"\n  PHRASE {ph+1} (bars {b0}-{b0+1}): {len(notes)} notes, {tot} ticks of sound")
    print("    " + " ".join(f"{nn(p)}:{d}" for (bt,p,d) in notes))

print("\n\n############ NOTE COUNTS + TICKS PER 2-BAR PHRASE, ALL 3 UNITS ############")
for u in range(3):
    print(f"  unit {u+1}: ", end="")
    for ph in range(8):
        b0=u*18+ph*2+1
        n=[x for b in (b0,b0+1) for x in bybar_all.get(b,[])] if False else None
    print()

bybar_all=collections.defaultdict(list)
for (s,e,p,v) in mel:
    bybar_all[(s-OFF)//BAR+1].append((((s-OFF)%BAR)/960+1, p, e-s))
for u in range(3):
    out=[]
    for ph in range(8):
        b0=u*18+ph*2+1
        n=[x for b in (b0,b0+1) for x in bybar_all.get(b,[])]
        out.append(f"P{ph+1}:{len(n)}n/{sum(x[2] for x in n)}t")
    print(f"  unit {u+1}: " + "  ".join(out))

print("\n\n############ CHORUS SECTION (bars 9-16) MELODY, ALL UNITS ############")
for u in range(3):
    print(f"\n  --- unit {u+1} chorus ---")
    for b in range(u*18+9, u*18+17):
        items=sorted(bybar_all.get(b,[]))
        print(f"    m{b:>2}: " + "  ".join(f"{nn(p)}({d})" for (bt,p,d) in items))

print("\n\n############ PIANO UNDER THE CHORUS (unit 1) ############")
pf=notes_of(3)
for b in range(9,17):
    t0=OFF+(b-1)*BAR
    ns=sorted([(s,e,p) for (s,e,p,v) in pf if t0<=s<t0+BAR])
    # group simultaneous
    grp=[]; last=None
    for (s,e,p) in ns:
        if last is None or s-last>0:
            grp.append((s,[])); 
        grp[-1][1].append(p); last=s
    print(f"  m{b:>2}: " + " -> ".join("b%.2f[%s]"%(((s-t0)/960+1), " ".join(nn(x) for x in sorted(set(ps)))) for s,ps in grp if ps))
