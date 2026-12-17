import struct, collections

path = r"D:\wyash\Documents\MIDI\Old-Dog-Tray-Reharm.mid"
data = open(path,'rb').read()
pos = 0
def rd(n):
    global pos
    b = data[pos:pos+n]; pos += n; return b
def rv():
    global pos
    v = 0
    while True:
        b = data[pos]; pos += 1
        v = (v<<7)|(b&0x7F)
        if not (b&0x80): return v
assert rd(4)==b'MThd'
hlen = struct.unpack('>I',rd(4))[0]
fmt,ntrk,div = struct.unpack('>HHH',rd(6))
if hlen>6: rd(hlen-6)
PPQ = div; tracks=[]
for t in range(ntrk):
    assert rd(4)==b'MTrk'
    ln = struct.unpack('>I',rd(4))[0]; end=pos+ln; evs=[]; run=None; ta=0
    while pos<end:
        ta += rv(); st=data[pos]
        if st & 0x80: pos+=1; run=st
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

OFF = 7200; BAR = 3840
def bar_beat(t):
    return (t-OFF)//BAR + 1, ((t-OFF)%BAR)/960 + 1

mel = notes_of(0); pf = notes_of(3); h1 = notes_of(1); h2 = notes_of(2)

print("=== STRUCTURE: bars containing each section's opening gesture ===")
# note counts per bar for melody
cnt = collections.Counter(bar_beat(s)[0] for (s,e,p,v) in mel)
print("melody notes per bar:")
print("  " + " ".join(f"{b}:{cnt[b]}" for b in sorted(cnt)))
print("\nmelody bars 1-12 == bars 19-30 ?",
      [p for (s,e,p,v) in mel if 7200+12*BAR <= s < 7200+18*BAR] ==
      [p for (s,e,p,v) in mel if 7200 <= s < 7200+6*BAR] or "compare below")
def pseq(a,b):
    return [p for (s,e,p,v) in mel if 7200+a*BAR <= s < 7200+b*BAR]
print("  bars 1-6  :", pseq(0,6))
print("  bars 7-12 :", pseq(6,12))
print("  bars 13-18:", pseq(12,18))
print("  bars 19-24:", pseq(18,24))
print("  bars 25-30:", pseq(24,30))
print("  bars 31-36:", pseq(30,36))
print("  bars 37-44:", pseq(36,44))
print("  bars 45-52:", pseq(44,52))

print("\n=== HARMONY: piano sonority per half-bar (every 1920 ticks) ===")
# build a timeline of piano attacks
atts = collections.OrderedDict()
for (s,e,p,v) in sorted(pf, key=lambda x:x[0]):
    atts.setdefault(s, []).append((p,v))

def chord_name(pcs, bass):
    # crude identification
    if not pcs: return "?"
    return f"bass {nn(bass)} pcs[{' '.join(nn(x) for x in pcs)}]"

cur = None
lines = []
for t in sorted(atts):
    ps = sorted(x[0] for x in atts[t])
    b, beat = bar_beat(t)
    # only report attacks that change the sounding set
    lines.append(f"  m{b:>2} b{beat:4.2f}  {chord_name(sorted(set(ps)), ps[0])}")

# collapse: report only at bar level
print("half-bar chord changes (bar, beat, pitches):")
for l in lines:
    print(l)

print("\n=== HARMONY: sustained piano per bar, one row per bar ===")
# For each bar, list the distinct pitch sets that sound
for bar in range(1, 53):
    t0 = OFF + (bar-1)*BAR; t1 = t0+BAR
    sets = []
    for t in sorted(atts):
        if t0 <= t < t1:
            ps = tuple(sorted(set(x[0] for x in atts[t])))
            if not sets or sets[-1][1] != ps:
                sets.append((t, ps))
    desc = " -> ".join(
        "(b%.2f)[%s]" % (bar_beat(t)[1], " ".join(nn(p) for p in ps)) for (t, ps) in sets)
    print(f"  m{bar:>2}: {desc}")

print("\n=== HARMONY (trk3) per bar, full pitch class inventory + durations ===")
for bar in range(1, 53):
    t0 = OFF + (bar-1)*BAR; t1 = t0+BAR
    ns = [(s,e,p,v) for (s,e,p,v) in pf if t0 <= s < t1]
    if not ns: 
        print(f"  m{bar:>2}: --- (no piano attack)")
        continue
    ps = sorted(set(p for (s,e,p,v) in ns))
    print(f"  m{bar:>2}: {[nn(p) for p in ps]}")

print("\n=== HARMONY PARTS ===")
print("trk1 (upper harmony) onsets:")
for (s,e,p,v) in h1:
    b,beat = bar_beat(s); print(f"  m{b:>2} b{beat:4.2f} {nn(p):>4} dur{e-s}")
print("trk2 (lower harmony) onsets:")
for (s,e,p,v) in h2:
    b,beat = bar_beat(s); print(f"  m{b:>2} b{beat:4.2f} {nn(p):>4} dur{e-s}")
