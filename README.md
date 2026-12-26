# MitraCross AI 🚦
### AI-Powered Traffic Monitoring and Road Interaction Analysis

MitraCross AI is a computer vision-based traffic monitoring prototype that detects and tracks road users, analyses pedestrian–motorcycle proximity, and generates structured interaction reports from traffic videos.

## 🚀 Key Features

- **Object Detection:** Uses YOLO11n to detect pedestrians and motorcycles.
- **Multi-Object Tracking:** Uses ByteTrack to maintain object IDs across video frames.
- **Trajectory Extraction:** Records object positions, bounding boxes, frame numbers, and timestamps.
- **Proximity Analysis:** Identifies pedestrian–motorcycle pairs within a configurable image-space distance threshold.
- **Event Grouping:** Groups consecutive proximity observations into interaction events.
- **Automated Reports:** Exports trajectory data and interaction summaries as CSV files.

## 🧠 System Workflow

```text
Traffic Video
     ↓
YOLO11n Object Detection
     ↓
ByteTrack Object Tracking
     ↓
Trajectory Extraction
     ↓
Pedestrian–Motorcycle Proximity Analysis
     ↓
Interaction Event Grouping
     ↓
CSV Reports
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| YOLO11n | Object detection |
| ByteTrack | Object tracking |
| OpenCV | Video processing |
| NumPy | Distance calculations |
| Pandas | Data processing and reporting |

## 📂 Project Structure

```text
MitraCross-AI/
├── input/
│   └── traffic.mp4
├── output/
│   ├── trajectories.csv
│   ├── tracking.mp4
│   ├── conflict_events.csv
│   └── interaction_events.csv
├── src/
│   ├── detect.py
│   ├── conflict_analysis.py
│   ├── event_analysis.py
│   ├── trajectory.py
│   ├── rider_filter.py
│   ├── pedestrian_conflicts.py
│   └── other analysis scripts
├── models/
├── reports/
├── yolo11n.pt
└── requirements.txt
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/pavithrav-2008/MitraCross-AI.git
cd MitraCross-AI
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Run the Project

Place your traffic video inside the `input/` folder.

Run object detection and tracking:

```bash
python src/detect.py --video input/traffic.mp4
```

Run proximity analysis:

```bash
python src/conflict_analysis.py
```

Generate interaction event summaries:

```bash
python src/event_analysis.py
```

## 📊 Sample Execution Results

Tested on the included traffic video:

| Metric | Result |
|---|---:|
| Processed frames | 360 |
| Tracked observations | 879 |
| Potential proximity observations | 35 |
| Grouped interaction events | 13 |

## 🔬 Future Improvements

- Time-to-Collision (TTC) and Post-Encroachment Time (PET) analysis with appropriate calibration and conflict-zone modelling.
- Improved pedestrian and rider identification.
- Configurable road conflict zones.
- Explainable interaction risk indicators.
- Interactive traffic analytics dashboard.
- Evaluation using manually annotated traffic videos.

## ⚠️ Important Note

MitraCross AI is an experimental traffic-analysis prototype. Its current proximity measurements use image-space pixel distances and should not be interpreted as physical distances, confirmed near-misses, or validated accident predictions.

## 👩‍💻 Project

**MitraCross AI** — Intelligent Traffic Monitoring and Road Interaction Analysis.

Developed using computer vision and machine learning technologies.