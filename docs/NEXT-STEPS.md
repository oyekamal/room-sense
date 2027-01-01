# Next steps: can two boards notice someone sitting still?

Written 1 January 2027. Nothing on this page has been tested by us yet, except where it says so.

Today one ESP32 listens to nearby routers. It notices movement, but it can miss a person who sits still. Next we want to use two boards: one sends, one listens, and we measure the space between them.

## What other people have done

| Work | What they did | Limits |
|---|---|---|
| [312 hours in a living room](https://arxiv.org/abs/2602.10823) (preprint) | Nine ESP32-C3 boards, checked with a camera. Found 100% of walking and 98% of empty time | Found only 38% of sitting still, at 1.4 readings a second. One link did better than all 72 links together, but both were close to guessing over the 12 days (AUC 0.54 and 0.49, where 0.5 is a guess) |
| [SA-WiSense](https://arxiv.org/abs/2507.17623) (preprint) | Measured breathing with ESP32 at 120 readings a second. At least 91.2% of readings were within 1 breath a minute, up to 8 m away | Five people, sitting still, one at a time |
| [ESP32 with groups of 1 to 10](https://arxiv.org/abs/2601.02177) (preprint) | Tried six ways to tell people apart by their walk | Best result 56%. The authors blame the hardware |
| [ESPectre](https://github.com/francescopace/espectre) | Open motion sensor for one ESP32. Shares recordings of empty rooms, still people and movement | Still-person detection is planned for its next release, not finished |
| [Fresnel Guard](https://github.com/adriancubasalvarez/fresnel-guard) | Two ESP32 boards notice when someone crosses the line between them, with no router | Notices crossing, not a person sitting still |
| [DensePose from WiFi](https://arxiv.org/abs/2301.00250) (preprint) | Body poses from 3 sending and 3 receiving antennas | Eight people. Person-finding score fell from 87.2 to 51.8 in a new layout |
| [WhoFi](https://arxiv.org/abs/2507.12869) (preprint) | Matched people by their walk, 95.5% correct | 14 people in one test area. Other rooms not tested |
| [KIT study](https://www.kit.edu/kit/english/pi_2025_069_the-spy-who-came-in-from-the-wifi-beware-of-radio-network-surveillance.php) | Identified people with normal WiFi equipment, almost 100% of 197 people | Shows the privacy risk. We do not want to do this |
| [ZaiNar](https://zainartech.com/) | Company that finds the position of devices from exact signal timing | Different goal. We found no independent accuracy test |

**What we take from this:** use one good pair of boards rather than many, take many readings a second, and test on recordings the program has not learned from.

## Step 1: public recordings, no board needed

Use ESPectre's shared recordings to check whether "still person" and "empty room" can be separated at all. If they cannot, we learn that cheaply.

## Step 2: two-board test

**Bring:** two ESP32 boards, two USB *data* cables, a charger or power bank for the sending board, tape, and an extra camera if the laptop camera cannot see the whole room.

**Before putting our program on a board:** save what is on it now. Uploading replaces it.

**Set up**

1. Put the boards 2 to 4 m apart at about waist height, with a chair near the line between them. Tape their places.
2. The sending board only needs power. The listening board connects to the laptop.
3. Put the laptop where its camera sees both boards, the chair and the door. Do not move anything after this.
4. Turn off fans if possible. Note anything else that moves.

**Record**, 3 minutes each, in a different order every round:

| Recording | What happens |
|---|---|
| Empty | Everyone leaves, including the person at the laptop. Door closed |
| Walking | One person walks around normally |
| Sitting still | One person sits on the chair and breathes normally |
| Next room | Test room empty, one person walks outside it |

Do three rounds, about 36 minutes of recording. Then repeat on another day.

**The camera checks the labels.** It takes a picture every few seconds with the same clock as the WiFi readings, so we can see who was really in the room. This fixes a problem from our first test, where a recording marked "empty" had two people in it. The WiFi program never uses the pictures to decide.

**How we judge it.** Train on two rounds, test on the third, and swap until each round was tested once. Our targets, chosen before seeing any data:

- Sitting still is noticed at least 80% of the time.
- An empty room is called occupied at most 5% of the time.
- "Next room" is reported separately, whatever the result.

If sitting still fails, we say so and try another board position before changing the maths.

## Code still to write

- A small program for the sending board: a steady stream of short signals, no WiFi password.
- A listening mode that accepts only our own sending board.
- Camera pictures saved with the time, next to each recording.
- A breathing-speed check, about 10 to 30 breaths a minute. The program now uses signal strength only; SA-WiSense also needed signal phase, which our board does not send to the laptop yet.

**Known limit:** our first board's USB link failed above 115200 baud. That may be too slow for full detail 100 times a second, so we may send fewer readings. Breathing is slow, so fewer can still be enough.

## Camera and privacy

- Tell everyone who may be in view, and get their agreement before recording.
- Pictures stay out of this repository (`/camera/` is ignored by git) and are deleted after the labels are checked.
- If an AI assistant reviews the pictures, they are sent to that service. Agree to that first too.
- The goal is "is someone here?", never "who is it?".
