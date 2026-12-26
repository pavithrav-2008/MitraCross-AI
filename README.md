# MitraCross AI 🚦
### Intelligent Traffic Monitoring & Road Interaction Analysis

**Computer Vision | YOLO11n | ByteTrack | Trajectory Analysis | Road Safety**

## Executive Summary

Road traffic environments involve continuous interactions between pedestrians and vehicles. Identifying potentially unsafe interactions through manual video inspection is time-consuming, difficult to scale, and often dependent on subjective observation.

**MitraCross AI** is a computer vision-based traffic monitoring and road interaction analysis system designed to detect, track, and analyse pedestrian–motorcycle proximity from traffic video footage.

Using YOLO11n for object detection and ByteTrack for multi-object tracking, the system extracts object trajectories, measures image-space distances between pedestrians and motorcycles, identifies potential proximity interactions, and groups consecutive observations into structured events.

Rather than simply detecting road users, MitraCross AI focuses on understanding their interactions over time and converting raw video into useful, structured traffic analysis data.

The current implementation establishes a foundation for future intelligent road safety analytics, including trajectory-based conflict indicators, calibrated TTC/PET analysis, and explainable risk assessment.

---

## Contents

1. Problem Statement & Solution Alignment
2. Evaluation Focus & Technical Contribution
3. How It Works
4. System Architecture & Code Organization
5. Detection, Tracking & Trajectory Engine
6. Pedestrian–Motorcycle Interaction Analysis
7. Event Analysis & Reporting
8. Testing & Experimental Results
9. Performance & Technical Considerations
10. Security, Reliability & Responsible Use
11. Setup & Installation
12. Commands & Execution
13. Known Limitations & Development Roadmap

---

## 1. Problem Statement & Solution Alignment

### The Problem

Traditional traffic monitoring primarily relies on visual observation or basic vehicle counting. These approaches do not necessarily capture interactions between different road users.

Potentially unsafe pedestrian–motorcycle interactions can be difficult to identify, particularly in busy traffic environments where multiple objects move simultaneously.

### Our Solution

MitraCross AI introduces an automated video-analysis workflow that:

- Detects pedestrians and motorcycles in traffic footage.
- Tracks detected objects across video frames.
- Extracts object positions and movement trajectories.
- Measures pedestrian–motorcycle spatial proximity.
- Groups consecutive proximity observations into interaction events.
- Generates structured CSV reports for further analysis.

### System Scope

| Component | Purpose | Current Status |
|---|---|---|
| Object Detection | Detect pedestrians and motorcycles using YOLO11n | Implemented |
| Multi-Object Tracking | Maintain object identities using ByteTrack | Implemented |
| Trajectory Extraction | Record object positions and timestamps | Implemented |
| Proximity Analysis | Identify pedestrian–motorcycle pairs within 100 pixels | Implemented |
| Event Grouping | Group observations separated by no more than 5 frames | Implemented |
| CSV Reporting | Generate trajectory and interaction reports | Implemented |
| TTC/PET Analysis | Estimate temporal conflict indicators | Planned |
| Risk Classification | Explainable road interaction risk assessment | Planned |
| Analytics Dashboard | Interactive traffic analytics interface | Planned |

---

## 2. Evaluation Focus & Technical Contribution

| Focus Area | Technical Contribution | Implementation |
|---|---|---|
| Computer Vision | Automated road-user detection | YOLO11n |
| Object Tracking | Persistent object identification | ByteTrack |
| Spatial Analysis | Pedestrian–motorcycle distance calculation | Euclidean distance |
| Temporal Analysis | Grouping observations across frames | Event grouping |
| Data Processing | Structured trajectory and event datasets | Pandas and CSV |
| Video Processing | Frame extraction and annotated video generation | OpenCV |
| Extensibility | Separate scripts for detection, tracking and analysis | Python modules |

### Technical Contribution

The key contribution of MitraCross AI is its transition from individual object detection to interaction-oriented traffic analysis.

Instead of stopping at identifying pedestrians and motorcycles, the system associates their tracked positions within the same video frames and produces event-level summaries.

This creates a foundation for more advanced traffic conflict analysis.

---

## 3. How It Works

MitraCross AI follows a sequential video-analysis pipeline.

