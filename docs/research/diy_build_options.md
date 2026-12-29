# DIY WiFi sensing and wall/floor mapping for a hobbyist developer in Pakistan

Notes date: 2026-12-29. Repository figures were read from the GitHub API on this date ("last push" = `pushed_at`, any branch). No project code was run. "Snippet only" means the fact was seen in a search summary and the page was not opened. "Vendor claim" means not independently tested.

## Which CSI extraction tools exist, and are they maintained?

### Takeaway
For a hobbyist, ESP32 (esp-csi, ESPectre) is the cheap and actively maintained route; FeitCSI (Intel AX200/AX210) and Nexmon (Raspberry Pi) are the Linux routes. The Intel 5300 tool is archived and the Atheros ath9k tool depends on old 802.11n hardware.

### Cited Findings
| Tool | Hardware / bandwidth | Licence | Last push / last commit | Source |
|---|---|---|---|---|
| Espressif esp-csi | ESP32, S2, C3, S3, C5, C6, C61 | Apache-2.0 | 2026-04-22; 1,865 stars, 101 open issues | [repo](https://github.com/espressif/esp-csi) |
| ESP32-CSI-Tool | classic ESP32, active and passive modes; README requires ESP-IDF v4.3 (old) | MIT | pushed 2024-07-16, last default-branch commit 2023-03-29 | [repo](https://github.com/StevenMHernandez/ESP32-CSI-Tool) |
| Nexmon CSI | bcm4339 (Nexus 5), bcm43455c0 (Pi 3B+/4B/5), bcm4358 (Nexus 6P), bcm4366c0 (Asus RT-AC86U); up to 80 MHz, 802.11a/g/n/ac | no SPDX licence; README licence extract requires citation in publications | 2026-09-30; 172 open issues | [repo](https://github.com/seemoo-lab/nexmon_csi) |
| nexmonster/nexmon_csi (Pi packaging) | README says use the pi-5.10.92 branch | none declared | 2023-12-22 | [repo](https://github.com/nexmonster/nexmon_csi) |
| FeitCSI | Intel AX200, AX210; 802.11a/g/n/ac/ax, 20-160 MHz, 6 GHz; injection | GPL-3.0 | 2025-05-17 (about 19 months ago); 42 stars | [repo](https://github.com/KuskoSoft/FeitCSI) |
| PicoScenes | Intel AX210, AX200, QCA9300, IWL5300; HackRF One, USRP; up to 160 MHz on AX2xx; 2.5-80 MHz on QCA9300 | licensed core, free and paid tiers; README says on 2023-12-02 all limits for COTS NICs were removed | docs repo pushed 2026-12-18 | [docs repo](https://github.com/wifisensing/PicoScenes-github-pages) |
| Intel 5300 CSI Tool | IWL5300; 30 subcarrier groups at 20/40 MHz, 8-bit real and imaginary | none declared | archived; last push 2020-05-25 | [repo](https://github.com/dhalperi/linux-80211n-csitool-supplementary), [site](https://dhalperi.github.io/linux-80211n-csitool/) |
| Atheros CSI Tool | ath9k: AR9580, AR9590, AR9344, QCA9558 listed as validated; 802.11n | README badge GPL | 2026-01-15, that commit was a README update | [repo](https://github.com/xieyaxiongfly/Atheros-CSI-Tool), [OpenWrt source](https://github.com/xieyaxiongfly/Atheros_CSI_tool_OpenWRT_src) |

- Nexmon README: for Raspberry Pi OS on recent kernels a `Makefile.rpi` removes the need for a modified brcmfmac driver; a Pi 5 tutorial is in discussion #395. — [repo](https://github.com/seemoo-lab/nexmon_csi)
- Nexmon gives 64/128/256 subcarrier values for 20/40/80 MHz, including guard and null carriers that should be removed. — [repo](https://github.com/seemoo-lab/nexmon_csi)
- FeitCSI's authors state that PicoScenes needs an SSE4.2/AVX2 CPU and Ubuntu 20.04 and collects user data under its EULA. This is a competitor's claim, possibly out of date. — [FeitCSI README](https://github.com/KuskoSoft/FeitCSI)
- FeitCSI warns that all bands and channels are unlocked and the user is responsible for legal frequency and power. — [FeitCSI README](https://github.com/KuskoSoft/FeitCSI)
- Parsers: CSIKit (MIT, pushed 2026-11-05) reads Atheros, Intel, Nexmon, ESP32, FeitCSI, PicoScenes; csiread (MIT, pushed 2024-10-12) reads Intel, Atheros, Nexmon, ESP32, PicoScenes. — [CSIKit](https://github.com/Gi-z/CSIKit), [csiread](https://github.com/citysu/csiread)

### Inferences
- A repository "last push" does not show that a build works on current kernels or ESP-IDF. ESP32-CSI-Tool's IDF 4.3 requirement makes esp-csi the better starting point.
- Antenna count matters for direction finding: a single-antenna ESP32 cannot give angle of arrival by itself; 2-3 antenna NICs can give some. This is general radio reasoning, not from a fetched source.

### Gaps
- PicoScenes Pro price and exact free/paid split: official pricing page returned 404.
- Licence text of nexmon_csi and ESP32 CSI subcarrier/bandwidth table (ESP-IDF docs URL returned 404).
- AX210 price or stock in Pakistan: digilog.pk search returned nothing; other shops not checked.

## Which open-source projects do presence, localisation, imaging or mapping, with evidence on real hardware?

### Takeaway
ESPectre is real, very active and publishes measurements on real ESP32 recordings; it detects motion only. No maintained turnkey project was found that maps walls from WiFi.

### Cited Findings
**ESPectre** ([repo](https://github.com/francescopace/espectre))
- GPL-3.0 plus commercial licensing; 10,098 stars; 4 open issues; pushed 2026-12-28.
- Supports ESP32, S2, S3, C3, C5, C6 on 2.4 GHz 802.11n. Frontends: ESPHome/Home Assistant, MQTT, Matter, Arduino, ESP-IDF SDK, MicroPython. Browser flashing.
- README: detects motion; "does not identify people, count them, prove that a room is empty"; plan one board per room. — [README](https://github.com/francescopace/espectre)
- Project's own report (2026-12-15), 20 real paired datasets: holdout filtered recall about 98%, idle false positives 0-0.18%, lightweight detector 3-9 idle alarms/hour on holdout, max first detection about 2 s. Report says the holdout was inspected during development, so it is not a sealed test. One weak-link selection case had 3.25% false positives (149 alarms/h). — [performance report](https://github.com/francescopace/espectre/blob/main/docs/performance/README.md)
- Placement: start 3-8 m from the access point; RSSI -40 to -70 dBm; avoid metal, fans, curtains; detection area cannot be guaranteed because reflections carry motion from outside the room. — [placement guide](https://espectre.dev/guides/placement/)
- Ships an open CSI dataset (empty, static presence, motion) and model weights. — [README](https://github.com/francescopace/espectre)

**Espressif esp-csi examples**: CSI receive/send, router-ping mode, console and Web Serial demos for motion and presence with on-site training. — [README](https://github.com/espressif/esp-csi)

**RuView (ruvnet)** ([repo](https://github.com/ruvnet/RuView))
- MIT, about 110,700 stars, 479 open issues, pushed 2026-12-29. Claims presence, breathing, heart rate, 17-keypoint pose, through-wall sensing up to about 5 m on ESP32-S3.
- Its own README says the on-device pose model is "first-cut" with PCK@20 = 3.0% (target 35% or more) and a `confidence=0` stub in the runtime path; the earlier "100% presence" figure was retracted as measured on a single-class recording; the 82.69% pose figure is a benchmark on the MM-Fi dataset, not the live device. — [README](https://github.com/ruvnet/RuView)
- A critics' fork calls the original a non-functional AI-generated facade with simulated data (snippet only; concerns an earlier version). — [fork](https://github.com/deletexiumu/wifi-densepose), [article](https://korben.info/en/wifi-densepose-fake-github-project-25000-stars.html)
- Two high-severity CVEs reported for its sensing server (snippet only). — [CVE-2026-158946](https://www.tenable.com/cve/CVE-2026-158946), [CVE-2026-159508](https://www.tenable.com/cve/CVE-2026-159508)

**Imaging research (walls through WiFi)**
- UCSB (Mostofi lab): through-wall imaging from RSSI using two moving robots with directional antennas; later 3D imaging with drones (IPSN 2017). The team notes the problem is severely under-determined and positioning error adds uncertainty (snippet only). — [project page](https://web.ece.ucsb.edu/~ymostofi/SeeThroughImaging.html), [3D page](https://web.ece.ucsb.edu/~ymostofi/3DThroughWallImaging.html), [2014 data/code](https://web.ece.ucsb.edu/mostofi-lab/code-data/WiFiImagingData2014)
- ESP32 radio tomographic imaging exists as academic work: a 40-node ESP32 array with Yagi antennas found multipath from floor, ceiling and walls distorts measurements (snippet only) — [arXiv 2110.03211](https://arxiv.org/pdf/2110.03211); related — [arXiv 2311.09633](https://arxiv.org/pdf/2311.09633); a University of Colombo thesis reports localisation (not wall mapping) with as few as four nodes (snippet only) — [thesis](https://dl.ucsc.cmb.ac.lk/jspui/bitstream/123456789/4933/1/20002033%20-%20WDNC%20Weerasiri%20-%20Mr.%20WEERASIRI%20W.D.N.C..pdf)

**Datasets**
- Widar3.0 (gesture, CSI), open access on IEEE DataPort; some users report empty files. — [DataPort](https://ieee-dataport.org/open-access/widar30-dataset-cross-domain-gesture-recognition-wi-fi)
- SenseFi benchmark (MIT, last push 2023-11-06) packages NTU-Fi HAR, NTU-Fi HumanID, UT-HAR, Widar. — [repo](https://github.com/xyanchen/WiFi-CSI-Sensing-Benchmark)
- MM-Fi is used by RuView's benchmark. — [RuView README](https://github.com/ruvnet/RuView)

### Inferences
- Star count is not evidence that something works; RuView's own caveats show demo visuals run ahead of the live model.
- CSI classifiers depend heavily on the room and device placement, so dataset accuracies should not be expected to transfer to a new home without recalibration or retraining.
- Fingerprint-based room-level localisation is feasible as a learning project; accurate coordinates from ESP32 alone are not supported by anything found here.

### Gaps
- No independent (third-party) accuracy test of ESPectre was found or searched in depth; its through-wall behaviour and pet false alarms are not documented on the placement page.
- No GitHub project doing ESP32 RSSI tomography for wall mapping was found in one search.
- MM-Fi official download page and licence not located.

## What can be done with only a laptop or phone, and what gives a real floor plan?

### Takeaway
A laptop gives a signal-coverage heatmap, not walls. Android WiFi RTT gives metre-level position, not walls. A phone with LiDAR (or a tape/laser meter) is what produces a floor plan.

### Cited Findings
- wifi-heatmapper (MIT, pushed 2026-12-28, 337 stars): macOS, Windows, Linux; you load your own floor plan (image, PDF or photo of a sketch), click where you stand, get signal and optional iperf3 speed heatmaps. — [repo](https://github.com/hnykda/wifi-heatmapper)
- Android WiFi RTT: Android 9+; needs FTM-capable phone AND access points; 3+ APs; position typically accurate within 1-2 m; 802.11az from Android 15. Listed phones include Pixel models and several Samsung and Xiaomi models. — [Android docs](https://developer.android.com/develop/connectivity/wifi/wifi-rtt)
- AOSP 11mc targets, 90th percentile range error: about 2 m at 80 MHz, 4 m at 40 MHz, 8 m at 20 MHz (snippet only). — [AOSP](https://source.android.com/docs/core/connect/wifi-rtt)
- ARCore Depth / Raw Depth works without a depth sensor on supported phones, with per-pixel confidence in Raw Depth; no numeric error figure found (snippet only). — [Google](https://developers.google.com/ar/develop/java/depth/raw-depth)
- Apple RoomPlan uses iPhone/iPad LiDAR to make room plans. — [Apple](https://developer.apple.com/augmented-reality/roomplan/)
- RoomPlan/LiDAR accuracy evidence is weak (all snippet only): one informal test of an earlier ARKit app found 3-20 cm wall error, average 8.5 cm — [Nomtek](https://www.nomtek.com/blog/getting-a-room-plan-with-arkit); a developer reports often up to 15 cm — [Apple forum](https://developer.apple.com/forums/thread/712500); Polycam claims about +/-0.5 inch (vendor claim) — [Polycam](https://learn.poly.cam/hc/en-us/articles/50434745985556-How-Accurate-Are-Polycam-Scans)
- Handheld laser distance meters in Pakistan (digilog.pk, 2026-12-29, listed in stock): UNI-T LM40MI (40 m, +/-2 mm) Rs 6,900 — [listing](https://digilog.pk/products/uni-t-lm40mi-laser-distance-meter); LM50A Rs 5,800 — [listing](https://digilog.pk/products/uni-t-lm50a-laser-distance-meter)

### Inferences
- RSSI wall-attenuation mapping by walking with one phone and one router is badly under-determined: each reading mixes distance, multipath, body blocking and every wall on the path. It may hint at "something attenuating is here", not wall positions.
- A laser meter plus manual drawing is likely the most accurate cheap floor plan.

### Gaps
- No controlled, peer-reviewed RoomPlan floor-plan accuracy study found. Photogrammetry app accuracy for empty plain walls not researched. Android heatmap apps and scan throttling not researched.

## Which alternatives map walls better than WiFi, and how do they compare?

### Takeaway
A 2D LiDAR with SLAM is the only cheap option here that directly measures wall positions at centimetre level. mmWave LD2450/LD2410 sense people, not floor plans; UWB measures range between tags.

### Cited Findings
- LD19: 0.02-12 m, +/-45 mm (0.3-12 m), 5-13 Hz, UART; Waveshare lists US$95.99 and marks it discontinued, recommending the D500 kit. — [Waveshare](https://www.waveshare.com/dtof-lidar-ld19.htm)
- ROS 2 driver for LD06/LD19/STL-27L: MIT, last push 2024-02-01. — [repo](https://github.com/ldrobotSensorTeam/ldlidar_stl_ros2). RPLidar ROS driver: BSD-2, 2025-04-27 — [repo](https://github.com/Slamtec/rplidar_ros). slam_toolbox: LGPL-2.1, 2026-12-16 — [repo](https://github.com/SteveMacenski/slam_toolbox)
- RPLidar A1 in Pakistan (all snippet only, listing ages unknown to old): Electrobes A1 Rs 31,000 (seen about 52 days earlier) — [listing](https://electrobes.com/product/slamtec-rplidar-a1-laser-ranging-sensor-360-omnidirectional-lidar-with-high-speed-visual-acquisition-and-processing/); Mekatroniks A1M8 Rs 35,000 per one search (about 132 days old) vs Rs 30,000 per another — [listing](https://mekatroniks.com/product/rplidar-a1m8-laser-scanner-360-degree-radius-in-pakistan/); Epro A1M8 Rs 50,000 (very old) — [listing](https://epro.pk/product/rplidar-a1m8-360-degree-laser-scanner-development-kit/). Confirm with the shop.
- International A1: about US$92.82 (RobotShop), US$109.99 (Waveshare) (snippet only). — [RobotShop](https://www.robotshop.com/products/rplidar-a1m8-360-degree-laser-scanner-development-kit), [Waveshare](https://www.waveshare.com/rplidar-a1.htm)
- digilog.pk, 2026-12-29: HLK-LD2450 Rs 6,050 — [listing](https://digilog.pk/products/hi-link-hlk-ld2450-24ghz-radar-sensor-module-with-bluetooth); HLK-LD2410B Rs 2,000 — [listing](https://digilog.pk/products/hlk-ld2410-human-presence-sensor-radar-module-for-smart-home-automation-and-security). A search of digilog.pk returned no RPLidar or LD19.
- TI IWR6843ISK eval board about US$162-222 (LCSC/aggregator, stock 0 at LCSC, snippet only). — [LCSC sheet](https://lcsc.com/datasheet/lcsc_datasheet_2402240710_Texas-Instruments-IWR6843ISK_C2983591.pdf), [DigiKey](https://www.digikey.com.au/en/products/detail/texas-instruments/IWR6843ISK/10434492)
- UWB DWM3000EVB about US$29.50 per board (RFMW, snippet only). — [RFMW](https://rfmw.com/products/detail/dwm3000evb-qorvo/686020/)

### Inferences
- Comparison: LiDAR measures walls directly but sees one height slice, fails on glass/mirrors and needs motion tracking; phone LiDAR is easiest if one already owns a supported iPhone/iPad; WiFi sees through some walls but cannot localise them precisely with consumer hardware; UWB needs anchors and gives positions, not walls; TI mmWave gives point clouds but is costly and much noisier for walls than LiDAR.
- LD2450 is a people-tracking module; do not plan wall mapping around it.

### Gaps
- No Pakistani price found for LD19, TI IWR or UWB modules. LD2450 datasheet specs (range, number of targets) not fetched. No head-to-head accuracy study of these against WiFi was found/searched. LiDAR limits on glass are from general knowledge plus the Apple/point-cloud notes above (unverified).

## Approximate prices (Pakistan first)

### Takeaway
ESP32 sensing costs roughly Rs 500-2,000 per node; a Pi route costs tens of thousands of rupees; LiDAR mapping about Rs 31,000-35,000 for the sensor alone.

### Cited Findings
digilog.pk, checked 2026-12-29, listed available:
- ESP32-C3 Super Mini Rs 475 — [listing](https://digilog.pk/products/esp32-c3-super-mini-development-board-in-pakistan)
- ESP32-WROOM-32 boards Rs 910-1,230; Espressif 32D board Rs 1,160 — [listing](https://digilog.pk/products/espressif-esp32-wroom-32d-development-board)
- ESP32-S3 DevKitC-1 N16R8 Rs 1,800 — [shop](https://digilog.pk/)
- ESP32-C6-DevKitC-1 N16 Rs 2,000 — [listing](https://digilog.pk/products/esp32-c6-devkitc-1-v1-2-n16-development-board)
- Raspberry Pi 4 1GB Rs 35,280; 4 8GB Rs 65,000; Pi 5 4GB Rs 68,000; Pi 5 8GB Rs 78,000 (4GB Pi 4 out of stock) — [shop](https://digilog.pk/)
Other items: see the alternatives section.

### Inferences
- Add USB cables, 5 V supplies and (for a LiDAR rig) a computer and a moving base; those were not priced.

### Gaps
- No used/refurbished market prices; no import duty or shipping figures; no prices for AX210 or Asus RT-AC86U.

## Build options ranked from easiest to hardest

### Takeaway
Start with a heatmap and ESPectre; if the real goal is a floor plan, use a laser meter or LiDAR, not WiFi. No sourced build-time estimates were found, so none are given. Difficulty ratings and ranking are this researcher's judgement.

### Cited Findings
- Supporting facts for each option are cited in the sections above: [wifi-heatmapper](https://github.com/hnykda/wifi-heatmapper), [ESPectre](https://github.com/francescopace/espectre), [esp-csi](https://github.com/espressif/esp-csi), [LD19](https://www.waveshare.com/dtof-lidar-ld19.htm), [slam_toolbox](https://github.com/SteveMacenski/slam_toolbox), [Nexmon](https://github.com/seemoo-lab/nexmon_csi), [FeitCSI](https://github.com/KuskoSoft/FeitCSI).

### Inferences
| # | Build | Parts and cost | Difficulty | Expected result | Main failure risk |
|---|---|---|---|---|---|
| 1 | WiFi coverage heatmap on own floor plan | existing laptop + wifi-heatmapper; Rs 0 | very easy | coverage and dead zones; no walls detected | user expects a wall map; sparse sample points |
| 2 | Accurate floor plan by measuring (or phone AR/LiDAR if already owned) | laser meter Rs 5,800-6,900, or existing phone | easy | usable floor plan; mm-level distances with a meter, cm to tens of cm with AR/LiDAR | missed measurements, glass, clutter, AR drift |
| 3 | ESPectre motion sensor with Home Assistant | 1 ESP32 (Rs 475-2,000) + existing 2.4 GHz router; Home Assistant host optional (Matter/browser tools also work) | easy | room-level motion detection | bad placement, weak link, fans/curtains, motion from next room; cannot detect a still-empty guarantee |
| 4 | mmWave presence/tracking add-on | LD2450 Rs 6,050 or LD2410B Rs 2,000 + ESP32 | easy-medium | presence and, for LD2450, target positions in one room | false targets from reflections; not a mapping tool; radio approval status |
| 5 | Own CSI experiments: record, plot, train a small classifier (empty/walk/sit) | 2-3 ESP32 (about Rs 1,000-6,000) + esp-csi, CSIKit | medium | works in the room it was trained in | model fails when furniture, router or board moves |
| 6 | 2D LiDAR SLAM floor plan | RPLidar A1 about Rs 31,000-35,000 (or imported LD19/D500) + Linux computer or Pi + ROS 2 + slam_toolbox; cart or robot base | medium-hard | real 2D wall map, centimetre-level | SLAM drift without good odometry, glass/mirrors, one scan height, wrong driver/ROS version |
| 7 | Research-grade CSI: Pi + Nexmon (80 MHz) or PC + AX200/AX210 + FeitCSI/PicoScenes | Pi Rs 35,000-78,000, or NIC (price not found) + PC | hard | rich CSI for angle/range experiments; still no turnkey map | kernel/firmware mismatch; thin maintenance (FeitCSI) |
| 8 | RSSI/CSI radio tomography of walls | many ESP32 nodes around the area or one moving Tx/Rx with known positions, directional antennas, own reconstruction code | very hard | at best a coarse blurry attenuation image in a controlled setup | multipath, position error, under-determined inversion |
| 9 | Through-wall imaging / pose from WiFi at home | RuView-style or research setups | research-level | not realistic as a reliable product today | unvalidated claims; no transfer across rooms |

### Gaps
- No documented hobbyist success was found for option 8 as wall mapping.
- Combined LiDAR map + WiFi heatmap overlay is a sensible extension but no ready project was verified.

## Legal points (not legal advice)

### Takeaway
Sense only your own space, with the knowledge of the people in it, and do not capture others' traffic. PTA requires type approval for short-range radio hardware that is imported or sold, and licence exemption holds only within technical limits.

### Cited Findings
- PTA revised SRD/IoT framework v1.4 (18 December 2025): individual devices are licence-exempt within prescribed technical limits; SRD/IoT hardware needs PTA type approval before import, marketing or sale, even if licence-exempt; commercial IoT services need separate authorisation. — [C-PRAV summary](https://c-prav.com/2026/02/10/pakistan-updates-regulatory-framework-for-short-range-devices-and-terrestrial-iot-version-1-4/); official document (not opened) — [PTA PDF](https://www.pta.gov.pk/assets/media/2025-12-18-Revised-IoT-and-SRD-Framework-18-Dec-2025.pdf)
- A 2017 alert says WiFi access points in 2.4/5.8 GHz ISM bands were exempt from type approval under SRO 287(I)/2016 (may be superseded; snippet only). — [Kiwa](https://www.kiwa.com/globalassets/uk/pcs/regulatory-updates-2017/regulatory_alert_pakistan_02-jun-171.pdf)
- Constitution Article 14(1): "The dignity of man and, subject to law, the privacy of home, shall be inviolable." (snippet only) — [text](https://pakistani.org/pakistan/constitution/part2.ch1.html)
- PECA 2016 s.3: unauthorised access to an information system or data with dishonest intent, up to 3 months and/or Rs 50,000 (snippet of secondary source). s.19: unauthorised interception by technical means of non-public transmissions with dishonest intent is an offence (penalty not verified). — [PECA copy](https://cert.punjab.gov.pk/wp-content/uploads/2023/05/peca16.pdf), [KP page](https://kpcerc.kpitb.gov.pk/index.php/offences_punishments/unauthorized-interception)

### Inferences
- Monitor-mode capture tools (Nexmon, PicoScenes, passive ESP32 mode) receive other people's frames; restrict capture by MAC to your own transmitter.
- Sensing a neighbour's home through a wall, or covertly monitoring household members, visitors or staff, risks breaching privacy rights and possibly PECA; get consent.
- Injection tools must stay on legal channels and power.

### Gaps
- PTA band-by-band limits (2.4, 5, 24, 60 GHz, UWB) not verified: the PTA site's certificate failed verification and was not bypassed. Whether a personal hobby import of ESP32/radar modules needs approval in practice is unconfirmed.
- PECA amendments (2025) and s.19 penalty not checked against the official gazette. No Pakistani case law on WiFi sensing found/searched.
