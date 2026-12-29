# Findings, 29 December 2026

One ESP32 (WROOM-32), no WiFi password, listening to public router beacons on channel 1. One room, one day.

| Recording (60 s each) | Wobble, lowest | middle | highest |
|---|---|---|---|
| Empty room, 12:35 (`room-empty-20261229-123554.csv`) | 0.16 dB | 0.28 dB | 0.64 dB |
| People in room, 12:33 (`room-people-20261229-123315.csv`) | 0.73 dB | 1.52 dB | 2.36 dB |

- The two recordings do not overlap. The occupied room wobbled about 5 times more.
- The classifier is trained on these two only. **Accuracy is not known yet**: it needs at least two recordings of each side.
- The labels come from the button that was pressed; nobody checked them another way.
- Still unknown: a person sitting very still, people in the next room, other days, other board positions.
- It does not count people. The number of people was not measured.

## Left out of training (files kept)

- `.board-moved`: two "people" recordings with signal jumps that fit the board being moved.
- `.discarded`: an "empty" recording made while two people were in the room.
- `.incomplete`: two recordings cut short when the USB link froze.

## Other things learned

- Three signals from one router moved together (correlation 0.97), so the wobble is real and not reading noise.
- No nearby router sends beacons with detailed channel data (CSI); all use the old 1 Mbps format.
- Signal readings repeated at one spot differ by 2.6 dB on average, 11 dB at most.
- Our board's USB link failed above 115200 baud and once froze. Unplugging it, or `usbreset`, fixed it.
