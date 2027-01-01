# Room Sense

Plug an ESP32 into your laptop and see if someone is moving in the room, using only WiFi signals. No camera, no microphone, no WiFi password.

![Live page showing movement, the room answer and nearby signals](docs/images/live-page.png)

## What it does

- **Detects movement.** Nearby routers broadcast a short public signal about 10 times a second. A moving body disturbs it, and the board measures that.
- **Learns your room.** Record one minute empty and one minute with people. It then answers "Someone is in the room" or "The room looks empty".
- **Lists what is around.** Nearby WiFi networks and Bluetooth devices, by signal strength.
- **Draws a 3D signal map.** Walk around, click where you stand, and see how strong the WiFi is across your floor.

![3D map of WiFi strength measured at 15 points in a room](docs/images/signal-map.png)

Both pictures show real readings. Network names are hidden.

## What it cannot do

- Count people, or say who they are or where they are.
- Reliably notice someone sitting very still. "Looks empty" is not proof that a room is empty.
- See walls or furniture. The 3D map shows signal strength only.
- Cover a whole building. One board senses the area around it, and movement next door can trigger it.

**Do not use it for safety or security.** It is an experiment.

## Does it work?

In our one test room, the signal wobbled about 5 times more with people inside (middle value 1.52 dB, against 0.28 dB when empty), and the two recordings did not overlap. That is one good recording of each, so **the accuracy is not known yet**. See [FINDINGS.md](FINDINGS.md).

## What is next

We want to use two boards to notice someone who is sitting still. The plan, and what other people have found, is in [docs/NEXT-STEPS.md](docs/NEXT-STEPS.md).

## You need

- A classic ESP32 board (ESP32-WROOM-32) and a USB data cable
- Linux with Python 3.10+ and [uv](https://docs.astral.sh/uv/). Tested on Ubuntu only.
- [arduino-cli](https://arduino.github.io/arduino-cli/) to put the program on the board

## Set up the board

This replaces whatever is on the board now.

    arduino-cli core install esp32:esp32@3.3.13 --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
    arduino-cli compile -b esp32:esp32:esp32:PartitionScheme=huge_app --output-dir build firmware
    arduino-cli upload -b esp32:esp32:esp32:PartitionScheme=huge_app,UploadSpeed=115200 -p /dev/ttyUSB0 --input-dir build firmware

## Run

    ./room_sense.py            # add --port if your board is not /dev/ttyUSB0

1. Open http://127.0.0.1:8765 and press **Start now, no password**.
2. Put the board on a table and do not move it.
3. Press **Record empty room** and leave, then **Record people in room** and stay. Each takes one minute.
4. Do both again. The page then shows how often it is right on recordings it has not learned from.

If you move the board, record again. The 3D map is at http://127.0.0.1:8765/map.

Other options: `--selftest` checks the maths on made-up data, `--scan-only` lists nearby signals, `--record` and `--replay` save and play back detailed readings from joined-WiFi mode.

**Joined-WiFi mode** can give finer readings. Choose your 2.4 GHz network on the page; the password goes to the board over USB and is not saved. This mode has not been tested in a real room yet.

**If the page says "No data":** the USB link may be stuck. Unplug the board and plug it back in.

## Privacy

Everything stays on your laptop: the page is only reachable from the same computer. The board reads public router broadcasts and Bluetooth announcements, not anyone's messages or browsing. Tell people when you use it, and only use it in your own space or with permission.

## What is here

| Path | What |
|---|---|
| `firmware/firmware.ino` | ESP32 program |
| `room_sense.py` | Laptop program: reads the board, detects movement, trains the classifier |
| `page.html`, `map.html` | The two web pages |
| `data/` | Our recordings and room map, with router names and addresses replaced |
| `docs/NEXT-STEPS.md` | Two-board test plan |
| `docs/` | Research report on WiFi sensing, with source notes |

To try our recordings, copy `data/recordings/room-*.csv` into `recordings/`. They only fit the room they were made in.
