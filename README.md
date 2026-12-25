# Robotic Laser Weeding

Muhayy Ud Din, Shuan Abraham, Ahmed Nader, Ahsan Bidar Bakht, Lakmal Seneviratne, Irfan Hussain

[Interactive catalogue](index.html) · [Video](assets/laser_weeding_review_video.mp4) · [Workbook](data/laser_weeding_studies.xlsx) · [CSV](data/laser_weeding_studies.csv) · [JSON](data/laser_weeding_studies.json)

![Camera-to-treatment workflow](assets/process.png)

## Review

Robotic laser weeding offers a non-chemical approach to weed control without soil disturbance or physical contact with the crop. A machine-vision system detects and localizes individual weeds, and a steered laser beam delivers a targeted thermal dose. This review examines vision-based weed detection and laser-based weed removal as a single perception-to-actuation problem, focusing on where the beam is aimed, what dose is delivered and which outcome is measured. We analysed 44 representative laser-weeding studies through structured extraction of the detection module, laser source and power, aim point, beam steering, crop, weed species, operating mode and reported performance. Another 87 references provide context. YOLO variants are used in 23 of the 44 studies, while 28 report perception metrics with differing definitions and evaluation conditions. Lettuce and maize are the most frequently studied crops, and Portulaca oleracea, Chenopodium album and Amaranthus spp. are frequent target weeds. Blue diode lasers predominate, followed by thulium fibre, CO₂ and near-infrared diode lasers, with reported powers ranging from 0.3 to 500 W. The evidence reveals a persistent gap between perception performance, targeting accuracy and biological weed control. Weeding or control was the principal outcome in 13 studies and biomass reduction in three. Laser type was identifiable in 29 studies. Inconsistent reporting of growth stage, spot size and assessment interval limits quantitative comparison. The review proposes a minimum reporting checklist, an integrated reference framework and research priorities for growth-stage-aware laser dosing, dynamic multi-target treatment and field-scale validation.

## Study catalogue

Each title links to the study DOI. NR indicates unavailable information. The outcome column describes the principal endpoint.