### Processing Workflow

```text
          Traffic Video
                |
                v
       Video Frame Processing
                |
                v
        YOLO11n Detection
                |
                v
       ByteTrack Tracking
                |
                v
      Trajectory Extraction
                |
                v
     Pedestrian & Motorcycle
           Separation
                |
                v
      Same-Frame Association
                |
                v
       Distance Calculation
                |
                v
     Potential Interaction
          Identification
                |
                v
       Temporal Event Grouping
                |
                v
       CSV Report Generation
```

### Processing Stages

**Stage 1 – Object Detection**

YOLO11n identifies two relevant COCO object classes:

- Person (class ID 0)
- Motorcycle (class ID 3)

**Stage 2 – Multi-Object Tracking**

ByteTrack associates detections across consecutive processed frames and assigns tracking IDs to detected objects.

**Stage 3 – Trajectory Extraction**

The system records:

- Frame number
- Timestamp
- Object ID
- Object type
- Centre coordinates
- Bounding-box coordinates

These observations are stored in `trajectories.csv`.

**Stage 4 – Proximity Analysis**

For each frame, pedestrian and motorcycle observations are compared.

The Euclidean distance between their bounding-box centres is calculated:

\[
d=\sqrt{(x_p-x_m)^2+(y_p-y_m)^2}
\]

Where:

- \(x_p,y_p\): Pedestrian centre coordinates
- \(x_m,y_m\): Motorcycle centre coordinates
- \(d\): Centre-to-centre distance in pixels

An observation is flagged when:

\[
d \leq 100 \text{ pixels}
\]

**Stage 5 – Event Grouping**

Consecutive proximity observations belonging to the same pedestrian–motorcycle tracking pair are grouped into an event.

A gap greater than five frames separates observations into different events.

**Stage 6 – Report Generation**

The system generates structured reports containing event timestamps, tracking IDs, minimum observed distance, closest-approach time, duration, and observation count.

---

## 4. System Architecture & Code Organization

MitraCross AI follows a modular Python-based architecture, separating video processing, trajectory extraction, interaction analysis, and event summarization.

### Repository Layout

```text
MitraCross-AI/
│
├── input/
│   └── traffic.mp4
│
├── output/
│   ├── trajectories.csv
│   ├── tracking.mp4
│   ├── conflict_events.csv
│   └── interaction_events.csv
│
├── src/
│   ├── detect.py
│   ├── detect_backup.py
│   ├── trajectory.py
│   ├── trajectory_backup.py
│   ├── conflict_analysis.py
│   ├── event_analysis.py
│   ├── closest_interactions.py
│   ├── rider_filter.py
│   ├── pedestrian_conflicts.py
│   ├── conflict_zone.py
│   ├── zone_analysis.py
│   ├── zone_timing.py
│   ├── visualize_trajectories.py
│   ├── inspect_interactions.py
│   ├── inspect_interaction_167.py
│   └── inspect_pedestrian.py
│
├── data/
├── models/
├── reports/
├── runs/
│
├── yolo11n.pt
├── requirements.txt
└── README.md
```

### Core Modules

| Module | Responsibility |
|---|---|
| `detect.py` | YOLO detection, ByteTrack tracking and trajectory CSV generation |
| `conflict_analysis.py` | Same-frame pedestrian–motorcycle proximity analysis |
| `event_analysis.py` | Temporal grouping and event-level summarization |
| `rider_filter.py` | Heuristic rider association and pedestrian candidate filtering |
| `pedestrian_conflicts.py` | Additional pedestrian–motorcycle proximity observations |
| `conflict_zone.py` | Conflict-zone polygon visualization |
| `zone_analysis.py` | Object position analysis relative to a defined zone |
| `zone_timing.py` | Zone occupancy timing analysis |
| `closest_interactions.py` | Identification of closest interaction observations |
| `visualize_trajectories.py` | Visual representation of tracked object positions |
| `inspect_interactions.py` | Visual inspection of selected interaction observations |

---

## 5. Detection, Tracking & Trajectory Engine

The detection engine uses the Ultralytics YOLO11n model.

### Configuration

