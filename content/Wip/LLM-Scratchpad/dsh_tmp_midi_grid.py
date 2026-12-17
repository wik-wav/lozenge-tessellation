import struct, collections

path = r"D:\wyash\Documents\MIDI\Old-Dog-Tray-Reharm.mid"
data = open(path, 'rb').read()
pos = 0
def rd(n):
    global pos
    b = data[pos:pos+n]; pos += n; return b
def rv():
    global pos
    v = 0
    while True:
        b = data[pos]; pos += 1
        v = (v << 7) | (b & 0x7F)
        if not (b & 0x80): return v

assert rd(4) == b'MThd'
hlen = struct.unpack('>I', rd(4))[0]
fmt, ntrk, div = struct.unpack('>HHH', rd(6))
if hlen > 6: rd(hlen-6)
PPQ = div
tracks = []
for t in range(ntrk):
    assert rd(4) == b'MTrk'
    ln = struct.unpack('>I', rd(4))[0]
    end = pos + ln; evs = []; run = None; ta = 0
    while pos < end:
        ta += rv()
        st = data[pos]
        if st & 0x80:
            pos += 1; run = st
        else:
            st = run
        if st == 0xFF:
            mt = data[pos]; pos += 1
            l = rv(); pl = data[pos:pos+l]; pos += l
            evs.append((ta,'meta',mt,pl))
        elif st in (0xF0,0xF7):
            l = rv(); pl = data[pos:pos+l]; pos += l
            evs.append((ta,'sysex',st,pl))
        else:
            hi = st & 0xF0; ch = st & 0x0F
            if hi in (0x80,0x90,0xA0,0xB0,0xE0):
                d1 = data[pos]; d2 = data[pos+1]; pos += 2
                evs.append((ta,'chan',(hi,ch),(d1,d2)))
            else:
                d1 = data[pos]; pos += 1
                evs.append((ta,'chan',(hi,ch),(d1,)))
    pos = end
    tracks.append(evs)

print("=== ALL META EVENTS (non-note) ===")
for ti, evs in enumerate(tracks):
    for (t, k, a, b) in evs:
        if k == 'meta':
            names = {0x00:'seq',0x01:'text',0x02:'copyright',0x03:'trkname',0x04:'instr',
                     0x05:'lyric',0x06:'marker',0x07:'cue',0x20:'chprefix',0x21:'port',
                     0x2F:'EOT',0x51:'tempo',0x54:'smpte',0x58:'timesig',0x59:'keysig',
                     0x7F:'seqspec'}
            nm = names.get(a, hex(a))
            if a == 0x51:
                print(f"trk{ti} t{t} {nm} {int.from_bytes(b,'big')}")
            elif a == 0x58:
                print(f"trk{ti} t{t} timesig {b[0]}/{2**b[1]} clocks={b[2]} 32nds={b[3]}")
            elif a == 0x59:
                print(f"trk{ti} t{t} keysig sf={b[0]} minor={b[1]}")
            elif a in (0x01,0x02,0x03,0x04,0x05,0x06,0x07):
                print(f"trk{ti} t{t} {nm}: {b.decode('latin-1')}")

print("\n=== ALL CHANNEL EVENTS ===")
for ti, evs in enumerate(tracks):
    c = collections.Counter((e[2][0], e[2][1]) for e in evs if e[1]=='chan')
    print(f"trk{ti}:", {f"{k[0]:02x} ch{k[1]}":v for k,v in c.items()})
    for e in evs:
        if e[1]=='chan' and e[2][0] in (0xB0,0xC0,0xE0,0xA0):
            print(f"  t{e[0]} {hex(e[2][0])} ch{e[2][1]} {e[3]}")

# ---- build notes ----
allnotes = []
for ti, evs in enumerate(tracks):
    op = {}
    for (t,k,a,b) in evs:
        if k != 'chan': continue
        cmd, ch = a
        if cmd == 0x90 and b[1] > 0:
            op.setdefault((ch,b[0]), []).append((t,b[1]))
        elif cmd == 0x80 or (cmd == 0x90 and b[1] == 0):
            q = op.get((ch,b[0]))
            if q:
                s,v = q.pop(0); allnotes.append((s,t,ti,ch,b[0],v))
allnotes.sort()

NN = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def nn(p): return f"{NN[p%12]}{p//12-1}"

# ---- find downbeat offset ----
onsets = collections.Counter(n[0] for n in allnotes)
print("\n=== ONSET HISTOGRAM (mod 3840) ===")
mod = collections.Counter(n[0] % 3840 for n in allnotes)
for k in sorted(mod): print(f"  {k:>5} : {mod[k]}")

# candidate: phrase starts. longest note of track0 (melody)
mel = [n for n in allnotes if n[2]==0]
print(f"\nmelody notes: {len(mel)}")

def grid_analysis(offset, barlen=3840):
    print(f"\n\n############ GRID offset={offset} barlen={barlen} (assuming 4/4, PPQ=960) ############")
    for ti in (0,1,2,3):
        tn = [n for n in allnotes if n[2]==ti]
        if not tn: continue
        print(f"\n--- track {ti} ---")
        # group by bar
        bars = collections.defaultdict(list)
        for (s,e,_,ch,p,v) in tn:
            bar = (s-offset)//barlen + 1
            beat = ((s-offset) % barlen)/960 + 1
            bars[bar].append((s,e,p,v,beat))
        for bar in sorted(bars):
            items = sorted(bars[bar])
            s = " | ".join(f"{nn(p)}:{v}(b{beat:.2f},d{(e-st)})" for (st,e,p,v,beat) in items)
            print(f"  m{bar:>3}: {s}")

grid_analysis(7200)

# ---- harmony dump: piano notes sorted, grouped into verticalities ----
print("\n\n############ PIANO (trk3) VERTICALITIES ############")
pf = sorted([n for n in allnotes if n[2]==3], key=lambda x:(x[0],x[4]))
groups = collections.OrderedDict()
for n in pf:
    groups.setdefault(n[0], []).append(n)
for t in sorted(groups):
    ns = sorted(groups[t], key=lambda x:x[4])
    pcs = sorted(set(x[4] for x in ns))
    print(f"t{t:>6} ({(t-7200)/960:7.3f} beats from t7200)  [{' '.join(nn(p) for p in pcs)}]  vel={[x[5] for x in ns]}")
