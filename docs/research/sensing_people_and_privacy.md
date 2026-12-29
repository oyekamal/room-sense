# WiFi sensing of people (including through walls): research, products, standard, privacy

Compiled 2026-12-29. Evidence labels: [PR] peer-reviewed, [PP] preprint, [V] vendor or company statement, [Press] secondary reporting. "snippet" means the claim was seen only in a search-result summary and the page was not opened, so verify before quoting.

## Key works through 2026: hardware, accuracy, through-wall, generalisation

### Takeaway
The clearest through-wall results (RF-Capture, RF-Pose) used custom FMCW radio hardware, not WiFi, and Wi-Vi used WiFi-like signals on USRP software radios. Commodity-WiFi pose, identity and image results are mostly same-room, line-of-sight-area lab work, and where unseen rooms are tested accuracy falls sharply.

### Cited Findings

**Comparison table** (details and sources in the bullets below)

| Work | Year/status | Hardware | Through wall tested | Headline result | New room / new people |
|---|---|---|---|---|---|
| Wi-Vi (MIT) | SIGCOMM 2013 [PR] | 3 USRP N210 software radios | Yes | Count 0-3 people: 100/100/85/90% | Different rooms used; no pose or identity |
| RF-Capture (MIT) | SIGGRAPH Asia 2015 [PR] | custom radio | Yes | ID 88.2% of 15 users | not established |
| RF-Pose (MIT) | CVPR 2018 [PR] | custom FMCW radio, antenna arrays | Yes | AP 62.4 visible, 58.1 through wall | Trained and tested on different environments |
| Person-in-WiFi (CMU) | ICCV 2019 [PR] | 3x3 WiFi antennas, 2.4 GHz 802.11n | No test found | mPCK@0.20 78.75 | 19.34 to 31.06 in untrained rooms |
| DensePose From WiFi (CMU) | arXiv 2022 [PP] | 3 TX + 3 RX antennas (two home routers) | No | AP@50 87.2 same layout | AP@50 51.8 unseen layout |
| Person-in-WiFi 3D | CVPR 2024 [PR] | WiFi, multiple receivers | not found | 91.7/108.1/125.3 mm for 1/2/3 people | not reported on project page |
| BFId (KIT) | ACM CCS 2025 [PR] | standard WiFi sniffer reading BFI | No experiment found | about 99.5% ID | closed set; cross-location not established |
| WhoFi (Sapienza) | arXiv 2025 [PP] | 2 TP-Link N750 routers (public NTU-Fi data) | No | Rank-1 95.5%, 14 people | not tested |
| LatentCSI | arXiv 2025 [PP]; ACM demo 2025 | 2 Intel AX210 PCs (own data) | not established | camera-like images | one room, one person (own data) |

