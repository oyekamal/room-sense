# Recent news and viral posts: WiFi signals to see walls / map a floor (researched 2026-12-29)

## What went viral or made news on this topic (Oct-Dec 2026, then earlier)?

### Takeaway
No viral or major-news item from Oct-Dec 2026 was found in which WiFi signals find walls and produce a floor map. The late-2026 items are small hobby repos and research preprints; the widely seen "see through walls" items (RuView, QuadRF) date from Feb-July 2026 and are about people or signal sources, not floor plans.

### Cited Findings
Oct-Dec 2026:
- WaveMap (GitHub `loudest/wavemap`), repo created 2026-12-18, 1 star when checked. Claims "movement-inferred wall discovery" and 3D WiFi room mapping on macOS/Linux. It infers perimeter and interior walls from walking trajectories, stops/reversals and RF attenuation, with optional LLM refinement. — [README](https://github.com/loudest/wavemap), [features doc](https://github.com/loudest/wavemap/blob/HEAD/docs/features.md), [API](https://api.github.com/repos/loudest/wavemap)
- WaveMap's own limits: on a single laptop (RSSI only) trajectories and inferred walls are not true 2D measurements; "multi-node RTI or simulator mode is required for true spatial wall and multi-person localization". Its demo images are from "isolated simulator mode". — [features doc](https://github.com/loudest/wavemap/blob/HEAD/docs/features.md), [README](https://github.com/loudest/wavemap)
- mesh-radar-wifi (`deddroid`), created 2026-12-04, 1 star. One ESP32-C6 listens to existing home devices and draws motion on a floor plan the user supplies; labelled experimental, measured in one flat 26 Nov-4 Dec 2026, no room-accuracy figure claimed; browser demo uses simulated data. — [README](https://github.com/deddroid/mesh-radar-wifi)
- Wisp (`albert-canfield/wisp`), created 2026-10-04, 2 stars. 3-6 ESP32 boards per floor, Home Assistant shows who is in which room with footprints on the user's floor plan; rooms are learned by walking in them. Author-reported home results only. It does not discover walls. — [README](https://github.com/albert-canfield/wisp)
- GitHub search for repos created after 2026-09-01 on wifi walls/floor-plan/room mapping returned only very small projects (0-3 stars), e.g. [irl-wallsense](https://github.com/MiChaelinzo/irl-wallsense) (3 stars, 2026-11-14), [shadowcast](https://github.com/eberhart441/shadowcast) (1 star, 2026-11-11), [project-eagle-eye](https://github.com/goshtasb/project-eagle-eye) (0 stars, "runs out of the box on simulated Wi-Fi 7 CSI").
- arXiv 2610.22120, submitted 2026-10-15, Vahid Yazdnian and Yasaman Ghasempour: recovers building footprints (outdoor occupancy) from wireless communication channel measurements using diffusion posterior inference. Abstract does not state hardware or whether data are simulated. Research preprint, not a viral item, and not indoor WiFi floor mapping. — [arXiv](https://arxiv.org/abs/2610.22120)
- RuView was still being actively pushed (last push 2026-12-29); a 2026-12-05 issue (#2693) proposes an "RF house survey" and states this is "not a claim that one fixed 20 MHz Wi-Fi link reconstructs walls, furniture, or exact 3D person coordinates". — [issue 2693](https://github.com/ruvnet/RuView/issues/2693), [API](https://api.github.com/repos/ruvnet/RuView)

Earlier 2026:
- QuadRF, Jeff Geerling blog, 2026-07-10, "QuadRF can spot drones and see WiFi through my wall". Made by ScaleRF (project lead Martin McCormick). Handheld 4.9-6 GHz phased array with Raspberry Pi 5 + FPGA, basic kit $499 on Crowd Supply. Shows WiFi sources as coloured blobs in an AR view and tracks drones; the article does not describe wall or floor-plan mapping. Tested unit was pre-production, UI rough. — [Geerling](https://www.jeffgeerling.com/blog/2026/quadrf-can-spot-drones-and-see-wifi-through-my-wall/). HN: 754 points, 236 comments — [HN](https://news.ycombinator.com/item?id=48861717)
- MIT (Fadel Adib group), MIT News 2026-03-19: RISE reconstructs a whole indoor scene from reflections off people moving, using a single mmWave radar (NOT WiFi), about twice as precise as prior techniques; companion Wave-Former reconstructs hidden objects. To be presented at CVPR. — [MIT News](https://news.mit.edu/2026/generative-ai-improves-wireless-vision-system-sees-through-obstructions-0319); preprint [RISE arXiv 2511.14019](https://arxiv.org/pdf/2511.14019)
- RuView / WiFi DensePose: see section below. Trending No.1 on GitHub 2026-02-27 with 4,500+ stars in a day, per a security vendor's article (published 2026-03-09, unsourced figures) — [Secure.com](https://www.secure.com/news/your-wifi-can-see-through-walls-this-tool-proves-it)
- Comcast added opt-in WiFi Motion sensing to newer Xfinity gateways (TechCrunch 2026-08-18); motion detection, not mapping. — [TechCrunch](https://techcrunch.com/2026/08/18/comcast-adds-motion-sensing-to-millions-of-its-newer-routers-with-a-privacy-catch/)
- Karlsruhe (KIT) research on identifying people from WiFi beamforming data circulated May-Aug 2026; identification, not mapping (seen via search snippets only). — [ScienceDaily](https://www.sciencedaily.com/releases/2026/08/260811052857.htm)

2025 and older:
- Building-layout reconstruction from WiFi RSSI + CSI, "See-Through Walls With Wi-Fi" (about 2025; assumes only horizontal and vertical walls; search snippet only, not fetched). — [ResearchGate](https://www.researchgate.net/publication/390479931_See-Through_Walls_With_Wi-Fi_Joint_Utilization_of_RSSI_and_CSI_for_Enhancing_Building_Layout_Reconstruction)
- WiFi DensePose repo on Hacker News 2025-12-26: 32 points, 17 comments. — [HN](https://news.ycombinator.com/item?id=46388904)
- "DensePose From WiFi" (CMU, arXiv 2301.00250, posted Dec 2022): human pose from WiFi, no wall mapping. — [arXiv](https://arxiv.org/pdf/2301.00250)
- Old items that resurface as "new": TUM WiFi holography of building interiors (about 2017) [Digital Trends](https://www.digitaltrends.com/cool-tech/wi-fi-radiation-transparent-walls/); MIT Wi-Vi through-wall motion (2013) [MIT](https://people.csail.mit.edu/fadel/wivi/press.html)

### Inferences
- Something seen "some days back" (late Dec 2026) may be a recirculated older clip or a short-video repost of RuView/CMU/MIT material; this cannot be confirmed.

### Gaps
- X, TikTok, Instagram and YouTube view counts and dates could not be searched properly; a viral social video could exist and be missed.
- Reddit search returned a block page, not results, so Reddit was not checked directly.
- Hacker News (Algolia) searches for WiFi + floor plan / walls / map showed no Oct-Dec 2026 story on this topic above the point thresholds used.
- The extended web searches found nothing dated November 2026 on this topic.

## For each candidate: what independent people found when they checked it

### Takeaway
None of the candidates has independent verification that commodity WiFi maps a home's walls. RuView has many independent failure reports; the small repos have only author testing; the mapping research is lab/preprint work.

### Cited Findings
- WaveMap, mesh-radar-wifi, Wisp: only author self-reports found (links above).
- QuadRF: one hands-on review (Geerling) confirms it shows WiFi sources through a wall and tracks a drone. — [Geerling](https://www.jeffgeerling.com/blog/2026/quadrf-can-spot-drones-and-see-wifi-through-my-wall/)
- MIT RISE: peer-review venue CVPR announced; mmWave hardware, so not reproducible with a home router. — [MIT News](https://news.mit.edu/2026/generative-ai-improves-wireless-vision-system-sees-through-obstructions-0319)
- RuView: see below.

### Inferences
- WiFi "heatmap" tools (walk around with a phone/laptop on a floor plan showing signal strength) are a likely source of confusion: they display walls and a floor map but the user supplies or draws the plan. Examples: [SignalWalk](https://github.com/Alasiri-se/signalwalk), [wifiheatmapper](https://wifiheatmapper.com/).

### Gaps
- No independent test of WaveMap, mesh-radar-wifi or Wisp found.

## RuView / "wifi-densepose" by ruvnet: verification

### Takeaway
It is real in part: independent testers (including harsh critics) confirm ESP32 boards stream genuine CSI and respond to motion. Pose skeletons, person counting and several headline claims were criticised as simulated, hardcoded or unreproduced, the maintainer has conceded significant parts of this, and it does not map walls or floor plans.

### Cited Findings
Status and claims:
- GitHub API 2026-12-29: 110,741 stars, 14,252 forks, 479 open issues, created 2025-06-07, last push 2026-12-29. — [API](https://api.github.com/repos/ruvnet/RuView)
- README headline: "See through walls with WiFi"; claims presence, counting, breathing and heart rate, activity, "environment mapping" (RF fingerprinting identifies rooms, detects moved furniture), 17-keypoint pose, through-wall up to about 5 m. Hardware: ESP32-S3 (about $9) or research NIC. No floor-plan or wall-reconstruction feature appears in the README (grep for floor plan / wall mapping); the "3D point cloud" uses camera depth (MiDaS) plus WiFi and mmWave radar. — [README](https://github.com/ruvnet/RuView)
- README's own disclosures: older "100% presence" figure retracted (single-class recording), replaced by 82.3% temporal-triplet accuracy (not a presence-detection accuracy as worded); committed live pose model scores PCK@20 = 3.0% and its runtime path is a "confidence=0" stub; 82.69% torso-PCK@20 is a separate offline benchmark on the public MM-Fi dataset; camera-free pose PCK@20 about 2.5%; Docker image runs on simulated data; "Beta Software". — [README](https://github.com/ruvnet/RuView)
- Trained weights now exist on Hugging Face: [wifi-densepose-pretrained](https://huggingface.co/ruvnet/wifi-densepose-pretrained) (450 downloads, 97 likes per API) and [wifi-densepose-mmfi-pose](https://huggingface.co/ruvnet/wifi-densepose-mmfi-pose) (0 downloads counted, CC-BY-NC).
- Maintainer (2026-08) pointed to two filed defects in the published weights: a safetensors header the reference loader rejects (#1522) and a problem with the presence head (#1521). — [issue 509 thread](https://github.com/ruvnet/RuView/issues/509)

Published criticism (attributed):
- Fork by "deletexiumu" titled "SCAM ALERT": alleges the Python v1 pipeline returned np.random/hardcoded data, no trained weights, fabricated metrics, suspected star inflation; says its original issue was deleted by the maintainer. These are that author's allegations. — [fork README](https://github.com/deletexiumu/wifi-densepose)
- CNX Software (2026-03-26, Jean-Luc Aufranc) checked the current csi_extractor.py and found the random values gone, suggesting the critic saw an early version; found no real-world demo videos; live demo uses simulated data; judged some claims likely overstated. He did not test hardware. — [CNX](https://www.cnx-software.com/2026/03/26/ruview-project-leverages-esp32-nodes-for-presence-detection-pose-estimation-and-breathing-heart-rate-monitoring/)
- Issue #934 (Gabriel-Graf, 2026-06-03), about 1 hour with 6x ESP32-S3: CSI capture and coarse motion real; skeleton is a hardcoded sin() animation; "load model" only flips a flag; person "radar" does not localise; showcase UIs run on mock data; benchmarks unverifiable. — [#934](https://github.com/ruvnet/RuView/issues/934)
- Issue #568 (xiaofuchen, 2026-05-15, Chinese): code audit says person count is subcarrier count divided by 2 and fixed thresholds, not a model; CSI itself is high quality. — [#568](https://github.com/ruvnet/RuView/issues/568)
- Issue #509 (hcwang, 2026-05-07): could not reproduce multi-node pose; infrastructure real, AI layer mocked/incomplete. Maintainer replied the analysis was "largely accurate" / "most of your technical analysis was correct at the time", that no weights shipped then and the skeleton without a model was driven by signal heuristics; later shipped weights but on 2026-07-18 said the directly loadable server artifact and multi-node pipeline remain incomplete. — [#509](https://github.com/ruvnet/RuView/issues/509)
- Issue #1125 "Has anyone got this project to work?" (2026-06 to 08): several users report failure (some after 2 weeks with 5 boards), one reports movement detection works along a single link only, one reports partial progress; users complain of silent fallback to simulated data and AI-written replies. — [#1125](https://github.com/ruvnet/RuView/issues/1125)
- Issue #943 titled "Stay away. This entire repo is fake." (matbeedotcom, 2026-06-04, closed). — [#943](https://github.com/ruvnet/RuView/issues/943)
- Issue #185 (bagusandrewijaya, 2026-03-07): "very negative" real-device results. — [#185](https://github.com/ruvnet/RuView/issues/185)
- Issue #2150 (stofancy, 2026-10-04, open): asks for an evidence matrix of which headline claims are validated on live ESP32 hardware; calls the headline vs. implementation-notes gap a serious credibility problem. — [#2150](https://github.com/ruvnet/RuView/issues/2150)
- Maintainer's rebuttal, issue #37 (2026-02-28): "No, this is not fake. Yes, it actually works"; failures come from non-CSI hardware. — [#37](https://github.com/ruvnet/RuView/issues/37)
- Maintainer's troubleshooting guide: a UI showing the same skeleton regardless of people usually means simulation mode. — [#301](https://github.com/ruvnet/RuView/issues/301)
- Press: Cybernews ran "Viral GitHub project claims WiFi can 'see through walls'" (developers: at best proof of concept, at worst "AI slop"). Seen only via search summary; the page returned 403. — [Cybernews](https://cybernews.com/security/viral-github-project-wifi-see-through-walls/)
- README also promotes a commercial product (Cognitum) and a 25% creator affiliate programme for TikTok/Instagram/YouTube. — [README](https://github.com/ruvnet/RuView)

### Inferences
- The affiliate programme may explain repeated short-video promotion of RuView, including recent re-posts; no specific December video was found.
- "Entirely fake" overstates it; "headline capabilities far exceed what has been independently shown" is supported by the evidence above.

### Gaps
- No independent, reproducible end-to-end validation of pose, vitals or through-wall claims found.
- The star-inflation allegation was not verified either way.
- Code was not run or audited by this researcher; code-level findings are the critics'.

## Ranking: which candidate matches "used WiFi to find walls and make a map of the floor"?

### Takeaway
Nothing matches well. Confidence that any single item below is what the person saw is low.

### Cited Findings
(Evidence and links are in the sections above.)

### Inferences
1. RuView / WiFi DensePose ([repo](https://github.com/ruvnet/RuView)): most likely to have been encountered (110k stars, "see through walls" headline, heavy re-sharing), but it is about people, not walls or floor maps. Match on reach: fairly good; match on content: poor. Overall low-to-moderate.
2. MIT RISE ([MIT News](https://news.mit.edu/2026/generative-ai-improves-wireless-vision-system-sees-through-obstructions-0319)): best real "wireless signals draw the room" result, but March 2026 and mmWave radar, not WiFi. Low-to-moderate.
3. WaveMap ([repo](https://github.com/loudest/wavemap)): closest wording match (WiFi, inferred walls, map) and recent (Dec 18), but 1 star and no virality found; wall inference unverified. Low.
4. QuadRF ([blog](https://www.jeffgeerling.com/blog/2026/quadrf-can-spot-drones-and-see-wifi-through-my-wall/)): viral and visual, but July and shows signal sources through walls, not a floor plan. Low.
5. Wisp / mesh-radar-wifi: floor-plan display of motion; the user provides the plan. Low.
6. WiFi signal heatmap tools, or recirculated TUM/CMU/MIT clips: possible but unconfirmable.
- Best next step: ask the person for the platform, a screenshot, and whether the video showed stick figures (suggests RuView/CMU), coloured blobs through a camera view (QuadRF), a coloured signal-strength floor plan (heatmap app), or walls appearing as someone walked (WaveMap-like).

### Gaps
- The original post was not identified.
