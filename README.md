# 🚦 AI-Based Dynamic Traffic Signal System

An AI-powered dynamic traffic signal optimization system built using **FastAPI**, **MySQL**, **SQLAlchemy**, and **YOLOv8**.

The system monitors a four-road intersection using realistic traffic snapshot images, estimates traffic congestion, and dynamically assigns green signal timings to reduce waiting time and congestion.

---

# Features

- 🚗 Four-road intersection simulation
  - ROAD_A
  - ROAD_B
  - ROAD_C
  - ROAD_D

-  Uses realistic traffic snapshot images categorized as:
  - Low Traffic
  - Medium Traffic
  - High Traffic

-  YOLOv8-based vehicle detection

-  Dynamic traffic signal optimization

-  Congestion score calculation

-  Emergency vehicle priority

-  Accident simulation

-  Automatic green signal timing

-  Stores all traffic data and signal decisions in MySQL

-  Continuous signal controller

---

# System Workflow

```
Traffic Images
        │
        ▼
Random Snapshot Selection
        │
        ▼
YOLO Vehicle Detection
        │
        ▼
Vehicle Count
Queue Length
        │
        ▼
Congestion Score Calculation
        │
        ▼
Green Signal Time Calculation
        │
        ▼
Select Highest Priority Road
        │
        ▼
Update MySQL Database
        │
        ▼
Dashboard Update
        │
        ▼
Repeat Continuously
```

---

# Traffic Images

Instead of generating artificial road images, the project uses a collection of realistic road traffic images.

Images are organized into three traffic density categories:

```
app/
└── static/
    └── road_images/
        ├── LOW/
        ├── MEDIUM/
        ├── HIGH/
        └── metadata.json
```

Each image has corresponding metadata:

- expected vehicle count
- expected queue length

During every signal cycle:

- a random image is selected
- copied to `generated_snapshots`
- analyzed using YOLO
- traffic statistics are generated
- congestion score is calculated

---

# Database

Database Name

```
smart_traffic_db
```

Create database

```sql
CREATE DATABASE smart_traffic_db;
```

Connection URL

```
mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/smart_traffic_db
```

Environment Variables

```
DB_USER=root
DB_PASSWORD=YOUR_PASSWORD
DB_HOST=localhost
DB_PORT=3306
DB_NAME=smart_traffic_db

YOLO_MODEL_PATH=yolov8s.pt
```

---

# Traffic Data

Each road stores

- Road ID
- Vehicle Count
- Queue Length
- Waiting Time
- Congestion Score
- Accident Flag
- Emergency Vehicle Flag
- Snapshot Path

---

# Congestion Score

```
normalized_vehicle_count =
vehicle_count / 100

normalized_queue_length =
queue_length / 70

Congestion Score =
0.6 × normalized_vehicle_count
+
0.4 × normalized_queue_length
```

Additional Rules

- Accident detected → +0.15
- Emergency vehicle → Congestion Score = 1.0

Final score is clamped between **0** and **1**.

---

# Green Signal Timing

| Congestion Score | Green Time |
|-----------------|-----------|
| < 0.30 | 20 sec |
| 0.30 – 0.59 | 35 sec |
| ≥ 0.60 | 50 sec |
| Emergency Vehicle | 60 sec |

---

# Continuous Controller

The controller continuously performs the following:

1. Select random traffic images
2. Analyze images using YOLO
3. Calculate congestion score
4. Select highest priority road
5. Assign green signal
6. Wait for green time
7. Generate next traffic scenario
8. Repeat

---

# Folder Structure

```
app/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
│
├── routes/
│   ├── dashboard_routes.py
│   ├── signal_routes.py
│   ├── snapshot_routes.py
│   └── traffic_routes.py
│
├── services/
│   ├── congestion_service.py
│   ├── signal_controller.py
│   ├── snapshot_generator.py
│   └── yolo_detection_service.py
│
├── static/
│   └── road_images/
│       ├── LOW/
│       ├── MEDIUM/
│       ├── HIGH/
│       └── metadata.json
│
├── generated_snapshots/
│
└── ...
```

---

# Installation

```bash
pip install -r requirements.txt
```

YOLO automatically downloads

```
yolov8s.pt
```

during first execution.

---

# Run

```bash
uvicorn app.main:app --reload
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# API Flow

1.

```
POST /snapshots/generate
```

Randomly selects traffic images and prepares current road snapshots.

---

2.

```
POST /snapshots/analyze
```

Runs YOLO on current snapshots and stores traffic information.

---

3.

```
GET /traffic/latest
```

Returns latest traffic statistics.

---

4.

```
POST /signal/next-cycle
```

Calculates congestion score and assigns the next green signal.

---

5.

```
GET /dashboard/live
```

Returns complete dashboard information.

---

6.

```
POST /signal/start
```

Starts continuous traffic signal optimization.

---

7.

```
GET /signal/status
```

Returns

- Active Road
- Green Time
- Remaining Time
- Running Status

---

8.

```
POST /signal/stop
```

Stops the controller.

---

# Technologies Used

- FastAPI
- MySQL
- SQLAlchemy
- YOLOv8
- OpenCV
- NumPy
- PyMySQL
- Uvicorn

---

# Future Improvements

- Train a custom YOLO model for improved traffic detection.
- Detect emergency vehicles directly using YOLO.
- Integrate live CCTV camera feeds.
- Real-time traffic prediction using machine learning.
- Deploy the backend on cloud infrastructure.
- Integrate adaptive signal timing with real-world traffic controllers.