**MIT Wi-Vi**
- Adib and Katabi, SIGCOMM 2013. Built on USRP N210 software radios (three units on a shared clock), using MIMO nulling to remove static reflections. It detects moving people behind 8 in concrete walls, 6 in hollow walls and 1.75 in solid wood doors. Over 80 trials with 8 subjects, it distinguished 0, 1, 2 and 3 moving people behind 6 in hollow wall with 100%, 100%, 85% and 90% accuracy. Gesture messages decoded fully up to 5 m, 75% at 8 m, none beyond 9 m (those gesture figures are same-room). It could not see through concrete thicker than 8 in. It needs movement. — [Wi-Vi paper](https://www.mit.edu/~fadel/papers/wivi-paper.pdf)

**MIT RF-Capture**
- Adib, Hsu, Mao, Katabi, Durand, "Capturing the Human Figure Through a Wall", ACM TOG / SIGGRAPH Asia 2015. Identification 95.7% among 5 users and 88.2% among 15; body-part identification 99.13% at 3 m and 76.4% at 8 m (snippet). — [RF-Capture paper](https://people.csail.mit.edu/hongzi/content/publications/RFcapture-TOG.pdf)

**MIT RF-Pose** (custom FMCW radio, NOT WiFi)
- CVPR 2018. A camera-based network supervises the radio network during training; only radio is used afterwards. More than 50 hours of data from 50 environments; trained and tested on different environments. AP 62.4 on visible scenes (camera system: 68.8); AP 58.1 through walls, where the camera system fails. — [RF-Pose paper](https://people.csail.mit.edu/mingmin/papers/rfpose-cvpr-zhao.pdf)
- Identification from skeletons, 100 people walking: over 83% top-1 in both visible and through-wall settings. Stated limits: people occlude each other, radio works up to 40 feet, identification tested only on walking. — [RF-Pose paper](https://people.csail.mit.edu/mingmin/papers/rfpose-cvpr-zhao.pdf)
- A 3D follow-up (RF-Pose3D, SIGCOMM 2018) also uses an FMCW radio (snippet). — [project site](https://rfpose.csail.mit.edu/)

**Person-in-WiFi (2D, CMU)**
- ICCV 2019. One set of 3 transmit and 3 receive antennas, 2.4 GHz 802.11n, 30 subcarriers, CSI at 100 Hz; 8 volunteers, 16 indoor scenes. In trained settings mPCK@0.20 was 78.75 and segmentation mIoU 0.66, against 89.48 (OpenPose) and 0.83 (Mask R-CNN) for camera methods on 160 samples. Labels came from the camera models. — [ICCV paper](https://arxiv.org/pdf/1904.00276)
- Untrained environments (14 training, 2 test scenes): an adversarial method only raised mPCK@0.20 from 19.34 to 31.06 and mIoU from 0.12 to 0.24. Failure cases: low spatial resolution, rare poses. — [ICCV paper](https://arxiv.org/pdf/1904.00276)

**DensePose From WiFi (CMU)** [PP; also a CMU MSR thesis, 2022]
- Geng, Huang, De la Torre. 3 transmitters and 3 receivers; the authors note two TP-Link AC1750 routers would suffice. 30 subcarriers at 2.4 GHz, 100 Hz. 8 subjects, 1-5 at a time, 16 layouts (lab office and classroom). — [paper (ar5iv)](https://ar5iv.labs.arxiv.org/html/2301.00250)
- Same layouts (random 80/20 split): AP 43.5, AP@50 87.2 (image-based: 84.7 / 94.4). Unseen layout (train on 15, test on 1): AP 27.3, AP@50 51.8 (image-based: 60.6 / 80.4). DensePose GPS@50 falls from 79.3 to 50.2. Failures with rare poses and 3+ people; limbs weak. No through-wall experiment. The paper's own tables disagree on some same-layout dpAP values. — [paper (ar5iv)](https://ar5iv.labs.arxiv.org/html/2301.00250)
- The "new layout" test is one classroom layout; it is not a test on new people. — [paper (ar5iv)](https://ar5iv.labs.arxiv.org/html/2301.00250)

**Person-in-WiFi 3D**
- Yan et al., CVPR 2024 [PR]. Transformer, end-to-end multi-person 3D pose. 4 m x 3.5 m area, 97K+ frames, 7 volunteers. Joint error 91.7 mm (1 person), 108.1 mm (2), 125.3 mm (3). The project page reports no unseen-room or unseen-person results. — [project page](https://aiotgroup.github.io/Person-in-WiFi-3D); [CVPR listing](https://openaccess.thecvf.com/content/CVPR2024/html/Yan_Person-in-WiFi_3D_End-to-End_Multi-Person_3D_Pose_Estimation_with_Wi-Fi_CVPR_2024_paper.html)

**KIT BFId (identity from beamforming feedback)**
- Todt, Morsbach, Strufe, ACM CCS 2025 [PR]. Dataset of 197 people; identification "with very high accuracy" across walking styles and viewpoints. — [KIT repository](https://publikationen.bibliothek.kit.edu/1000185756)
- KIT release: "almost 100% accuracy"; BFI is sent unencrypted by connected devices, an attacker needs only a standard WiFi device, inference takes seconds once the model is trained; switching off your own device does not help if other devices are active. — [KIT press release 069/2025](https://www.kit.edu/kit/english/pi_2025_069_the-spy-who-came-in-from-the-wifi-beware-of-radio-network-surveillance.php)
- [Press] 99.5% ± 0.38; closed-set (only recognises people it was trained on); no through-wall or cross-location test reported. — [TheCyberSecGuru](https://thecybersecguru.com/news/bfid-wifi-identity-inference/). One report says the 99.5% was measured on 161 of the 197 with usable BFI data (snippet, unverified). — [webiano.digital](https://webiano.digital/a-99-5-percent-wi-fi-identification-test-exposes-a-privacy-gap-inside-ordinary-routers/)

**WhoFi** [PP, arXiv 2507.12869, 2025]
- Avola et al. (La Sapienza). Uses the public NTU-Fi data: 14 subjects, 60 samples each, two TP-Link N750 routers, amplitude only, 546 train / 294 test. Transformer: Rank-1 95.5%, mAP 88.4% (LSTM 77.7%, Bi-LSTM 84.5%). No through-wall test, no cross-environment test; gallery/probe protocol under-specified. — [arXiv v2](https://arxiv.org/html/2507.12869v2)
- A separate paper from the same group reports 99.82% on 6 people with ESP32 devices (snippet). Do not merge it with WhoFi. — [arXiv 2507.12854](https://arxiv.org/abs/2507.12854v1)

**Image generation from CSI (LatentCSI)** [PP, arXiv 2506.10605v3]
- Ramesh and Nishio (Institute of Science Tokyo). A small network maps CSI amplitude into the latent space of Stable Diffusion 1.5. A camera is needed during training in the same setting. Own dataset: two Intel NUCs with AX210 cards, 160 MHz, 1992 subcarriers, one person walking in a small room, 25 minutes, 80/10/10 split of the same session. Second dataset: an MM-Fi subset (one environment, two subjects, four arm movements). — [paper](https://arxiv.org/pdf/2506.10605)
- Own dataset: FID 134 vs 268 for a direct pixel baseline; SSIM 0.87 vs 0.84. Text prompts can change the generated appearance, so fine details such as faces or clothes are synthesised, not measured. — [paper](https://arxiv.org/pdf/2506.10605)
- A real-time demo was published at an ACM venue in November 2025 (snippet). — [ACM DL](https://dl.acm.org/doi/10.1145/3680207.3765601)

**Breathing**
- A 2023 ACM paper on a refraction-aware Fresnel model reports through-wall breathing-rate error below 0.5 breaths/min when the person is within about 200 cm of the transmitter-receiver line (snippet). — [DOI 10.1145/3569494](https://unpaywall.org/10.1145%2F3569494)
- Breathing sensing has location "blind spots" tied to Fresnel zones; SA-WiSense [PP] reports 91.2% detection rate up to 8 m on single-antenna devices (snippet). — [arXiv 2507.17623](https://arxiv.org/html/2507.17623v2)

**Generalisation in general (2025-2026)** (snippets; different datasets, do not compare numbers across studies)
- CSI-Bench (NeurIPS 2025 datasets track) finds accuracy drops out of distribution, most across devices. — [CSI-Bench](https://proceedings.neurips.cc/paper_files/paper/2025/file/f7c68372b3d39e8d7a093eb2edaaad87-Paper-Datasets_and_Benchmarks_Track.pdf)
- One method (CORAL) falls from macro-F1 0.98 on the source domain to 0.27 cross-device on CSI-Bench [PP]. — [CSI-Agent](https://arxiv.org/html/2609.31990v1)
- KAN activity-recognition models: 90-94% in the training environment, 28-34% cross-environment [PP]. — [KAN-WiFi](https://arxiv.org/pdf/2612.27242)

### Inferences
- "WiFi sees through walls in detail" mostly conflates two lines: detailed through-wall skeletons came from custom FMCW radios; commodity-WiFi detail results (pose, images) were not demonstrated through walls in the works checked. Through-wall commodity WiFi evidence found here is for motion/occupancy (LeakyBeam, Et Tu Alexa) and breathing.
- High identification accuracy figures are closed-set, lab-collected, and should not be read as "identify any stranger". Someone would need enrolment data from each target.
- Camera-supervised training means pose/image systems learn priors of the training room; output can look plausible without being measured.

### Gaps
- BFId paper body not read (only repository abstract, KIT release, press): hardware, CSI baseline numbers, cross-session results unconfirmed.
- Person-in-WiFi 3D full paper returned 403; device count, carrier frequency, cross-domain and wall tests unverified.
- RF-Capture figures are from search summary only.
- No reliable demonstration found of commodity-WiFi dense pose or identity through a wall with numbers. Absence of finding is not proof none exists.
- Not covered: gesture/keystroke and fall-detection accuracy literature in depth; 60 GHz and mmWave work.

## IEEE 802.11bf status

### Takeaway
IEEE 802.11bf-2025 ("Enhancements for Wireless LAN Sensing") is published: approved 28 May 2025, published 26 September 2025. It standardises how devices set up and exchange sensing measurements; it does not itself define detection or recognition algorithms.

### Cited Findings
- Amendment 4 to 802.11, 228 pages; changes MAC and HE, EHT, DMG and EDMG PHYs to improve sensing in licence-exempt bands 1-7.125 GHz and above 45 GHz. Approval and publication dates as above (from search summary of standards-store listing and 802.11 reflector message). — [ANSI webstore](https://webstore.ansi.org/standards/ieee/ieee80211bf2025); [802.11 reflector message](https://grouper.ieee.org/groups/802/11/email/stds-802-11/msg09024.html)
- The task group's framework covers sensing capability exchange, measurement session setup, measurement exchange and termination, for both sub-7 GHz and 60 GHz (directional multi-gigabit) sensing, including "sensing by proxy" and passive sensing options. Use cases discussed include presence detection, activity recognition, localisation and tracking. This overview is a 2023 pre-publication paper co-written by TGbf participants. — [Du et al., arXiv 2310.17661](https://arxiv.org/pdf/2310.17661)
- That 2023 overview projected publication in March 2025; actual publication came in September 2025. — [Du et al.](https://arxiv.org/pdf/2310.17661)
- In October 2025 KIT researchers called for privacy safeguards in the standard (their release calls it "upcoming", although publication is dated September 2025). — [KIT release](https://www.kit.edu/kit/english/pi_2025_069_the-spy-who-came-in-from-the-wifi-beware-of-radio-network-surveillance.php)

### Inferences
- 802.11bf should make sensing measurements more interoperable and available; current products predate it and use proprietary methods.
- BFId and LeakyBeam exploit beamforming feedback from ordinary communication (802.11ac/ax), so they do not depend on 802.11bf.

### Gaps
- Final standard text is paywalled and not read; whether it includes any consent, opt-out or privacy mechanism is unverified.
- No information found on certified 802.11bf chips or a Wi-Fi Alliance certification programme (not searched specifically).

## Commercial products

### Takeaway
Shipping consumer products offer coarse motion or presence detection (smart lighting triggers, app alerts), not pose, identity or images. Health features (falls, sleep, breathing) are mostly announced or planned rather than independently validated.

### Cited Findings
- **Comcast Xfinity WiFi Motion** [V]: opt-in; detects disruption of signals between the gateway and up to five stationary, always-on WiFi devices; XB7-XB10 gateways (one XB7 variant excluded), optional XE2 extenders; phones, computers and wearables not eligible; no cameras or audio; not professionally monitored and performance not guaranteed. — [Xfinity FAQ](https://www.xfinity.com/support/articles/wifi-motion-faqs)
- Xfinity "Exclude Small Pets" filters pets of roughly 40 lb or less (children of that size may not be distinguished); motion history stored in Comcast cloud for seven days (snippet of Xfinity support). — [Xfinity support](https://www.xfinity.com/support/articles/wifi-motion)
- [Press] Launched 2025; bundled into "Xfinity Shield" in August 2026. Comcast says it does not identify people and does not monitor the alerts. — [The Register](https://www.theregister.com/security/2026/08/19/comcast-gives-its-wi-fi-motion-detector-a-security-makeover/5289572)
- **Origin AI (formerly Origin Wireless)**: acquired by ADT, closed 20 February 2026; 8-K purchase price $170M cash (a later 10-Q reports $164M consideration); RF + AI presence and activity detection without cameras; ADT expects new offerings from 2027. Verisure keeps licensing the technology under a five-year renewable agreement (minimum $30M development services plus per-household fee). (Search summary of filings.) — [ADT 8-K](https://www.sec.gov/Archives/edgar/data/1703056/000170305626000005/adt-20260224.htm); [ADT newsroom](https://newsroom.adt.com/corporate-news/adt-acquires-origin-ai-to-power-ai-sensing-and-ambient-intelligence-for-the-home)
- [Press] ADT/Origin mention fall detection and sleep tracking as future additions; real-home accuracy not independently validated. — [SDM](https://www.sdmmag.com/articles/105146-adt-acquires-origin-ai-to-power-ai-sensing-and-ambient-intelligence-for-the-home)
- **Cognitive Systems** (Waterloo): "WiFi Motion" software stack that turns WiFi links into motion sensors, sold to providers. A 2023 standards-overview paper cites it as a commercial product. Press reports say Xfinity's feature reportedly uses its technology; not confirmed by Comcast. — [Du et al.](https://arxiv.org/pdf/2310.17661); [BleepingComputer](https://www.bleepingcomputer.com/news/security/comcast-turns-your-xfinity-wifi-into-a-home-motion-detector/)
- **WiZ SpaceSense** (Signify/Philips-owned brand) [V]: two or more WiZ lights in one room, at least 2 m apart, same access point; turns lights on/off on motion; adjustable sensitivity; processing local, no cloud; mesh networks/repeaters can degrade it (snippets). — [WiZ](https://wizconnected.com/en-us/explore-wiz/spacesense); [WiZ FAQ](https://faq.wizconnected.com/hc/cs/7-wiz-v2/faq/488-what-do-i-need-to-know-about-spacesense); [Signify 2022 release](https://www.signify.com/en-us/our-company/news/press-releases/2022/20220916-surprisingly-thoughtful-lighting-for-everyone-signify-brings-to-light-motion-detection-technology-spacesense)
- **Philips Hue MotionAware** [V]: RF sensing but over **Zigbee, not WiFi**. Needs Hue Bridge Pro and 3+ lights per area, up to four areas; lights 1-7 m apart; alerts need a paid plan (EUR 0.99/month); may detect people in adjacent rooms or floors; pets can trigger it. — [Hue support](https://www.philips-hue.com/en-us/support/article/motionawaretm--transform-your-hue-lights-into-motion-sensors/000011)

### Inferences
- Commercial claims are much narrower than research headlines: binary or zone-level motion, with pet filtering.
- Hue's own "adjacent rooms or floors" warning shows that RF sensing leaking through walls is a practical product behaviour.

### Gaps
- TP-Link (Tapo/HomeShield sensing), Aerial, Plume, Linksys Aware (historical) and ISP deployments outside the US were not verified.
- No independent accuracy testing of any consumer product found.
- Cognitive Systems' own site not read; deployment scale unverified.

## Privacy, legal and security

### Takeaway
Peer-reviewed work shows passive outsiders can infer presence and motion through walls from ordinary WiFi, and that unencrypted beamforming feedback enables occupancy and identity inference; defences are mostly research proposals. No regulation or regulator statement specifically on WiFi body sensing was found.

### Cited Findings
**Attacks**
- "Et Tu Alexa?" (NDSS 2020) [PR]: a passive sniffer outside (a single commodity smartphone with modified firmware) tracks movement inside, without joining the network or decrypting; tested in 11 homes/offices with 31 devices. MAC/power randomisation were ineffective or impractical; AP signal obfuscation cut human detection rate to 47% and raised false positives to 50% (search summary). — [arXiv 1810.10109](https://arxiv.org/abs/1810.10109v4)
- LeakyBeam (NDSS 2025) [PR]: occupancy detection from plaintext BFI captured through walls, sniffer 20 m from the residence; true positive 82.7%, true negative 96.7%; BFI usable beyond 20 m whereas CSI weakens with walls and distance. Motivating threats: burglary, stalking. — [NDSS paper](https://ndss-symposium.org/wp-content/uploads/2025-5-paper.pdf)
- BFId (CCS 2025) [PR]: identity inference from BFI; authors frame it as a privacy attack and warn of routers as surveillance infrastructure, especially in authoritarian states. — [KIT release](https://www.kit.edu/kit/english/pi_2025_069_the-spy-who-came-in-from-the-wifi-beware-of-radio-network-surveillance.php)
- Keystroke inference: WiKI-Eve (2023) uses cleartext BFI; suggests encrypting it and randomising keyboard layouts (snippet; accuracy not checked). — [arXiv 2309.03492](https://arxiv.org/pdf/2309.03492)
- Lawful access / data exposure in products: Comcast says it "may be required to disclose information generated by WiFi Motion" under subpoena, court order, warrant or other lawful process, and in limited cases in legal proceedings, disputes or emergencies. — [Xfinity FAQ](https://www.xfinity.com/support/articles/wifi-motion-faqs). Press reports further wording that it may disclose to third parties without further notice in connection with investigations, disputes or court orders. — [The Register](https://www.theregister.com/security/2026/08/19/comcast-gives-its-wi-fi-motion-detector-a-security-makeover/5289572)

**Defences**
- LeakyBeam proposes obfuscating BFI with minimal hardware changes. — [NDSS paper](https://ndss-symposium.org/wp-content/uploads/2025-5-paper.pdf)
- IRShield (intelligent reflecting surface that scrambles the channel) reduced motion-detection rates to 5% or less [PR/PP]; critics note it may also disrupt legitimate sensing (snippets). — [arXiv 2112.01967](https://arxiv.org/pdf/2112.01967)
- Encrypting BFI would need changes to the standard and may break backward compatibility (press summary, snippet). — [Tom's Hardware](https://www.tomshardware.com/tech-industry/researchers-identify-people-through-ordinary-wi-fi-routers-with-99-percent-accuracy)

**Law and official statements**
- No ICO, EDPS, FCC or FTC statement, and no bill, specifically about WiFi body sensing surfaced in two searches. The nearest official EU material reported is Spanish AEPD-related guidance on WiFi **device** tracking (May 2024), not body sensing (secondary summary, not verified at source). — [maxintel.org](https://maxintel.org/wifi-sensing-through-walls-2026.html)

### Inferences
- Under GDPR, sensing data that identifies a person (e.g. gait-based ID) would plausibly count as personal and possibly biometric data (Art. 4 and Art. 9), and home presence logs tied to an account are plausibly personal data. This is analysis, not a regulator's ruling.
- People being sensed who are not the account holder (guests, neighbours, children) get no consent mechanism from the product opt-in, which covers the subscriber only.
- Disabling your own WiFi is not a defence against passive sensing that uses neighbours' or other devices' traffic.

### Gaps
- Regulator websites were not searched directly; US state laws (biometric, wiretap) and case law on through-wall RF sensing (e.g. analogies to Kyllo v. United States on thermal imaging) were not researched here.
- Whether any vendor has patched or encrypted BFI is unknown.
- 802.11 privacy amendments (MAC randomisation etc.) and their effect on these attacks were not checked.
