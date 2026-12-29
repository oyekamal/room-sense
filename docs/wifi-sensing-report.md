# WiFi can sense walls, with big catches

WiFi signals can find some walls, but no demonstration was found of an ordinary home router, sitting still, drawing a floor plan. The real wall pictures come from labs that **move the receiver** with robots, drones or scanning rigs, over areas of a few metres. Phone-based floor plans mostly work another way: they see where people walk and guess the walls from that. **We found no confident match for the viral post you described.** X, TikTok, Instagram, YouTube and Reddit could not be searched properly, so it can still be out there. The most widely shared project we found, RuView, is about sensing people, not mapping walls. A hobbyist in Pakistan can build a cheap motion sensor with WiFi, but for a real floor plan a laser meter or a LiDAR (a laser distance scanner) is the better tool.

## The post you saw is still unidentified

No large news story or viral item from October to December 2026 showed WiFi finding walls and making a floor map. The table lists the nearest candidates. The "match" column is our judgement, and every match is weak.

| What you may have seen | What it really shows | Our match |
|---|---|---|
| [RuView](https://github.com/ruvnet/RuView), a very popular code project with the headline "See through walls with WiFi" | People: presence, breathing, body pose. No wall or floor-plan feature in its main description | Low to moderate. Widely seen, wrong subject |
| [MIT's RISE system](https://news.mit.edu/2026/generative-ai-improves-wireless-vision-system-sees-through-obstructions-0319), March 2026 | A room drawn from radio reflections. It uses mmWave radar (very short radio waves), **not WiFi** | Low to moderate |
| [WaveMap](https://github.com/loudest/wavemap), created 18 December 2026 | Claims to find walls with WiFi from how people walk. It had 1 star (almost no followers) | Low |
| [QuadRF](https://www.jeffgeerling.com/blog/2026/quadrf-can-spot-drones-and-see-wifi-through-my-wall/), July 2026 | A $499 antenna device that shows WiFi sources through a wall as coloured blobs. It does not draw walls | Low |
| [WiFi heatmap tools](https://github.com/hnykda/wifi-heatmapper) | Signal strength painted on a floor plan that **you** supply | Possible source of confusion |

WaveMap is the closest in words. Its own [feature notes](https://github.com/loudest/wavemap/blob/HEAD/docs/features.md) say that with one laptop the walking paths and walls are not true measurements. Real wall finding needs several devices or its simulator, and its demo images come from simulator mode. We found no independent test of it.

Old work also returns as "new", such as a [2017 German study on WiFi holograms](https://www.digitaltrends.com/cool-tech/wi-fi-radiation-transparent-walls/). A screenshot would settle this. Stick figures suggest RuView or a university pose study. Walls that appear while someone walks suggest something like WaveMap.

## Wall pictures are real when something moves

WiFi is a radio wave. It gets weaker when it passes through things, and it bounces off them. A computer can read two kinds of information from it. **RSSI** is one number for signal strength. **CSI** (channel state information) is richer: it says how the signal changed on each of many narrow frequency slices. By measuring from many positions, software can work backwards to where the blocking or bouncing objects are.

A University of California, Santa Barbara lab has shown the clearest results. Two ground robots stayed outside an area, one sending and one receiving, and [imaged structures behind brick and concrete walls](https://web.ece.ucsb.edu/~ymostofi/papers/TVT15_DepatlaBucklandMostofi.pdf) in areas of about 3 to 5.7 metres a side. Later, two drones [built 3D images of a small brick structure](https://web.ece.ucsb.edu/~ymostofi/papers/KaranamMostofi_IPSN17.pdf). In sample checks, one wall distance came out as **1.50 m against a true 1.48 m**, and another as 1.12 m against 1.08 m. These were small, controlled test sites, not a furnished home.

| Demonstrated work | What had to move or be added | Result |
|---|---|---|
| [Robot and drone imaging](https://web.ece.ucsb.edu/~ymostofi/SeeThroughImaging) | Two robots or drones with known positions | Rough shapes of small structures |
| [Wiffract, 2022](https://web.ece.ucsb.edu/~ymostofi/papers/PallaproluKoranyMostofi_MobiCom2022.pdf) | Receiver moved over a grid about 2 m by 1.2 m | Read letter-shaped wooden objects through a wall; 86.7% letter accuracy |
| [German WiFi holography, 2017](https://arxiv.org/pdf/1612.03194) | Ordinary router as the source, but an antenna scanned over 3 m by 2 m, plus lab equipment | Imaged a metal cross. The famous "whole building" picture is a **computer simulation** |
| [CrowdInside, 2012](https://arxiv.org/pdf/1209.3794) | People carrying phones; motion sensors did much of the work | Floor shapes in a mall and campus; "high accuracy" is the authors' claim |
| [RISE, MIT](https://arxiv.org/html/2511.14019v1) (mmWave, not WiFi) | Radar stays still, but a person must walk | Drawn walls about **16 cm** from true ones on average |

Physics explains the catches. WiFi's **wavelength** (the length of one wave) is about 5 to 12 cm, so fine detail is hard. **Bandwidth** (how wide a frequency slice the signal uses) limits how well a router can separate two distances. By our calculation, a common 80 MHz channel separates them only if they differ by about **1.9 m**, and the widest 320 MHz by about 0.47 m. Signals also bounce many times before arriving, which is called **multipath**. Smooth walls act [like mirrors](https://web.ece.ucsb.edu/~ymostofi/WiFiReadingThroughWall), so many of them send nothing back to a fixed receiver.

Thick walls also eat the signal. We calculated from [international radio material values](https://www.itu.int/dms_pubrec/itu-r/rec/p/R-REC-P.2040-1-201507-S!!PDF-E.pdf) (a 2015 edition; a newer one exists and was not checked) that a 15 cm plain concrete wall removes about 7 dB at 2.4 GHz and 13 dB at 5 GHz. A decibel (dB) measures signal loss: 10 dB means only one tenth of the power gets through. These are estimates, not measurements, and they ignore reflection at the wall surface. We found no checked figure for steel-reinforced concrete.

A fixed router gets one unchanging view, which holds too little information to place many walls. Every successful system adds something: a moving receiver, a moving person, many devices, or AI trained on many rooms that fills the gaps. This does **not** prove a fixed home system is impossible. The nearest home example uses sound, not WiFi. A [smart speaker study](https://arxiv.org/pdf/2612.14390) from December 2026 did well in simulation but poorly in real rooms, with an overlap score of only 0.38 to 0.60, where 1 is perfect.

## Sensing people is further ahead than mapping walls

Detecting that someone moved is much easier than drawing their body or your walls. In 2013, MIT's [Wi-Vi](https://www.mit.edu/~fadel/papers/wivi-paper.pdf) used WiFi-like signals on programmable lab radios. Through a hollow wall it counted 0 to 3 moving people with **85% to 100% accuracy**. MIT's later [through-wall stick figures](https://people.csail.mit.edu/mingmin/papers/rfpose-cvpr-zhao.pdf) are famous, but they used a custom radar-like radio, **not WiFi**.

Carnegie Mellon's [DensePose From WiFi](https://ar5iv.labs.arxiv.org/html/2301.00250) did estimate body pose with WiFi antennas. It did not test through walls. Its score (higher is better) was 87.2 in familiar room layouts and **fell to 51.8 in an unseen one**. This paper is a preprint, meaning other experts had not formally reviewed it. Other studies also report big drops in [new rooms](https://arxiv.org/pdf/1904.00276). We found no reliable demonstration of detailed body pose through a wall with ordinary WiFi, which is not proof that it cannot be done.

Shop products do much less than the headlines. [Comcast's WiFi Motion](https://www.xfinity.com/support/articles/wifi-motion-faqs) in the US and [WiZ smart lights](https://wizconnected.com/en-us/explore-wiz/spacesense) (WiZ claim, seen in search summaries, snippet only) report motion, not pictures, according to the companies. A formal WiFi sensing standard, [IEEE 802.11bf](https://webstore.ansi.org/standards/ieee/ieee80211bf2025), was published in September 2025 [snippet only]. It sets how devices share measurements, not how to recognise things.

### RuView's headlines run ahead of its proof

RuView uses cheap ESP32 boards (small WiFi computer chips) and had about 110,700 GitHub stars on 29 December 2026. Its [own description](https://github.com/ruvnet/RuView) admits several limits. Its live pose model places only **3.0% of body points** close to the right spot. An earlier "100% presence" figure was withdrawn. The higher 82.69% pose figure comes from a public test dataset, not the live device. It calls itself beta software.

Users have gone further. One [tester with six boards](https://github.com/ruvnet/RuView/issues/934) reported that signal capture and rough motion were real, but the skeleton was a pre-programmed animation. [Another could not reproduce](https://github.com/ruvnet/RuView/issues/509) multi-device pose. The maintainer replied that most of that analysis was correct at the time, later released trained models, and said in July 2026 that parts were still incomplete. A [copy of the project titled "SCAM ALERT"](https://github.com/deletexiumu/wifi-densepose) alleges fake data; these are that author's allegations. The [maintainer denies](https://github.com/ruvnet/RuView/issues/37) that it is fake. A [technology news site](https://www.cnx-software.com/2026/03/26/ruview-project-leverages-esp32-nodes-for-presence-detection-pose-estimation-and-breathing-heart-rate-monitoring/) found one criticised piece of code had been removed, but judged some claims likely overstated; it did not test hardware. Our reading: the signal capture is real, and the headline abilities are not independently shown. We did not run the code.

## Privacy risk comes from simple sensing

An outsider does not need a wall picture to learn a lot. A [2025 peer-reviewed study](https://ndss-symposium.org/wp-content/uploads/2025-5-paper.pdf) (checked by other experts) listened from 20 m away and detected whether a home was occupied. It correctly spotted **82.7% of occupied cases and 96.7% of empty ones**. It used **BFI**, a short report that phones and laptops send to help the router aim its signal, which travels unencrypted. An [earlier study](https://arxiv.org/abs/1810.10109v4) tracked movement inside homes from outside with a modified phone, without joining the network.

Researchers at Germany's KIT also [identified people from BFI](https://www.kit.edu/kit/english/pi_2025_069_the-spy-who-came-in-from-the-wifi-beware-of-radio-network-surveillance.php), reporting almost 100% accuracy (their claim) in a study of 197 people. The system only recognises people it was [already trained on](https://thecybersecguru.com/news/bfid-wifi-identity-inference/), so it cannot name a random stranger. KIT notes that switching off your own phone does not protect you if other devices stay active.

Company data is a second risk. Comcast says it [may have to disclose motion data](https://www.xfinity.com/support/articles/wifi-motion-faqs) under a court order or other legal process. Guests and children are sensed too, but the account holder makes the choice. Our two searches found no law or regulator statement written specifically about WiFi body sensing.

## In Pakistan, start with motion sensing, not wall imaging

The most practical WiFi project we found is [ESPectre](https://github.com/francescopace/espectre), free open-source code for one ESP32 board and your existing router. It connects to home automation software. It **detects motion only**: it says it cannot identify or count people, or prove a room is empty. The project's [own tests](https://github.com/francescopace/espectre/blob/main/docs/performance/README.md) report about 98% detection. Its lightweight detector also raised 3 to 9 false alarms per hour in an idle room, and its developers looked at the test data while building it. We found no independent test.

The ranking and difficulty below are our judgement. Prices were listed at [digilog.pk](https://digilog.pk/) on 29 December 2026 unless marked.

| Step | Build | Cost | What you get |
|---|---|---|---|
| Very easy | [WiFi heatmap](https://github.com/hnykda/wifi-heatmapper) with your laptop | No new hardware | Weak-signal areas on your own plan; no walls found |
| Easy | Measure with a [laser meter](https://digilog.pk/products/uni-t-lm40mi-laser-distance-meter) and draw the plan | Rs 5,800 to 6,900 | The cheap, accurate floor plan |
| Easy | ESPectre on an [ESP32 board](https://digilog.pk/products/esp32-c3-super-mini-development-board-in-pakistan) | Rs 475 to 2,000 per board | Motion detection in a room |
| Medium | Record CSI with Espressif's [esp-csi](https://github.com/espressif/esp-csi) and train a small model (empty, walk, sit) | About Rs 1,000 to 6,000 for boards | Works in the training room; breaks when things move |
| Medium to hard | 2D LiDAR with [slam_toolbox](https://github.com/SteveMacenski/slam_toolbox) (software that maps while tracking its own position) | [RPLidar A1](https://mekatroniks.com/product/rplidar-a1m8-laser-scanner-360-degree-radius-in-pakistan/) about Rs 30,000 to 50,000 [snippet only, some listings old], plus a computer and moving base | A real wall map at centimetre level |
| Very hard | Your own WiFi wall imaging with many boards or a moving one | Not priced | At best a blurry picture in a controlled setup |

If you already own an iPhone or iPad with LiDAR, Apple's [RoomPlan](https://developer.apple.com/augmented-reality/roomplan/) technology makes room plans; reports of its error run from a few centimetres to about 15 cm [snippet only]. LiDAR also struggles with glass and mirrors (general knowledge, not checked here). The cheap radar modules sold locally, such as the LD2450, track people and are not mapping tools.

For richer CSI than an ESP32 gives, [Nexmon](https://github.com/seemoo-lab/nexmon_csi) works on Raspberry Pi and [FeitCSI](https://github.com/KuskoSoft/FeitCSI) on certain Intel WiFi cards. Neither gives a ready-made map. A Pi 4 or 5 cost Rs 35,280 to 78,000 at the same shop.

**This is not legal advice.** A [summary of Pakistan's December 2025 rules](https://c-prav.com/2026/02/10/pakistan-updates-regulatory-framework-for-short-range-devices-and-terrestrial-iot-version-1-4/) says short-range radio devices can be licence-free within technical limits, but hardware still needs PTA type approval before import or sale. Check how this applies to your parts. Pakistan's [cybercrime law](https://cert.punjab.gov.pk/wp-content/uploads/2023/05/peca16.pdf) covers dishonest interception and unauthorised access [snippet only]. Sense only your own space, tell the people in it, and record only your own devices.

## Conclusion

The idea behind the post is real, but it is easy to overstate. "WiFi mapped my floor" can mean at least four different things: a signal heatmap on a plan someone drew, walls guessed from where people walk, a lab image made with a moving receiver, or a simulation. When you see the next video, ask two questions. **What moved? And was the floor plan found, or supplied?**

For a developer, the useful choice is to split the two goals. Use WiFi to learn whether something moves, and use lasers to learn where the walls are. A project that lays WiFi signal or motion data on top of a LiDAR map is a sensible idea, though we found no ready-made one that we could verify. The open research question is whether newer wide-channel routers, moving phones and trained AI together can give a rough home sketch. We found no demonstration of that yet.