| Parameter | Value |
|---|---|
| Model | YOLO11n |
| Tracking Algorithm | ByteTrack |
| Image Size | 480 |
| Confidence Threshold | 0.35 |
| Device | CPU |
| Detection Classes | Person, Motorcycle |
| Video Frame Stride | 2 |

### Trajectory Data

Each tracked observation contains:

| Field | Description |
|---|---|
| `frame` | Original video frame number |
| `timestamp` | Observation timestamp |
| `object_id` | Tracking identifier |
| `object_type` | Person or motorcycle |
| `center_x` | Horizontal centre coordinate |
| `center_y` | Vertical centre coordinate |
| `x1`, `y1` | Top-left bounding-box coordinates |
| `x2`, `y2` | Bottom-right bounding-box coordinates |

The resulting trajectory dataset forms the input for subsequent interaction analysis.

---

## 6. Pedestrian–Motorcycle Interaction Analysis

This module identifies spatial proximity between pedestrians and motorcycles.

### Interaction Detection

1. Load the extracted trajectory dataset.
2. Separate person and motorcycle observations.
3. Match observations belonging to the same frame.
4. Calculate Euclidean centre-to-centre distances.
5. Select pairs within the defined 100-pixel threshold.
6. Export the resulting observations.

### Output

`output/conflict_events.csv`

The report contains:

- Frame number
- Timestamp
- Pedestrian tracking ID
- Motorcycle tracking ID
- Distance in pixels

### Important Measurement Consideration

The current analysis uses image-space pixel distances. These measurements depend on camera perspective, image resolution, object scale, and camera position.

Consequently, the proximity threshold is an experimental image-space criterion, not a physical safety-distance measurement.

---

## 7. Event Analysis & Reporting

Individual proximity observations can occur repeatedly across consecutive frames.

MitraCross AI groups these observations into larger interaction events using pedestrian and motorcycle tracking IDs.

### Event Grouping Logic

- Observations are sorted by tracking IDs and frame numbers.
- Observations from the same object pair are grouped.
- A gap greater than five frames starts a new event.
- The minimum observed distance is extracted.
- Event start and end timestamps are recorded.

### Generated Event Report

`output/interaction_events.csv`

| Field | Description |
|---|---|
| `person_id` | Pedestrian tracking ID |
| `motorcycle_id` | Motorcycle tracking ID |
| `start_time` | First observation timestamp |
| `end_time` | Last observation timestamp |
| `duration_seconds` | Time between first and last observations |
| `minimum_distance_pixels` | Minimum centre distance |
| `closest_approach_time` | Timestamp of minimum distance |
| `observations` | Number of grouped observations |

This report converts raw proximity measurements into structured interaction-level data.

---

## 8. Testing & Experimental Results

The current implementation was executed on the included traffic video using YOLO11n and ByteTrack.

### Observed Execution Results

| Evaluation Metric | Result |
|---|---:|
| Processed Video Frames | 360 |
| Tracked Object Observations | 879 |
| Potential Proximity Observations | 35 |
| Grouped Interaction Events | 13 |

### Execution Validation

| Component | Verification |
|---|---|
| YOLO11n Model Loading | Successful |
| ByteTrack Execution | Successful |
| Trajectory CSV Generation | Successful |
| Proximity Analysis | Successful |
| Event Grouping | Successful |
| CSV Report Generation | Successful |
| Annotated Video Generation | Successful |

### Generated Artifacts

- `tracking.mp4` – Annotated video containing detected and tracked objects.
- `trajectories.csv` – Object tracking and position observations.
- `conflict_events.csv` – Potential pedestrian–motorcycle proximity observations.
- `interaction_events.csv` – Grouped interaction event summaries.

**Evaluation Note:** These are execution results from the current test video, not benchmark accuracy scores. Detection precision, tracking accuracy, false-positive rates, and event-detection performance have not yet been established using manually annotated ground truth.

---

## 9. Performance & Technical Considerations

The current implementation uses CPU-based YOLO inference with a frame stride of two.

### Processing Considerations

- YOLO11n provides a lightweight object detection architecture.
- ByteTrack maintains object identities across processed frames.
- Frame skipping reduces the number of frames requiring inference.
- Pandas and NumPy support structured data processing and distance calculations.
- CSV outputs allow further analysis using external analytics tools.

### Current Processing Configuration

