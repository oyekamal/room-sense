#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyserial"]
# ///
"""Room Sense: one ESP32 + your router. Lists nearby radios and detects movement from WiFi CSI.

  ./room_sense.py                 open the live page, then choose your WiFi there
  (the 3D signal map is on the same page server, at /map)
  ./room_sense.py --scan-only     only list what is around
  ./room_sense.py --replay FILE   play back a recording (no board needed)
  ./room_sense.py --selftest      check the maths on made-up data
"""
import argparse, json, math, pathlib, statistics, sys, threading, time
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = pathlib.Path(__file__).resolve().parent
N_BINS = 51       # WiFi frequency slices the board reports
WINDOW_MS = 1000
CALIBRATE_MS = 15000
MARGIN = 1.6      # knob: raise it for fewer false alarms, lower it for more sensitivity
HOLD_MS = 1500    # stay "moving" this long after the last strong change


def shape(hexdata):
    """Amplitude per slice divided by the frame's mean, so receiver gain changes cancel out."""
    if len(hexdata) != 3 * N_BINS:
        raise ValueError("short CSI frame")
    a = [int(hexdata[i:i + 3], 16) for i in range(0, len(hexdata), 3)]
    m = sum(a) / len(a)
    if m == 0:
        raise ValueError("empty CSI frame")
    return [x / m for x in a]


def checksum(text):
    return f"{sum(text.encode()) & 255:02x}"


class Motion:
    """Movement score = how much the signal's shape varies over one second, against a still-room baseline."""
    def __init__(self):
        self.win, self.base = deque(), []
        self.t0 = self.threshold = None
        self.last_hit = -10**9

    def add(self, ms, shp):
        if self.win and ms < self.win[-1][0]:      # board restarted: its clock went back to zero
            self.__init__()
        self.t0 = ms if self.t0 is None else self.t0
        self.win.append((ms, shp))
        while ms - self.win[0][0] > WINDOW_MS:
            self.win.popleft()
        if len(self.win) < 10:
            return None
        score = statistics.fmean(statistics.pstdev(c) for c in zip(*(s for _, s in self.win)))
        if self.threshold is None:
            self.base.append(score)
            if ms - self.t0 >= CALIBRATE_MS and len(self.base) >= 50:
                q = sorted(self.base)
                self.threshold = q[int(0.95 * (len(q) - 1))] * MARGIN
            return {"score": score, "state": "calibrating"}
        if score > self.threshold:
            self.last_hit = ms
        return {"score": score, "threshold": self.threshold,
                "state": "moving" if ms - self.last_hit < HOLD_MS else "still"}


