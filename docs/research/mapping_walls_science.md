# Mapping walls, floor plans and static objects with WiFi / RF (as of 2026-12-29; people tracking excluded)

Evidence labels: [DEMO] = measured experiment in a primary source; [SIM] = simulation only; [CLAIM] = author/press statement not backed by a measured result that was read; [SNIPPET] = seen only as a search-result summary, full text not opened.

## Key works: what has been demonstrated, how, and with what numbers

### Takeaway
WiFi-band wall or object imaging has been shown mainly with a moving or synthetic-aperture receiver (robots, drones, scanned antenna grids) over areas of a few metres. Building-scale floor plans "from WiFi" mostly come from people carrying phones, where walls are inferred from where people walk; wall-level reconstruction from a fixed sensor exists for mmWave and acoustics, not ordinary WiFi.

### Cited Findings

**A. UCSB Mostofi lab (robots/drones, WiFi power only)**
- Timeline: proposed approach ACC 2009; first experimental imaging with WiFi RSSI MILCOM 2010; first see-through imaging IEEE TMC 2012; Rytov-model extension IEEE TVT 2015; 3D with drones IPSN 2017; Wiffract MobiCom 2022 — [lab page](https://web.ece.ucsb.edu/mostofi-lab/overview/Imaging.html), [see-through project](https://web.ece.ucsb.edu/~ymostofi/SeeThroughImaging)
- 2D [DEMO]: two ground robots outside the area (one Tx, one Rx), WLAN cards, directional antennas, 2.4 GHz; wave approximation + sparse recovery (total variation / wavelet). Target resolution 2 cm (this is the reconstruction grid, not proven resolving power) — [project page](https://web.ece.ucsb.edu/~ymostofi/SeeThroughImaging)
- TVT 2015 [DEMO]: areas 2.98 x 2.98 m (4.7% measurements), 4.56 x 5.74 m (2.6%), and a T-shape (20.12%); structures behind thick brick/concrete walls, including metal + brick; robot speed up to 10 cm/s, samples every 2 cm, positioning error < 2.5 cm — [Depatla, Buckland, Mostofi](https://web.ece.ucsb.edu/~ymostofi/papers/TVT15_DepatlaBucklandMostofi.pdf)
- 3D drones (IPSN 2017) [DEMO]: two octocopters flying outside a four-sided brick structure; Tx = D-Link WBR 1310 router, Rx = Raspberry Pi + WiFi card (RSSI), 16 dBi Yagi (23 deg vertical beamwidth), Google Tango tablets for positioning. Imaged volumes 2.96 x 2.96 x 0.4 m and x 0.5 m; 3.84% and 3.6% measurements; 2 cm voxels resized to 4 cm; sample wall distances imaged 1.50 m vs 1.48 m true and 1.12 m vs 1.08 m — [paper](https://web.ece.ucsb.edu/~ymostofi/papers/KaranamMostofi_IPSN17.pdf), [project page](https://web.ece.ucsb.edu/~ymostofi/3DThroughWallImaging.html)
- Wiffract (MobiCom 2022) [DEMO]: images edges of still objects using Geometrical Theory of Diffraction ("Keller cones"). 3 Tx antennas; 6 Rx antennas (two laptops, Intel 5300, CSI tool, power only, 5 GHz) moved on a ground robot plus vertical motor to synthesise a grid about 2 m x 1.2 m; imaging plane 1.4 x 1.4 m at 1.5 m; 4 cm pixels; 37 experiments in 3 areas including through-wall; letter classification 86.7%; read "BELIEVE" through a wall. Targets were letter-shaped painted-wood objects — [paper](https://web.ece.ucsb.edu/~ymostofi/papers/PallaproluKoranyMostofi_MobiCom2022.pdf), [project page](https://web.ece.ucsb.edu/~ymostofi/WiFiReadingThroughWall)
- Code/data: the lab page lists sample data for the 2015 see-through work — [project page](https://web.ece.ucsb.edu/~ymostofi/SeeThroughImaging)

**B. TU Munich WiFi holography (Holl & Reinhard, PRL 118, 183901, 2017)**
- [DEMO] Unmodified TP-Link Archer C20 (802.11ac, 5 GHz; also a 2.4 GHz setup) as illuminator; a stationary reference antenna plus a scanning antenna moved point by point over a 3 x 2 m plane; oscilloscope receiver (350 MHz analog bandwidth). Imaged a metallic cross phantom (metre-scale objects); source 230 cm from the scan plane; effective signal bandwidth about 70 MHz; reconstructed spot about 3 cm, close to the diffraction limit; "dark-field" filtering suppresses multipath — [arXiv](https://arxiv.org/pdf/1612.03194), [TUM release](https://www.tum.de/en/about-tum/news/press-releases/details/33898/)
- [SIM only] The "see a whole building" result is an FDTD simulation of a roughly 20 x 17 x 12 m storage building with metal shelves, 2.4 GHz, 20 MHz, hologram plane at the ceiling — [arXiv](https://arxiv.org/pdf/1612.03194)

**C. Radio tomographic imaging (Utah, Wilson & Patwari)**
- [DEMO] Uses RSS on many links of a node network; 34 nodes, through-wall, about 780 sq ft, moving objects localised to about 1 m [SNIPPET]. The variance-based form images motion, not walls — [arXiv 0909.5417](https://arxiv.org/abs/0909.5417), [RTI paper](https://span.ece.utah.edu/uploads/RTI.pdf)

**D. MIT**
- mmDiff / RISE (mmWave, not WiFi): static TI AWR2243 cascade radar at 1.2 m height; uses multipath "ghosts" created as a person moves; 11 indoor environments (offices, corridors, labs, furnished living rooms), 100+ trajectories of about 30 s, about 50,000 frames; 2D layout Chamfer distance 16.03 cm (prior method 39.06 cm), F1@15 cm 83.6; object IoU 57.8%. Completely static scenes remain hard; blind regions remain; code/data "will release"; CVPR 2026 — [RISE arXiv](https://arxiv.org/html/2511.14019v1), [CVPR page](https://openaccess.thecvf.com/content/CVPR2026/html/Zhou_RISE_Single_Static_Radar-based_Indoor_Scene_Understanding_CVPR_2026_paper.html), [MIT project](https://www.media.mit.edu/projects/wireless-indoor-layout-reconstruction/overview). (That mmDiff and RISE are the same work is inferred from matching authors' lab and numbers.)

**E. Floor plans from phones carried by people (sensor moves, inside)**
- CrowdInside (2012): Android inertial sensors (+ WiFi/GPS as cues); traces turned into shape/rooms with alpha-shapes; tested in a shopping mall and a university campus (one testbed about 448 m2); anchor detection 0.2% false positive, 1.3% false negative; >12x better median trace error than prior method; "high accuracy" floor plan is an authors' claim — [arXiv 1209.3794](https://arxiv.org/pdf/1209.3794)
- Walkie-Markie (NSDI 2013): WiFi RSS trend reversals as landmarks to fuse trajectories; produces pathway maps (not walls); average / 90th-percentile localisation error 1.65 m / 2.9 m; maps within about 3 m after 5-6 walk rounds [SNIPPET] — [Microsoft Research](https://www.microsoft.com/en-us/research/?p=167689), [USENIX](https://usenix.org/conference/nsdi13/technical-sessions/presentation/shen)
- Jigsaw (MobiCom 2014): camera photos + inertial (NOT WiFi sensing); 3 floors of 2 large malls; 90th-percentile landmark position error about 1-2 m, orientation 5-9 deg, hallway connectivity 100%; hallway precision about 80%, recall about 90%, F about 84% — [paper](https://people.csail.mit.edu/mingmin/papers/jigsaw-paper.pdf)
- EZMap (IEEE IoT-J 2023): RF-based (commodity WiFi) distance tracking + inertial; one AP anywhere; a moving device (DJI RoboMaster S1 robot) in 3 buildings; map quality reported qualitatively [SNIPPET] — [abstract](https://www.aminer.org/pub/6438c249d6db87a1464e5d26/ezmap-boosting-automatic-floor-plan-construction-with-high-precision-robotic-tracking), [related patent](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12078510)

**F. WiFi SLAM (robot moves; maps AP positions and trajectory, not walls)**
- P2SLAM (RA-L 2022): WiFi bearing-based SLAM, localises robot and APs; environments 25 x 30 m and 50 x 40 m, over 1225 m driven [SNIPPET] — [project](https://wcsng.ucsd.edu/p2slam/), [paper](https://wcsng.ucsd.edu/files/p2slam.pdf)
- ViWiD (2022): WiFi + vision dual-layer SLAM; on par with visual SLAM with fewer resources (authors' claim) — [arXiv 2209.08091](https://arxiv.org/abs/2209.08091)

**G. Multipath-assisted mapping with a fixed transmitter and moving receiver**
- Channel-SLAM (DLR): treats each multipath component as a line-of-sight signal from a "virtual transmitter" (a mirror image behind a reflector) and estimates these with receiver position; needs no floor plan, but needs a static environment, moving receiver, known physical Tx position and initial pose. Indoor measurements with one transmitter; these are wideband research signals, not stock router CSI (inference) [SNIPPET] — [DLR](https://elib.dlr.de/105126), [2018 paper](https://elib.dlr.de/121287/1/ion_2018_final.pdf)

**H. mmWave / UWB mapping (robot moves)**
- milliMap (MobiSys 2020): TI AWR1443 single-chip 77-81 GHz, 4 GHz bandwidth, about 4 cm range resolution, 120 deg azimuth FOV, on a robot; neural net trained with co-located lidar; map error < 0.2 m; object classes about 90%; works in smoke; glass causes errors and "ghost" free space. Code + dataset: https://github.com/ChristopherLu/milliMap — [paper](https://arxiv.org/pdf/1911.00398)
- UWBMap: low-cost UWB radar on a robot, floor plans through smoke, "comparable to lidar" [SNIPPET, claim] — [record](https://api.crossref.org/works/10.1145%2F3494977)

**I. Neural radio fields**
- NeRF2 (MobiCom 2023): two MLPs (attenuation, radiance) predict the received signal at new positions; it is a channel model, not a wall/floor-plan reconstructor — [arXiv 2305.06118](https://arxiv.org/pdf/2305.06118)
- WiNeRT: neural ray-tracing surrogate that predicts path parameters (power, angle, time of flight) [SNIPPET, secondary]; I did not open the original — [WiNeRF comparison](https://arxiv.org/pdf/2609.22132). The same paper says NeRF2 needs about 178 measurements/ft3 — [WiNeRF](https://arxiv.org/pdf/2609.22132)

**J. Latest (December 2026): Loom — static smart speaker, ACOUSTIC not RF**
- Arguably the nearest analogue of "a fixed home device draws the floor plan": commodity smart speaker stays put; uses the user's interactions from different spots; physics-guided latent diffusion. Simulation (3D-FRONT furnished rooms): SSIM 0.826, boundary IoU 0.650, Chamfer 1.25 (units printed as m2). Real rooms zero-shot then calibrated: boundary IoU only 0.378, SSIM 0.522; one-week home deployment boundary IoU 0.451 to 0.595 (no layout ground truth for adaptation). Room-level only. Related code: https://github.com/aiot-lab/ArTrace — [arXiv 2612.14390](https://arxiv.org/pdf/2612.14390)

**K. Learned CSI approaches**
- WiCluster: CSI positioning aligned to a floor-plan SKETCH supplied as input, not reconstructed — [arXiv 2107.01002](https://arxiv.org/pdf/2107.01002)
- Topological mapping from WiFi signal strength recovers room-adjacency-like clusters, not wall geometry [SNIPPET] — [arXiv 2106.09789](https://arxiv.org/pdf/2106.09789)

### Inferences
- Method families: (1) transmission/attenuation tomography (Mostofi 2D/3D, RTI): needs Tx and Rx on different sides of the area, many positions; (2) reflection/diffraction imaging with a synthetic aperture (Holl, Wiffract): needs a densely sampled aperture; (3) multipath geometry / virtual anchors (Channel-SLAM, RISE): needs resolvable paths plus motion of receiver or a scatterer; (4) human-trace mapping (CrowdInside etc.): maps walkable space, walls are implied; (5) learned priors (milliMap, RISE, Loom): network fills in what physics leaves ambiguous, so accuracy depends on training domain.
- "4% measurements" results rely on sparsity priors in small, simple scenes; nothing read shows they scale to a furnished multi-room home.

### Gaps
- Adib/Katabi "Wi-Vi" (SIGCOMM 2013) is motion-oriented and was not reviewed here.
- No public code found for Holl, Karanam 3D, Wiffract (not exhaustively searched).
- No 2025-2026 peer-reviewed paper found that reconstructs a floor plan from WiFi CSI with a learned model. Absence in a limited search is not proof of absence.
- No work on 802.11bf-based wall mapping was found.

## Physical limits (wavelength, bandwidth, multipath, wall materials)

### Takeaway
At WiFi frequencies the wavelength is 5-12 cm and channel bandwidth gives metre-scale or half-metre range resolution, so fine geometry must come from spatial aperture (moving antennas), not from a single router's timing. Brick and concrete attenuate several to tens of dB per wall and smooth walls reflect like mirrors, so many surfaces send nothing back to a fixed sensor.

### Cited Findings
- Range resolution c/(2B) (arithmetic, c = 3e8 m/s): 20 MHz 7.5 m; 40 MHz 3.75 m; 80 MHz 1.87 m; 160 MHz 0.94 m; 320 MHz 0.47 m; 1.76 GHz (60 GHz-class) 8.5 cm; 4 GHz 3.75 cm. The 4 GHz figure matches milliMap's stated about 4 cm — [milliMap](https://arxiv.org/pdf/1911.00398)
- Holl: coherence length set by about 70 MHz bandwidth is 4.3 m, so WiFi behaves like "white light" for depth; cm-level detail came from the 3 x 2 m aperture; authors project 5 mm scale at 60 GHz (projection) — [arXiv](https://arxiv.org/pdf/1612.03194)
- Flat surfaces often look near-mirror-like at WiFi wavelengths, which is why Wiffract traces edges — [project page](https://web.ece.ucsb.edu/~ymostofi/WiFiReadingThroughWall)
- Resolving individual multipath components is hard at 80 MHz; indoor 3D localisation with many non-line-of-sight paths is described as largely unsolved [SNIPPET] — [arXiv 2608.09285](https://arxiv.org/pdf/2608.09285)
- ITU-R P.2040 material parameters (relative permittivity; conductivity = c·f^d S/m, f in GHz): concrete 5.31, c=0.0326, d=0.8095; brick 3.75, 0.038, 0 (valid 1-10 GHz); plasterboard 2.94, 0.0116, 0.7076; wood 1.99, 0.0047, 1.0718; glass 6.27, 0.0043, 1.1925; metal sigma 1e7 — [P.2040-1 Table 3](https://www.itu.int/dms_pubrec/itu-r/rec/p/R-REC-P.2040-1-201507-S!!PDF-E.pdf). A newer edition, P.2040-4 (09/2025), is in force; values not checked against it — [P.2040-4](https://www.itu.int/rec/R-REC-P.2040-4-202509-I/en)
- My computation from those parameters using attenuation ≈ 1636·sigma/sqrt(eps) dB/m (absorption only; excludes surface reflection loss; the dielectric attenuation-rate formula in the same Recommendation), at 2.4 / 5 / 60 GHz: concrete 47 / 85 / 637 dB/m; brick 32 / 32 / (outside validity); plasterboard 21 / 35 / 201; wood 14 / 31 / 439; glass 8 / 19 / 371. So a 15 cm concrete wall is about 7 dB at 2.4 GHz and 13 dB at 5 GHz one way; a 23 cm brick wall about 7 dB. Derived, not measured.
- Measured: a cited brick-wall study over 1-17 GHz reported about 10-20 dB penetration loss at 5-9 GHz [SNIPPET, secondary, exact source not verified] — [search result source](https://vbn.aau.dk/ws/files/204386691/modern_attenuation_IEEE.pdf); concrete loss varies with moisture, age and water/cement ratio, so no universal value [SNIPPET] 
- NIST measured brick, masonry block, plain and reinforced concrete at 0.5-2 and 3-8 GHz with thickness series; numbers could not be extracted here — [NISTIR 6055](https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir6055.pdf)

### Inferences
- Reinforced concrete: rebar grids with spacing comparable to or below the wavelength (12.5 cm at 2.4 GHz, 6 cm at 5 GHz) should reflect/scatter strongly and block much more than the plain-concrete figure; no number verified. Treat through-reinforced-concrete imaging as undemonstrated unless NIST data or a paper says otherwise. Mostofi's "behind thick concrete walls" wording is framing; the measured structures read here were brick/concrete outer walls in small outdoor testbeds.
- With c/2B of 1-2 m on an 80 MHz router, wall positions within a 3-5 m room cannot be separated by delay alone; angle (2-4 antennas) is also coarse.
- mmWave gets cm range resolution but does not usefully penetrate masonry, so it maps the room it is in.

### Gaps
- No verified measured dB figure for reinforced concrete at 2.4/5 GHz.
- Attenuation snippet on concrete variability was measured at 16-18 GHz, not WiFi bands.

## Can an ordinary fixed home router produce a floor plan?

### Takeaway
No demonstration was found that a stock, stationary home router (alone or with fixed clients) produces a floor plan. All positive WiFi results add something a home router does not have: a moving/scanned receiver, moving robots/drones, or people carrying phones.

### Cited Findings
- Router as illuminator only: Holl used an unmodified router but needed a mechanically scanned antenna over 3 x 2 m plus reference antenna, and imaged a metal object; the building case is simulation — [arXiv](https://arxiv.org/pdf/1612.03194)
- Fixed Tx but synthetic receive grid moved by a robot: Wiffract — [paper](https://web.ece.ucsb.edu/~ymostofi/papers/PallaproluKoranyMostofi_MobiCom2022.pdf)
- Fixed Tx, moving Rx, reflector mapping via virtual transmitters: Channel-SLAM [SNIPPET] — [DLR](https://elib.dlr.de/105126)
- One AP is enough for trace-based maps only when a device moves through the space: EZMap [SNIPPET] — [abstract](https://www.aminer.org/pub/6438c249d6db87a1464e5d26/ezmap-boosting-automatic-floor-plan-construction-with-high-precision-robotic-tracking)
- Single-AP multipath used for localisation, with error rising near walls and corners; corridor median 95 cm [SNIPPET] — [M3](https://personal.ntu.edu.sg/junluo/documents/M3_TMC.pdf)
- Closest fixed-sensor RF evidence FOR: a static mmWave radar (4-chip cascade, multi-GHz class hardware, not a router) reconstructs 2D room layout to about 16 cm Chamfer, but needs a person moving — [RISE](https://arxiv.org/html/2511.14019v1). MIT frames this as a question about "next-generation WiFi routers" (aspiration, not a WiFi demo) — [MIT project](https://www.media.mit.edu/projects/wireless-indoor-layout-reconstruction/overview)
- Closest fixed home-device evidence (acoustic): Loom, real-room boundary IoU about 0.38 after calibration, far below simulation — [arXiv 2612.14390](https://arxiv.org/pdf/2612.14390)
- Mostofi lab states the robot approach "can be implemented on a fixed WiFi network" [CLAIM; no fixed-network wall-mapping result found] — [project page](https://web.ece.ucsb.edu/~ymostofi/SeeThroughImaging)
- A GitHub repo (zyx1121/wifi-wall-mapping) surfaced in search claiming a single-AP CSI wall-finding SIMULATION with IoU 0.95; the page returned 404 when fetched, so UNVERIFIED; do not cite as evidence — [link](https://github.com/zyx1121/wifi-wall-mapping)
- Popular "WiFi sees through walls" GitHub/blog items are about human pose/presence, not wall mapping [SNIPPET] — [example](https://github.com/ruvnet/RuView)

### Inferences
- A fixed Tx and fixed Rx give one static multipath profile: a few antennas and at most 320 MHz cannot determine many wall positions; the geometry is badly under-determined. Every successful system adds diversity (motion of sensor, of a person, or many nodes) and/or a strong learned prior.
- A plausible but unproven route: router + the household's moving phones/people + WiFi 7 320 MHz CSI + learned floor-plan prior, giving a coarse room-level sketch (like Loom or RISE in concept), not a measured plan.
- Honest wording for a report: "WiFi can image small areas through brick with robots, and phones walking around can yield floor plans; a plug-in home router that draws your walls has not been shown."

### Gaps
- Commercial vendor claims (router makers, sensing firms) about mapping homes were not searched.
- Could not confirm whether any fixed multi-node mesh WiFi system has produced wall maps in a real home; none surfaced.