| Parameter | Configuration |
|---|---|
| Inference Device | CPU |
| Image Resolution | 480 |
| Frame Sampling | Every 2 frames |
| Detection Confidence | 0.35 |
| Proximity Threshold | 100 pixels |
| Event Separation Gap | 5 frames |

Actual processing speed depends on video resolution, video duration, processor capability, and the number of detected objects.

---

## 10. Security, Reliability & Responsible Use

MitraCross AI is designed as a video-analysis prototype.

### Responsible Implementation

- Uses recorded traffic footage as input.
- Processes video locally through the Python application.
- Generates structured analysis outputs for inspection.
- Avoids treating proximity observations as confirmed accidents.
- Does not claim validated accident-prediction performance.

### Reliability Considerations

Object tracking may experience ID switches, missed detections, and temporary tracking loss.

Centre-to-centre pixel distance is a simplified spatial measurement and does not account for vehicle speed, direction, road geometry, or actual collision trajectories.

Human review and additional validation are necessary before using the outputs for operational road-safety decisions.

---

## 11. Setup & Installation

### Requirements

- Python
- pip
- Windows, Linux, or macOS
- Internet connection for initial dependency installation
- CPU or compatible GPU

### Step 1 – Clone the Repository

```bash
git clone https://github.com/pavithrav-2008/MitraCross-AI.git
cd MitraCross-AI
```

### Step 2 – Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3 – Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### Step 4 – Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The YOLO11n model weights are included in the repository as `yolo11n.pt`.

---

## 12. Commands & Execution

Place the traffic video in the `input/` directory.

### Run Detection and Tracking

```bash
python src/detect.py --video input/traffic.mp4
```

Generates:

- `output/trajectories.csv`
- `output/tracking.mp4`

### Run Proximity Analysis

```bash
python src/conflict_analysis.py
```

Generates:

- `output/conflict_events.csv`

### Generate Interaction Event Summaries

```bash
python src/event_analysis.py
```

Generates:

- `output/interaction_events.csv`

### Complete Execution Workflow

```bash
python src/detect.py --video input/traffic.mp4

python src/conflict_analysis.py

python src/event_analysis.py
```

---

## 13. Known Limitations & Development Roadmap

### Current Limitations

**Image-Space Distance:** Current interaction detection relies on pixel-based centre distances rather than calibrated real-world measurements.

**Simplified Interaction Criteria:** A proximity observation does not necessarily represent an actual near-miss or collision risk.

**Tracking Reliability:** Object tracking can be affected by occlusion, missed detections, and tracking-ID changes.

**Fixed Configuration:** Detection and interaction thresholds are currently configured in the source code.

**Limited Evaluation:** The current results demonstrate successful execution but do not establish model accuracy or real-world safety effectiveness.

### Future Roadmap

| Enhancement | Proposed Capability |
|---|---|
| Calibrated Spatial Analysis | Convert image coordinates into meaningful road-plane measurements |
| Time-to-Collision (TTC) | Estimate potential collision timing using relative motion |
| Post-Encroachment Time (PET) | Analyse temporal separation at shared conflict areas |
| Improved Rider Identification | Strengthen differentiation between motorcycle riders and independent pedestrians |
| Dynamic Conflict Zones | Configure and analyse road-specific interaction regions |
| Explainable Risk Indicators | Provide interpretable interaction measurements and reason codes |
| Interactive Dashboard | Visualize traffic observations, trajectories, and event summaries |
| Model Evaluation | Measure detection, tracking, and event-analysis performance against annotated videos |

### Long-Term Vision

The long-term objective of MitraCross AI is to evolve from a video-based object detection and proximity-analysis prototype into an intelligent road-safety analytics platform.

By combining object tracking, trajectory understanding, temporal conflict measurements, and explainable analytics, MitraCross AI aims to support more systematic identification and study of potentially unsafe road interactions.

---

## Project Information

**Project Name:** MitraCross AI

**Domain:** Artificial Intelligence | Computer Vision | Intelligent Transportation Systems

**Core Technologies:** Python, YOLO11n, ByteTrack, OpenCV, NumPy, Pandas

**GitHub Repository:** https://github.com/pavithrav-2008/MitraCross-AI

**Developed as:** An AI-powered traffic monitoring and road interaction analysis prototype.

