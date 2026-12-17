import struct, sys, collections

path = r"D:\wyash\Documents\MIDI\Old-Dog-Tray-Reharm.mid"
data = open(path, 'rb').read()

print("filesize", len(data))

pos = 0
def rd(n):
    global pos
    b = data[pos:pos+n]
    pos += n
    return b

def read_varlen():
    global pos
    v = 0
    while True:
        b = data[pos]; pos += 1
        v = (v << 7) | (b & 0x7F)
        if not (b & 0x80):
            return v

assert rd(4) == b'MThd'
hlen = struct.unpack('>I', rd(4))[0]
fmt, ntrk, div = struct.unpack('>HHH', rd(6))
print("header len", hlen, "format", fmt, "ntracks", ntrk, "division", div)
if hlen > 6:
    rd(hlen - 6)

PPQ = div

NOTE_NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def nn(p):
    return f"{NOTE_NAMES[p%12]}{p//12-1}"

all_tracks = []

for t in range(ntrk):
    assert rd(4) == b'MTrk', f"track {t} bad chunk at {pos-4}"
    ln = struct.unpack('>I', rd(4))[0]
    end = pos + ln
    events = []
    running = None
    t_abs = 0
    while pos < end:
        dt = read_varlen()
        t_abs += dt
        st = data[pos]
        if st & 0x80:
            pos += 1
            running = st
        else:
            st = running
        if st == 0xFF:
            mtype = data[pos]; pos += 1
            l = read_varlen()
            payload = data[pos:pos+l]; pos += l
            events.append((t_abs, 'meta', mtype, payload))
        elif st in (0xF0, 0xF7):
            l = read_varlen()
            payload = data[pos:pos+l]; pos += l
            events.append((t_abs, 'sysex', st, payload))
        else:
            hi = st & 0xF0
            ch = st & 0x0F
            if hi in (0x80, 0x90, 0xA0, 0xB0, 0xE0):
                d1 = data[pos]; d2 = data[pos+1]; pos += 2
                events.append((t_abs, 'chan', (hi, ch), (d1, d2)))
            elif hi in (0xC0, 0xD0):
                d1 = data[pos]; pos += 1
                events.append((t_abs, 'chan', (hi, ch), (d1,)))
            else:
                print("UNKNOWN", hex(st), "at", pos)
                break
    pos = end
    all_tracks.append(events)

# Gather tempo map
tempos = []
for ti, evs in enumerate(all_tracks):
    for (t, kind, a, b) in evs:
        if kind == 'meta' and a == 0x51:
            us = int.from_bytes(b, 'big')
            tempos.append((t, ti, us))
tempos.sort()
print("tempos:", [(t, ti, us) for (t, ti, us) in tempos])

# Convert ticks to seconds
def tick_to_sec(tick):
    sec = 0.0
    last = 0
    cur_us = 500000
    for (tt, ti, us) in tempos:
        if tt >= tick:
            break
        sec += (tt - last) / PPQ * (cur_us / 1e6)
        last = tt
        cur_us = us
    sec += (tick - last) / PPQ * (cur_us / 1e6)
    return sec

for ti, evs in enumerate(all_tracks):
    notes = [e for e in evs if e[1] == 'chan' and e[2][0] == 0x90 and e[3][1] > 0]
    metas = [e for e in evs if e[1] == 'meta']
    print(f"\n===== TRACK {ti} : {len(evs)} events, {len(notes)} notes =====")
    for mt, kind, a, b in metas:
        if a == 0x03:
            print("  trackname:", b.decode('latin-1'))
        elif a == 0x01:
            print("  text:", b.decode('latin-1'))
        elif a == 0x02:
            print("  copyright:", b.decode('latin-1'))
        elif a == 0x04:
            print("  instrument:", b.decode('latin-1'))
        elif a == 0x05:
            print("  lyric:", b.decode('latin-1'))
        elif a == 0x2F:
            print("  endoftrack at", mt)
    chans = collections.Counter(e[2][1] for e in evs if e[1] == 'chan')
    print("  channels:", dict(chans))
    progs = [e for e in evs if e[1] == 'chan' and e[2][0] == 0xC0]
    for p in progs:
        print("  program ch", p[2][1], "->", p[3][0])
    ccs = collections.Counter((e[2][1], e[3][0]) for e in evs if e[1] == 'chan' and e[2][0] == 0xB0)
    print("  ccs:", dict(ccs))
    if notes:
        lo = min(n[3][0] for n in notes); hi = max(n[3][0] for n in notes)
        print(f"  range: {nn(lo)} .. {nn(hi)}  (ticks {notes[0][0]}..{notes[-1][0]})")
        print(f"  first note at tick {notes[0][0]} = {tick_to_sec(notes[0][0]):.3f}s ; last at tick {notes[-1][0]} = {tick_to_sec(notes[-1][0]):.3f}s")

# Collect all note events with channel, build full note list with durations
print("\n\n########## FULL NOTE LIST ##########")
allnotes = []
for ti, evs in enumerate(all_tracks):
    open_notes = {}
    for (t, kind, a, b) in evs:
        if kind != 'chan':
            continue
        cmd, ch = a
        if cmd == 0x90 and b[1] > 0:
            open_notes.setdefault((ch, b[0]), []).append((t, b[1]))
        elif cmd == 0x80 or (cmd == 0x90 and b[1] == 0):
            key = (ch, b[0])
            if open_notes.get(key):
                st_t, vel = open_notes[key].pop(0)
                allnotes.append((st_t, t, ch, b[0], vel, ti))
allnotes.sort()
print(f"total notes: {len(allnotes)}")
for (s, e, ch, p, vel, ti) in allnotes:
    print(f"trk{ti} t{s:>6}-{e:>6} ch{ch} {nn(p):>4} ({p:>3}) vel{vel:>3} dur{e-s:>5} | {tick_to_sec(s):7.3f}s - {tick_to_sec(e):7.3f}s")
