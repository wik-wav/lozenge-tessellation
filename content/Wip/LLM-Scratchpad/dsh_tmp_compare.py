import struct, re, collections

# ---------- parse MIDI ----------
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
PPQ = div
tracks=[]
for t in range(ntrk):
    assert rd(4)==b'MTrk'
    ln = struct.unpack('>I',rd(4))[0]; end = pos+ln; evs=[]; run=None; ta=0
    while pos<end:
        ta += rv(); st = data[pos]
        if st & 0x80: pos+=1; run=st
        else: st=run
        if st==0xFF:
            mt=data[pos]; pos+=1; l=rv(); pl=data[pos:pos+l]; pos+=l
            evs.append((ta,'meta',mt,pl))
        elif st in (0xF0,0xF7):
            l=rv(); pl=data[pos:pos+l]; pos+=l
        else:
            hi=st&0xF0; ch=st&0x0F
            if hi in (0x80,0x90,0xA0,0xB0,0xE0):
                d1=data[pos]; d2=data[pos+1]; pos+=2; evs.append((ta,'chan',(hi,ch),(d1,d2)))
            else:
                d1=data[pos]; pos+=1; evs.append((ta,'chan',(hi,ch),(d1,)))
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

mel = notes_of(0)

# ---------- parse ABC ----------
abc = """D | D G F G A3 A | B A F D B3 B | B2 ^A B d2 c =A |
(GF) G B A2 zD | D G F G A3 A | B2 A F D B3 B |
B c E A G2 F2 | G6 z2 | d2 A2 A2 AB | G4 D4 |
d2 A A A2 G A | B6 zD | D G F G A2 z A |
B A F D B3 B | B c E A G2 F2 | G6 z2 |]"""

body = abc.split('|')
tokens = []
for b in body:
    b = b.strip()
    if not b: continue
    # tokens inside the bar
    for m in re.finditer(r'\((\w+)\)|([\^_=]?)([A-Ga-gz])(,*)', b):
        if m.group(1):
            # chord: take top note? mark as chord
            tokens.append(('chord', m.group(1)))
        else:
            acc, letter, oct_ = m.group(2), m.group(3), m.group(4)
            if letter == 'z':
                tokens.append(('rest', None)); continue
            semi = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[letter.upper()]
            semi += {'^':1,'_':-1,'=':0}.get(acc,0)
            base = 60 + semi if letter.islower() else 48 + semi
            base -= 12*len(oct_)
            tokens.append(('note', base))

abc_pitches = [t[1] for t in tokens if t[0]=='note']
print("ABC pitches (G major as written), %d notes:" % len(abc_pitches))
NOTES=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def nn(p): return f"{NOTES[p%12]}{p//12-1}"
print("  " + " ".join(f"{nn(p)}" for p in abc_pitches))

# original in G major, reharm in Eb major (G - 3 semitones). Show ABC transposed to Eb:
print("\nABC transposed down m3 (into Eb major):")
print("  " + " ".join(f"{nn(p-3)}" for p in abc_pitches))

print("\nMIDI lead vocal (trk0), %d notes:" % len(mel))
print("  " + " ".join(f"{nn(p)}" for (s,e,p,v) in mel))

# ---------- alignment on pitch sequence ----------
A = abc_pitches
B = [p for (s,e,p,v) in mel]
print(f"\nlen ABC={len(A)}  len MIDI={len(B)}")

def lcs_report():
    # longest common subsequence with a tolerance of 0 (exact after -3 transposition)
    A2 = [p-3 for p in A]
    n,m = len(A2), len(B)
    dp = [[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            dp[i][j] = dp[i+1][j+1]+1 if A2[i]==B[j] else max(dp[i+1][j], dp[i][j+1])
    print("LCS length (ABC-3 vs MIDI):", dp[0][0])
    i=j=0; pairs=[]
    while i<n and j<m:
        if A2[i]==B[j]: pairs.append((i,j)); i+=1; j+=1
        elif dp[i+1][j] >= dp[i][j+1]: i+=1
        else: j+=1
    print("matched positions:", pairs[:200])
    return pairs

pairs = lcs_report()

# ---------- interval sequence comparison (ignores key entirely) ----------
def ivs(seq):
    return [seq[i+1]-seq[i] for i in range(len(seq)-1)]
print("\nABC interval sequence:")
print(" ", ivs(A))
print("MIDI interval sequence (first %d):" % len(ivs(B)))
print(" ", ivs(B))

# ---------- compare MIDI melody repeated cycle ----------
print("\n=== MIDI melody onsets as (bar, beat) with pitch, bars 1-52, offset 7200 ===")
for (s,e,p,v) in mel:
    bar = (s-7200)//3840 + 1
    beat = ((s-7200)%3840)/960 + 1
    print(f"  m{bar:>2} b{beat:4.2f}  {nn(p):>4} dur{e-s:>5}")

# ---------- how many times does the melody cycle ----------
print("\n=== phrase-start detection: bars containing a long note (>=1440) ===")
for (s,e,p,v) in mel:
    if e-s >= 1440:
        bar = (s-7200)//3840 + 1
        print(f"  m{bar:>2} {nn(p)} dur{e-s}")