| No. | Year | Study | Detector | Laser | Outcome |
|---:|---:|---|---|---|---|
| 1 | 2022 | [YOLOX-based blue laser weeding robot in corn field](https://doi.org/10.3389/fpls.2022.1017803) | YOLO family | Blue diode | Biomass reduction |
| 2 | 2024 | [Autonomous diode laser weeding mobile robot in cotton field using deep learning, visual servoing and finite state machine](https://doi.org/10.3389/fagro.2024.1388452) | YOLO family | Blue diode | Weeding or control |
| 3 | 2026 | [Real-World Deployment of a Dynamic Selective LASER Weeding System Using Multispectral Imagery](https://doi.org/10.1049/csy2.70059) | Classical vision | Thulium fibre | Weeding or control |
| 4 | 2025 | [Design of a six wheel suspension and a three-axis linear actuation mechanism for a laser weeding robot](https://doi.org/10.48550/arXiv.2512.10319) | Classical vision | Blue diode | Targeting |
| 5 | 2025 | [Design and testing of an autonomous laser weeding robot for strawberry fields based on DIN-LW-YOLO](https://doi.org/10.1016/j.compag.2024.109808) | YOLO family | Unclassified | Weeding or control |
| 6 | 2017 | [Development of a prototype robot and fast path-planning algorithm for static laser weeding](https://doi.org/10.1016/j.compag.2017.11.023) | Classical vision | Laser pointers | Targeting |
| 7 | 2024 | [YOLOv7-Based Intelligent Weed Detection and Laser Weeding System Research: Targeting Veronica didyma in Winter Rapeseed Fields](https://doi.org/10.3390/agriculture14060910) | YOLO family | Fibre laser (1 µm) | Exposure or dose threshold |
| 8 | 2025 | [Towards Efficient and Intelligent Laser Weeding: Method and Dataset for Weed Stem Detection](https://doi.org/10.1609/aaai.v39i27.35040) | YOLO family | Unclassified | Model estimate |
| 9 | 2025 | [Autonomous Agricultural Robot Using YOLOv8 and ByteTrack for Weed Detection and Destruction](https://doi.org/10.3390/machines13030219) | YOLO family | Unclassified | — |
| 10 | 2023 | [Formation of a Lightweight, Deep Learning-Based Weed Detection System for a Commercial Autonomous Laser Weeding Robot](https://doi.org/10.3390/app13063997) | YOLO family | Unclassified | — |
| 11 | 2025 | [A Two-Stage Weed Detection and Localization Method for Lily Fields Targeting Laser Weeding](https://doi.org/10.3390/agriculture15181967) | YOLO family | Unclassified | Targeting |
| 12 | 2026 | [Multifunctional deep learning-based mechanical-laser collaborative adaptive precision weeding system for lettuce](https://doi.org/10.1016/j.compag.2025.111319) | YOLO family | Blue diode | Weeding or control |
| 13 | 2024 | [Static laser weeding system based on improved YOLOv8 and image fusion](https://doi.org/10.4081/jae.2024.1598) | YOLO family | Blue diode | Weeding or control |
| 14 | 2025 | [WeedsSORT: A weed tracking-by-detection framework for laser weeding applications within precision agriculture](https://doi.org/10.1016/j.atech.2025.100883) | YOLO family | CO₂ | — |
| 15 | 2026 | [Precise weed identification and differentiated laser weeding strategies for Salvia miltiorrhiza fields based on an enhanced object detection network](https://doi.org/10.1016/j.engappai.2026.114279) | YOLO family | Fibre laser (1 µm) | Weeding or control |
| 16 | 2026 | [LiteWeed: An affordable edge-AI robotic platform for laser weed management in resource-constrained environments](https://doi.org/10.1016/j.atech.2026.102340) | YOLO family | Unclassified | Weeding or control |
| 17 | 2025 | [Lightweight Deep Learning-Based Laser Irradiation System for Intra-Row Weed Control in Lettuce](https://doi.org/10.3390/agronomy15040925) | YOLO family | Blue diode | Weeding or control |
| 18 | 2025 | [Dynamic weed control using selective laser application with object tracking and target scheduling](https://doi.org/10.1016/j.compag.2025.111004) | YOLO family | Thulium fibre | Scheduling |
| 19 | 2026 | [Field Validation of a Laser-Based Robotic System for Autonomous Weed Control in Organic Farming](https://doi.org/10.3390/agriengineering8040133) | Other deep learning | Thulium fibre | Weeding or control |
| 20 | 2020 | [A Concept of a Compact and Inexpensive Device for Controlling Weeds with Laser Beams](https://doi.org/10.3390/agronomy10101616) | Classical vision | Blue diode | Immediate effect or timing |
| 21 | 2026 | [Trajectory-synchronized diode laser actuation and dose-response field evaluation for precision weed control using a delta robot](https://doi.org/10.1016/j.compag.2026.112306) | No detection module | Blue diode | Weeding or control |
| 22 | 2026 | [Lightweight GSP-YOLO for accurate weed seedling detection and edge deployment in laser-based weed control systems](https://doi.org/10.1016/j.atech.2026.102373) | YOLO family | Blue diode | Immediate effect or timing |
| 23 | 2024 | [Research on improved YOLOx weed detection based on lightweight attention module](https://doi.org/10.1016/j.cropro.2023.106563) | YOLO family | Unclassified | — |
| 24 | 2024 | [Real-time lettuce-weed localization and weed severity classification based on lightweight YOLO convolutional neural networks for intelligent intra-row weed control](https://doi.org/10.1016/j.compag.2024.109404) | YOLO family | Unclassified | — |
| 25 | 2026 | [Intelligent laser weeding system based on improved YOLOv7–improved DeepLabv3+ fusion model and adaptive power regulation](https://doi.org/10.1016/j.compag.2025.111180) | YOLO family | Unclassified | Weeding or control |
| 26 | 2024 | [A novel mechanical-laser collaborative intra-row weeding prototype: structural design and optimization, weeding knife simulation and laser weeding experiment](https://doi.org/10.3389/fpls.2024.1469098) | Not reported | Blue diode, NIR diode | Exposure or dose threshold |
| 27 | 2012 | [Design and application of a weed damage model for laser-based weed control](https://doi.org/10.1016/j.biosystemseng.2012.07.002) | Not reported | CO₂ | Model estimate |
| 28 | 2022 | [A Novel Two-Degree-of-Freedom Gimbal for Dynamic Laser Weeding: Design, Analysis, and Experimentation](https://doi.org/10.1109/TMECH.2022.3169593) | Not reported | Unclassified | Targeting |
| 29 | 2026 | [Research on Field Weed Detection Methods for Sweet Corn Seedlings and Laser Weed Control Experiments](https://doi.org/10.3390/agriculture16111237) | YOLO family | Blue diode, NIR diode | Exposure or dose threshold |
| 30 | 2025 | [Recognition and localization method of maize weeding robot based on improved YOLOv5](https://doi.org/10.25165/j.ijabe.20251802.9463) | YOLO family | Unclassified | — |
| 31 | 2024 | [Real-Time Detection and Localization of Weeds in Dictamnus dasycarpus Fields for Laser-Based Weeding Control](https://doi.org/10.3390/agronomy14102363) | YOLO family | Unclassified | — |
| 32 | 2025 | [Enhancing Weeding Efficiency: Addressing Targeting Positional Errors and Key Determinants of Cutting Efficiency in Laser Weeding Robots](https://doi.org/10.1109/TAFE.2025.3546731) | Not reported | Unclassified | Immediate effect or timing |
| 33 | 2024 | [Development and evaluation of a laser system for autonomous weeding robots](https://doi.org/10.3390/agriengineering6040251) | Other deep learning | Thulium fibre | Immediate effect or timing |
| 34 | 2024 | [Environmental performance of an autonomous laser weeding robot–-a case study](https://doi.org/10.1007/s11367-024-02295-w) | Not reported | Thulium fibre | Model estimate |
| 35 | 2025 | [Deep learning-based laser weed control compared to conventional herbicide application across three vegetable production systems](https://doi.org/10.1002/ps.8912) | Other deep learning | CO₂ | Biomass reduction |
| 36 | 2026 | [Design and Testing of an Autonomous Laser Weeding Robot with Cross-Modal Vibration Prediction for Cotton Fields](https://doi.org/10.3390/agronomy16202027) | YOLO family | Unclassified | Weeding or control |
| 37 | 2023 | [Eco-Friendly Weeding Through Precise Detection of Growing Points via Efficient Multi-Branch Convolutional Neural Networks](https://doi.org/10.1016/j.compag.2023.107830) | Other deep learning | Unclassified | — |
| 38 | 2001 | [Cutting Weeds with a CO₂ Laser](https://doi.org/10.1046/j.1365-3180.2001.00212.x) | No detection module | CO₂ | Biomass reduction |
| 39 | 2008 | [Plant Growth Depression by Selective Irradiation of the Meristem with CO₂ and Diode Lasers](https://doi.org/10.1016/j.biosystemseng.2008.08.006) | No detection module | CO₂, NIR diode | Exposure or dose threshold |
| 40 | 2021 | [Low Energy Laser Treatments Control Annual Ryegrass (Lolium rigidum)](https://doi.org/10.3389/fagro.2020.601542) | No detection module | NIR diode | Exposure or dose threshold |
| 41 | 2024 | [Laser Weeding of Common Weed Species](https://doi.org/10.3389/fpls.2024.1375164) | No detection module | Thulium fibre | Exposure or dose threshold |
| 42 | 2024 | [Laser Weeding: Opportunities and Challenges for Couch Grass (Elymus repens (L.) Gould) Control](https://doi.org/10.1038/s41598-024-61742-8) | No detection module | Thulium fibre | Weeding or control |
| 43 | 2024 | [Laser Weed Seed Control: Challenges and Opportunities](https://doi.org/10.3389/fagro.2024.1342372) | No detection module | Thulium fibre | Exposure or dose threshold |
| 44 | 2025 | [Evaluation of a Laser Diode Array as an Efficient Approach to Laser Weeding](https://doi.org/10.1017/wet.2025.10042) | No detection module | Blue diode | Exposure or dose threshold |

## Research materials

- [Laser treatment regimes](data/laser_regimes.csv) covers 26 regimes from the study sample and one background experiment.
- [Reporting indicators](data/reporting.csv) covers eight items for 37 system studies and five applicable items for seven dose studies.
- [References](data/references.bib) contains the review bibliography.
- [Captions](assets/laser_weeding_review_video.vtt) accompany the narrated summary.

## Local use

Open index.html directly or run python -m http.server 8000 from this directory. DOI links require internet access. See [GitHub setup](GITHUB_SETUP.md) for project hosting.

## Figure scripts

Install the packages in requirements.txt and run the plotting scripts from this directory. For example, run python scripts/plot_reporting.py figures to create the reporting chart. The workbook generator uses main.tex and reference.bib from the separate manuscript folder. The searchable catalogue embeds a snapshot of the study data for offline use.

## Citation

~~~bibtex
@unpublished{uddin2026laserweeding,
  title   = {Robotic Laser Weeding: A Review of Deep Learning-Based Weed Detection, Laser-Based Weed Control, and Commercial Systems},
  author  = {Ud Din, Muhayy and Abraham, Shuan and Nader, Ahmed and Bakht, Ahsan Bidar and Seneviratne, Lakmal and Hussain, Irfan},
  year    = {2026},
  note    = {Research manuscript}
}
~~~

## Licence

Code uses the MIT licence. Original data and figures use CC BY 4.0. Third-party material remains subject to its original terms.