class Wobble:
    """No-password mode. Score = how many dB the strength of nearby routers slowly wobbles, with reading noise removed.
    A body moving near the path changes many readings in a row; noise changes each reading separately."""
    WINDOW, BIN, STEP, LEARN = 6000, 500, 250, 20000     # milliseconds
    # ponytail: 1 dB is a starting guess, not measured in an empty room. "Learn the quiet room" replaces it.
    GUESS = 1.0

    def __init__(self, learn=False):
        self.heard, self.t0, self.last_step, self.last_hit = {}, None, 0, -10**9
        self.learning, self.base, self.threshold = learn, [], None if learn else self.GUESS

    def one(self, v):
        """Slow wobble of one transmitter, or None when it is not heard often enough."""
        if len(v) < 4 * self.WINDOW // 1000 or statistics.fmean(r for _, r in v) < -85:
            return None
        bins = {}
        for t, r in v:
            bins.setdefault(t // self.BIN, []).append(r)
        if len(bins) < 6:
            return None
        noise = statistics.fmean((b[1] - a[1]) ** 2 for a, b in zip(v, v[1:])) / 2
        slow = statistics.pvariance([statistics.fmean(b) for b in bins.values()]) - noise * len(bins) / len(v)
        return math.sqrt(max(0, slow))

    def add(self, ms, mac, rssi):
        if self.t0 is not None and ms < self.last_step:   # board restarted
            self.__init__(self.learning)
        if self.t0 is None:
            self.t0 = self.last_step = ms
        self.heard.setdefault(mac, deque()).append((ms, rssi))
        if ms - self.last_step < self.STEP or ms - self.t0 < self.WINDOW:
            return None
        self.last_step = ms
        for m in list(self.heard):
            q = self.heard[m]
            while q and ms - q[0][0] > self.WINDOW:
                q.popleft()
            if not q:
                del self.heard[m]
        got = [s for s in (self.one(list(q)) for q in self.heard.values()) if s is not None]
        if not got:
            return None
        score = statistics.fmean(got)
        if self.threshold is None:
            self.base.append(score)
            if ms - self.t0 >= self.LEARN and len(self.base) >= 20:
                q = sorted(self.base)
                self.threshold, self.learning = max(0.4, q[int(0.95 * (len(q) - 1))] * MARGIN), False
            return {"score": score, "state": "calibrating"}
        if score > self.threshold:
            self.last_hit = ms
        return {"score": score, "threshold": self.threshold, "state": "moving" if ms - self.last_hit < HOLD_MS else "still"}


LABELS = ("empty", "people")
SPAN = 10000          # each decision looks at the last 10 seconds


def features(heard):
    """Describe how the signals wobble. Plain signal level is left out on purpose: it drifts and would only fake a good score."""
    w, rows = Wobble(), []
    for v in heard.values():
        slow = w.one(v)
        if slow is None:
            continue
        bins = {}
        for t, r in v:
            bins.setdefault(t // w.BIN, []).append(r)
        b = [statistics.fmean(bins[k]) for k in sorted(bins)]
        rms = lambda q: math.sqrt(statistics.fmean((y - x) ** 2 for x, y in zip(q, q[1:])))
        rows.append((slow, rms([r for _, r in v]), rms(b), max(b) - min(b)))
    if not rows:
        return None
    return [math.log(x + 0.05) for x in [statistics.fmean(c) for c in zip(*rows)] + [max(r[0] for r in rows)]]


def windows(rows, step=1000):
    """Features of every 10-second window in one recording. rows = [(ms, mac, rssi)]"""
    out, heard, last = [], {}, None
    for ms, mac, rssi in rows:
        last = rows[0][0] + SPAN - step if last is None else last
        heard.setdefault(mac, deque()).append((ms, rssi))
        if ms - last >= step:
            last = ms
            for q in heard.values():
                while q and ms - q[0][0] > SPAN:
                    q.popleft()
            f = features({m: list(q) for m, q in heard.items() if q})
            if f:
                out.append(f)
    return out


def fit(groups):
    """Gaussian naive Bayes: mean and spread of each feature for each label."""
    return {lab: [(statistics.fmean(c), max(0.1, statistics.pstdev(c))) for c in zip(*rows)] for lab, rows in groups.items()}


def classify(model, f):
    like = {lab: -sum(((x - m) / s) ** 2 / 2 + math.log(s) for x, (m, s) in zip(f, ps)) for lab, ps in model.items()}
    return max(like, key=like.get)


class Classifier:
    """Learns empty / people from labelled one-minute recordings of THIS room."""
    SECONDS, LEAVE = 60, 20

    def __init__(self, folder):
        self.folder = pathlib.Path(folder)
        self.sets, self.model, self.tested, self.channel = [], None, None, None
        self.recording, self.file, self.failed = None, None, False
        self.recent, self.votes, self.last = deque(), deque(maxlen=5), 0
        for p in sorted(self.folder.glob("room-*.csv")):
            lines = p.read_text().split()
            self.channel = int(lines[0].split("=")[1])
            rows = [(int(a), m, int(r)) for a, m, r in (l.split(",") for l in lines[1:])]
            self.sets.append((p, p.stem.split("-")[1], windows(rows)))
        self.train()

    def groups(self, skip=None):
        g = {}
        for i, (_, lab, rows) in enumerate(self.sets):
            if i != skip and rows:
                g.setdefault(lab, []).extend(rows)
        return g

    def train(self):
        g = self.groups()
        self.model, self.tested = (fit(g) if len(g) == 2 else None), None
        self.votes.clear()
        # Score each recording with a model that never saw it. Windows overlap, so mixing them would cheat.
        if all(sum(s[1] == lab for s in self.sets) >= 2 for lab in LABELS):
            per = {lab: [] for lab in LABELS}
            for i, (_, lab, rows) in enumerate(self.sets):
                m = fit(self.groups(skip=i))
                per[lab] += [classify(m, f) == lab for f in rows]
            if all(per.values()):
                self.tested = {lab: round(100 * statistics.fmean(v)) for lab, v in per.items()}

    def feed(self, ms, mac, rssi):
        if self.recent and ms < self.recent[-1][0]:
            self.recent.clear()
            self.last = 0
        self.recent.append((ms, mac, rssi))
        while ms - self.recent[0][0] > SPAN:
            self.recent.popleft()
        if self.file:
            self.file.write(f"{ms},{mac},{rssi}\n")
        if self.model and ms - self.last >= 1000 and ms - self.recent[0][0] > SPAN * 0.9:
            self.last = ms
            heard = {}
            for t, m, r in self.recent:
                heard.setdefault(m, []).append((t, r))
            f = features(heard)
            if f:
                self.votes.append(classify(self.model, f))

    def record(self, label, state, channel):
        """Blocking: wait for people to leave (empty only), then save one minute."""
        try:
            for phase, secs in (("leave", self.LEAVE if label == "empty" else 0), ("record", self.SECONDS)):
                if phase == "record":
                    self.folder.mkdir(exist_ok=True)
                    path = self.folder / time.strftime(f"room-{label}-%Y%m%d-%H%M%S.csv")
                    tmp = path.with_suffix(".part")
                    with state.lock:
                        self.file = open(tmp, "w")
                        self.file.write(f"channel={channel}\n")
                end = time.time() + secs
                while time.time() < end:
                    self.recording = {"label": label, "phase": phase, "left": round(end - time.time())}
                    time.sleep(0.2)
            with state.lock:
                self.file.close()
                self.file = None
            # Keep it only if readings came in during nearly every second; a USB dropout would teach the wrong thing.
            lines = tmp.read_text().split()[1:]
            enough = len({int(l.split(",")[0]) // 1000 for l in lines}) >= 0.9 * self.SECONDS
            self.failed = not enough
            if enough:
                tmp.replace(path)
            fresh = Classifier(self.folder)
            with state.lock:
                self.sets, self.model, self.tested, self.channel = fresh.sets, fresh.model, fresh.tested, fresh.channel
                self.votes.clear()
        finally:
            self.recording = None

    def discard(self, state):
        """Set the newest recording aside (renamed, not deleted)."""
        if self.sets:
            p = max((s[0] for s in self.sets), key=lambda q: q.stem[-15:])
            p.rename(p.with_suffix(".discarded"))
            fresh = Classifier(self.folder)
            with state.lock:
                self.sets, self.model, self.tested = fresh.sets, fresh.model, fresh.tested
                self.votes.clear()

    def view(self):
        v = list(self.votes)
        return {"counts": {lab: sum(s[1] == lab for s in self.sets) for lab in LABELS}, "recording": self.recording,
                "answer": max(LABELS, key=v.count) if len(v) >= 3 else None, "agree": max(map(v.count, LABELS)) if v else 0,
                "votes": len(v), "failed": self.failed, "trained": self.model is not None, "tested": self.tested}


def unhex(h):
    return bytes.fromhex(h).decode("utf-8", "replace")


class State:
    def __init__(self):
        self.lock = threading.Lock()
        self.networks, self.devices = [], []
        self.status, self.latest, self.rssi, self.shape = "starting", None, None, []
        self.count, self.bad, self.last_ms = 0, 0, 0
        self.history = deque(maxlen=600)
        self.motion = Motion()
        self.last_push = 0
        self.listen = None
        self.room = Classifier(HERE / "recordings")
        self.join = None          # set to a function when a board is attached

    def feed(self, line):
        """Take one line from the board. A damaged line is counted, never fatal."""
        try:
            kind, rest = line.split(",", 1)
            with self.lock:
                if kind == "S":
                    self.status = rest
                    if rest == "ready":
                        self.bad = 0                      # boot text is not data
                    if rest == "scanning_wifi":
                        self.networks = []
                elif kind == "N":
                    rssi, ch, is_open, bssid, name = rest.split(",")
                    self.networks.append({"rssi": int(rssi), "channel": int(ch), "open": is_open == "1", "bssid": bssid, "name": unhex(name)})
                elif kind == "B":
                    rssi, addr, name = rest.split(",")
                    self.devices.append({"rssi": int(rssi), "addr": addr, "name": unhex(name)})
                elif kind == "R":
                    body, check = line.rsplit(",", 1)
                    if checksum(body) != check:
                        raise ValueError("damaged in transit")
                    ms, rssi, _, mac = body.split(",")[1:]
                    ms = int(ms)
                    if not isinstance(self.motion, Wobble):
                        return
                    self.count, self.last_ms = self.count + 1, ms
                    self.room.feed(ms, mac, int(rssi))
                    r = self.motion.add(ms, mac, int(rssi))
                    if r:
                        self.latest = r
                        self.history.append([ms, round(r["score"], 3), r["state"]])
                elif kind == "C":
                    body, check = line.rsplit(",", 1)
                    if checksum(body) != check:
                        raise ValueError("damaged in transit")
                    ms, rssi, data = body.split(",")[1:]
                    ms, shp = int(ms), shape(data)
                    self.count += 1
                    self.rssi, self.shape, self.last_ms = int(rssi), shp, ms
                    r = self.motion.add(ms, shp)
                    if r:
                        self.latest = r
                        if not 0 <= ms - self.last_push < 100:
                            self.last_push = ms
                            self.history.append([ms, round(r["score"], 5), r["state"]])
        except ValueError:
            self.bad += 1

    def snapshot(self):
        with self.lock:
            m = self.motion
            left = max(0, (Wobble.LEARN if isinstance(m, Wobble) else CALIBRATE_MS) - (self.last_ms - m.t0)) / 1000 if m.t0 is not None and m.threshold is None else 0
            return {"status": self.status, "room": self.room.view(), "can_join": self.join is not None, "latest": self.latest, "rssi": self.rssi, "frames": self.count, "bad": self.bad,
                    "calibration_left": round(left), "guess": isinstance(m, Wobble) and m.threshold == Wobble.GUESS, "threshold": m.threshold, "shape": [round(x, 3) for x in self.shape],
                    "history": list(self.history),
                    "networks": sorted(self.networks, key=lambda n: -n["rssi"]),
                    "devices": sorted(self.devices, key=lambda n: -n["rssi"])}

    def recalibrate(self, listening=None):
        """listening: True = start no-password mode with the guess, False = password mode, None = learn again in this mode."""
        with self.lock:
            here = isinstance(self.motion, Wobble)
            self.motion = Wobble(learn=listening is None) if (here if listening is None else listening) else Motion()
            self.shape = []
            self.history.clear()
            self.latest = None


class Survey:
    """WiFi strength measured at places you mark on the floor. Each map is its own file; none is ever overwritten."""
    def __init__(self, path=None):
        self.busy = threading.Lock()
        self.scan = None                                  # set to a function when a board is attached
        old = sorted((HERE / "surveys").glob("map-*.json"))
        self.path = pathlib.Path(path) if path else old[-1] if old else None
        self.data = json.loads(self.path.read_text()) if self.path and self.path.exists() else None

    def new(self, width, length):
        width, length = int(width), int(length)
        if not (2 <= width <= 20 and 2 <= length <= 20):
            raise ValueError("room size")
        (HERE / "surveys").mkdir(exist_ok=True)
        self.path = HERE / "surveys" / time.strftime("map-%Y%m%d-%H%M%S.json")
        self.data = {"width": width, "length": length, "points": []}
        self.save()

    def save(self):
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data))
        tmp.replace(self.path)

    def measure(self, x, y):
        """Scan twice at square (x, y) and keep the average strength of every access point heard."""
        x, y = int(x), int(y)
        d = self.data
        if not d or not (0 <= x < d["width"] and 0 <= y < d["length"]):
            raise ValueError("outside the map")
        heard = {}
        for _ in range(2):
            for n in self.scan():
                heard.setdefault(n["bssid"], [n["name"], []])[1].append(n["rssi"])
        if not heard:
            raise RuntimeError("no networks heard")
        d["points"] = [p for p in d["points"] if (p["x"], p["y"]) != (x, y)]
        d["points"].append({"x": x, "y": y, "aps": {b: {"name": nm, "rssi": round(statistics.fmean(r), 1)} for b, (nm, r) in heard.items()}})
        self.save()

    def undo(self):
        if self.data and self.data["points"]:
            self.data["points"].pop()
            self.save()


def serve(state, port, survey):
    class H(BaseHTTPRequestHandler):
        def reply(self, body, kind):
            self.send_response(200)
            self.send_header("Content-Type", kind)
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/":
                self.reply((HERE / "page.html").read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/map":
                self.reply((HERE / "map.html").read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/survey":
                self.reply(json.dumps({"map": survey.data, "board": survey.scan is not None}).encode(), "application/json")
            elif self.path == "/state":
                self.reply(json.dumps(state.snapshot()).encode(), "application/json")
            else:
                self.send_error(404)

        def do_POST(self):
            # JSON only + local Host: other websites open in the browser cannot drive this page.
            if (self.headers.get("Host") not in (f"127.0.0.1:{port}", f"localhost:{port}")
                    or self.headers.get("Content-Type") != "application/json"):
                return self.send_error(403)
            try:
                size = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(min(size, 2000)) or b"{}")
                if self.path == "/recalibrate":
                    state.recalibrate()
                elif self.path == "/join" and state.join:
                    if not survey.busy.acquire(blocking=False):
                        return self.send_error(409, "measuring")
                    try:
                        state.join(str(body["name"]), str(body["password"]))
                    finally:
                        survey.busy.release()
                elif self.path == "/listen" and state.listen:
                    if not survey.busy.acquire(blocking=False):
                        return self.send_error(409, "measuring")
                    try:
                        state.listen()
                    finally:
                        survey.busy.release()
                elif self.path == "/train":
                    label = body["label"]
                    if label not in LABELS:
                        raise ValueError("label")
                    if state.status != "listening":
                        return self.send_error(503, "start listening first")
                    if not survey.busy.acquire(blocking=False):
                        return self.send_error(409, "busy")

                    def job():
                        try:
                            state.room.record(label, state, state.channel)
                        finally:
                            survey.busy.release()
                    threading.Thread(target=job, daemon=True).start()
                elif self.path == "/train/discard":
                    if not survey.busy.acquire(blocking=False):
                        return self.send_error(409, "busy")
                    try:
                        state.room.discard(state)
                    finally:
                        survey.busy.release()
                elif self.path in ("/map/new", "/map/undo", "/map/measure"):
                    if not survey.busy.acquire(blocking=False):
                        return self.send_error(409, "already measuring")
                    try:
                        if self.path == "/map/new":
                            survey.new(body["width"], body["length"])
                        elif self.path == "/map/undo":
                            survey.undo()
                        elif survey.scan is None or state.status == "joining":
                            return self.send_error(503, "board not ready")
                        else:
                            survey.measure(body["x"], body["y"])
                    finally:
                        survey.busy.release()
                else:
                    return self.send_error(404)
            except (ValueError, KeyError, TypeError):
                return self.send_error(400, "bad request")
            except RuntimeError:
                return self.send_error(503, "scan failed")
            self.reply(b"{}", "application/json")

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", port), H)     # this laptop only
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"\nLive page: http://127.0.0.1:{port}   (Ctrl+C to stop)")


def nearness(rssi):
    return "strong" if rssi > -55 else "medium" if rssi > -75 else "weak"


def print_scan(state):
    s = state.snapshot()
    print("\nWiFi networks (2.4 GHz only):")
    for i, n in enumerate(s["networks"], 1):
        print(f"  {i:2}. {n['name'] or '(hidden)':32.32} {n['rssi']:4} dBm  {nearness(n['rssi'])}")
    print("\nBluetooth devices:")
    for d in s["devices"]:
        print(f"      {d['name'] or '(no name)':32.32} {d['rssi']:4} dBm  {nearness(d['rssi'])}")
    print("\nSignal strength is only a rough hint of distance: walls weaken it too.")
    return s["networks"]


class Board:
    def __init__(self, port, state, record=None):
        import serial
        self.serial, self.port = serial, port
        self.state, self.record, self.error = state, record, None
        self.channel, self.started = None, False
        self.open()
        threading.Thread(target=self._read, daemon=True).start()

    def open(self):
        self.ser = self.serial.Serial(self.port, 115200, timeout=1, write_timeout=2)
        self.ser.dtr = False                              # restart the board so every run scans from fresh
        self.ser.rts = True
        time.sleep(0.2)
        self.ser.rts = False
        time.sleep(0.2)
        self.ser.reset_input_buffer()

    def _read(self):
        """Read forever. If the USB link drops or goes silent, reopen it and carry on in no-password mode."""
        heard = time.time()
        while True:
            try:
                line = self.ser.readline().decode("ascii", "replace").strip()
                if line:
                    heard = time.time()
                    if self.record and line.startswith("C,"):
                        self.record.write(line + "\n")
                    self.state.feed(line)
                    if line == "S,ready" and self.started:
                        if self.channel:
                            self.state.recalibrate(listening=True)
                            self.send(f"LISTEN\t{self.channel}")
                        else:
                            self.state.status = "scan_done"
                elif self.state.status in ("listening", "streaming") and time.time() - heard > 4:
                    raise OSError("board went silent")
            except Exception as e:                        # unplugged, frozen or silent
                self.state.status = "disconnected"
                if not self.started:
                    self.error = f"board disconnected: {e}"
                    return
                try:
                    self.ser.close()
                except Exception:
                    pass
                time.sleep(2)
                try:
                    self.open()
                    heard = time.time()
                    self.state.status = "ready"
                except Exception:
                    heard = time.time()

    def send(self, text):
        self.ser.write((text + "\n").encode())

    def join(self, name, password):
        """Send WiFi details to the board. They are never written to disk."""
        if any(c in name + password for c in "\t\r\n") or len(name) + len(password) > 150:
            raise ValueError("unsupported characters")
        self.state.status = "joining"
        self.state.recalibrate(listening=False)
        self.channel = None
        self.send(f"JOIN\t{name}\t{password}")

    def listen(self):
        """No-password mode, on the channel with the most and strongest routers."""
        power = {}
        for n in self.state.snapshot()["networks"]:
            power[n["channel"]] = power.get(n["channel"], 0) + max(0, n["rssi"] + 85)
        if not power:
            raise RuntimeError("no networks heard")
        # Stay on the channel the classifier was trained on, or its lessons do not apply.
        self.channel = self.state.channel = self.state.room.channel or max(power, key=power.get)
        self.state.recalibrate(listening=True)
        self.send(f"LISTEN\t{self.channel}")

    def scan(self):
        """One fresh WiFi scan. Puts the page status back afterwards."""
        if self.error:
            raise RuntimeError(self.error)
        before, self.state.status = self.state.status, "measuring"
        self.send("SCAN")
        end = time.time() + 20
        while time.time() < end and self.state.status not in ("scan_done", "scan_failed", "disconnected"):
            time.sleep(0.05)
        got = self.state.status
        if got != "disconnected":
            self.state.status = before
            if before == "listening":
                self.send(f"LISTEN\t{self.channel}")
        if got != "scan_done":
            raise RuntimeError("scan failed")
        return self.state.snapshot()["networks"]

    def wait(self, wanted, seconds, resend=None):
        end = time.time() + seconds
        while time.time() < end:
            if self.error:
                sys.exit(self.error)
            if self.state.status in wanted:
                return self.state.status
            if resend:
                self.send(resend)
            time.sleep(0.5)
        sys.exit(f"The board did not answer (last status: {self.state.status}).")


def selftest():
    import random
    rnd = random.Random(1)

    def frame(ms, moving):
        gain = rnd.uniform(0.7, 1.3)                      # receiver gain jumps must NOT look like movement
        out = ""
        for k in range(N_BINS):
            ripple = 0.35 * math.sin(k / 6 + ms / 150) if moving else 0
            a = 20 * gain * (1 + 0.3 * math.sin(k / 9) + ripple) + rnd.gauss(0, 0.6)
            out += f"{max(0, round(8 * a)):03x}"
        body = f"C,{ms},-50,{out}"
        return f"{body},{checksum(body)}"

    st, seen = State(), {}
    for ms in range(0, 40000, 25):
        st.feed(frame(ms, 20000 <= ms < 28000))
        if st.latest:
            seen[ms] = st.latest["state"]
    assert seen[10000] == "calibrating"
    assert all(v == "still" for t, v in seen.items() if 15100 < t < 20000), "false alarm in a still room"
    assert all(v == "moving" for t, v in seen.items() if 21000 < t < 28000), "missed movement"
    assert all(v == "still" for t, v in seen.items() if t > 31000), "stuck on moving"
    for junk in ("", "C,1,2", "C,5,-40,zz", "hello", "N,-40,1,0,aa,zz", "C,5,-40,00", frame(9, False).replace("-50", "-51")):
        st.feed(junk)
    assert st.bad == 7
    st.feed(frame(5, False))                              # clock went back: must recalibrate, not crash
    assert st.motion.threshold is None
    w, seen = Wobble(), {}                                # no-password mode: noise only, then a slow wobble
    for ms in range(0, 40000, 100):
        swing = 3 * math.sin(ms / 400) if ms >= 20000 else 0
        for i in range(3):
            r = w.add(ms, f"m{i}", round(-65 + swing + rnd.gauss(0, 1.5)))
            if r:
                seen[ms] = r["state"]
    assert all(v == "still" for t, v in seen.items() if t < 20000), "noise mistaken for movement"
    assert all(v == "moving" for t, v in seen.items() if t > 25000), "slow wobble missed"
    def fake(moving, seed, n=60000):                      # classifier: must learn a real difference...
        q, ph = random.Random(seed), seed
        return [(ms, f"m{i}", round(-65 + (2 * math.sin(ms / 500 + ph) if moving else 0) + q.gauss(0, 1.5))) for ms in range(0, n, 100) for i in range(3)]

    def score(kinds):
        c = Classifier(HERE / "no-such-folder")
        c.sets = [(None, lab, windows(fake(mv, sd))) for sd, (lab, mv) in enumerate(kinds)]
        c.train()
        return c.tested
    good = score([("empty", False), ("people", True)] * 3)
    assert min(good.values()) > 95, good
    same = score([("empty", False), ("people", False)] * 4)  # ...and must NOT claim skill when both rooms are alike
    assert sum(same.values()) / 2 < 70, same
    print("selftest passed (made-up data: it checks the maths, not your room)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", default="/dev/ttyUSB0")
    ap.add_argument("--web", type=int, default=8765)
    ap.add_argument("--scan-only", action="store_true")
    ap.add_argument("--record", action="store_true", help="save CSI frames under recordings/")
    ap.add_argument("--replay")
    ap.add_argument("--survey", help="open this map file instead of the newest one")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    state, survey = State(), Survey(a.survey)
    if a.replay:
        serve(state, a.web, survey)
        prev = None
        for line in open(a.replay):
            if line.startswith("C,"):
                ms = int(line.split(",", 2)[1])
                time.sleep(max(0, min(1000, ms - prev)) / 1000 if prev is not None else 0)
                prev = ms
            state.feed(line.strip())
            if line.startswith("C,"):
                state.status = "streaming"
        print("Replay finished.")
        while True:
            time.sleep(1)

    record = None
    if a.record:
        (HERE / "recordings").mkdir(exist_ok=True)
        path = HERE / "recordings" / time.strftime("csi-%Y%m%d-%H%M%S.csv")
        record = open(path, "w", buffering=1)
        print("Recording to", path)
    b = Board(a.port, state, record)
    if not a.scan_only:
        serve(state, a.web, survey)
    b.wait({"ready"}, 15, resend="HELLO")
    print("Looking around (about 15 seconds)...")
    b.send("SCAN")
    b.wait({"scan_done"}, 60)
    print_scan(state)
    if a.scan_only:
        return
    b.started = True
    state.join, state.listen, survey.scan = b.join, b.listen, b.scan
    print("\nNow choose your WiFi on the live page.")
    while not b.error:
        time.sleep(1)
    sys.exit(b.error)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
