# 🚦 AI-Based Dynamic Traffic Signal System

An AI-powered dynamic traffic signal optimization system built using **FastAPI, MySQL, SQLAlchemy, and YOLOv8**.

The system monitors a four-road intersection using realistic traffic snapshot images, detects vehicles, estimates traffic congestion, and dynamically assigns green signal timings to reduce waiting time and congestion.

---

## 🎥 Demo Video

https://github.com/user-attachments/assets/55c79de9-2152-4288-bfbf-1c1bbea3f8bc

---

## 📸 Project Screenshots

### 🚦 Live Traffic Dashboard
<img width="1917" height="862" alt="Screenshot 2026-08-02 162806" src="https://github.com/user-attachments/assets/1b8edc21-07d4-4bc4-b073-f63a4a0fbb92" />


### 🚗 Traffic Detection & Analysis

<!-- Add your YOLO / traffic analysis screenshot here -->

<p align="center">
  <img src="YOUR_TRAFFIC_DETECTION_SCREENSHOT_URL" alt="Traffic Detection" width="900"/>
</p>

### 🟢 Dynamic Signal Allocation

<!-- Add your signal optimization screenshot here -->

<p align="center">
  <img src="YOUR_SIGNAL_SCREENSHOT_URL" alt="Dynamic Signal Allocation" width="900"/>
</p>

> **Note:** Replace the `YOUR_...` placeholders above with the GitHub image URLs or relative paths to your screenshots.

---

# 📌 Features

* 🚗 Four-road intersection simulation

  * `ROAD_A`
  * `ROAD_B`
  * `ROAD_C`
  * `ROAD_D`

* 🖼️ Realistic traffic snapshot images categorized into:

  * Low Traffic
  * Medium Traffic
  * High Traffic

* 🤖 YOLOv8-based vehicle detection

* 📊 Dynamic traffic signal optimization

* 📈 Congestion score calculation

* 🚑 Emergency vehicle priority

* 🚨 Accident simulation

* 🟢 Automatic green signal timing

* 🗄️ Stores traffic data and signal decisions in MySQL

* 🔄 Continuous signal controller

---

# 🔄 System Workflow

```text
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

# 🚦 How the System Works

The system simulates a four-road intersection where traffic conditions continuously change.

For every signal cycle:

1. Traffic snapshots are selected for all four roads.
2. YOLOv8 detects vehicles from the selected images.
3. Vehicle count and queue length are estimated.
4. A congestion score is calculated for each road.
5. Accident and emergency vehicle conditions are considered.
6. The road with the highest priority is selected.
7. Green signal duration is assigned dynamically.
8. Traffic data and signal decisions are stored in MySQL.
9. The dashboard is updated.
10. The process repeats continuously.

---

# 🖼️ Traffic Images

Instead of generating artificial road images, the project uses a collection of realistic road traffic images.

Images are organized into three traffic density categories:

```text
app/
└── static/
    └── road_images/
        ├── LOW/
        ├── MEDIUM/
        ├── HIGH/
        └── metadata.json
```

Each image has corresponding metadata:

* Expected vehicle count
* Expected queue length

During every signal cycle:

* A random image is selected.
* The image is copied to `generated_snapshots`.
* YOLOv8 analyzes the image.
* Traffic statistics are generated.
* Congestion score is calculated.

---

# 🤖 YOLOv8 Vehicle Detection

The system uses **YOLOv8** to detect vehicles in traffic snapshots.

Detected objects can include common road vehicles such as:

* 🚗 Cars
* 🚌 Buses
* 🚚 Trucks
* 🏍️ Motorcycles

The detected vehicles contribute to the traffic statistics used by the signal optimization system.

---

# 📊 Congestion Score

The congestion score is calculated using normalized vehicle count and queue length.

### Normalization

```text
normalized_vehicle_count =
vehicle_count / 100

normalized_queue_length =
queue_length / 70
```

### Base Congestion Score

```text
Congestion Score =
0.6 × normalized_vehicle_count
+
0.4 × normalized_queue_length
```

### Additional Rules

* Accident detected → `+0.15`
* Emergency vehicle detected → Congestion Score = `1.0`

The final score is clamped between:

```text
0 and 1
```

---

# 🟢 Dynamic Green Signal Timing

The green signal duration is determined according to the congestion score.

| Congestion Score  | Green Time |
| ----------------- | ---------- |
| `< 0.30`          | 20 seconds |
| `0.30 – 0.59`     | 35 seconds |
| `≥ 0.60`          | 50 seconds |
| Emergency Vehicle | 60 seconds |

The road with the highest priority is selected for the next green signal cycle.

---

# 🚑 Emergency Vehicle Priority

Emergency vehicles receive the highest priority.

When an emergency vehicle condition is detected:

```text
Congestion Score = 1.0
```

This ensures that the corresponding road is prioritized by the signal controller.

The system can therefore simulate emergency situations where normal traffic optimization is overridden to provide faster passage.

---

# 🚨 Accident Simulation

The system supports accident simulation for individual roads.

When an accident is detected:

```text
Congestion Score += 0.15
```

The additional congestion factor influences the signal priority calculation.

---

# 🔄 Continuous Signal Controller

The controller continuously performs the following sequence:

```text
1. Select random traffic images
        ↓
2. Analyze images using YOLOv8
        ↓
3. Calculate traffic statistics
        ↓
4. Calculate congestion scores
        ↓
5. Select highest-priority road
        ↓
6. Assign green signal
        ↓
7. Wait for assigned green time
        ↓
8. Generate next traffic scenario
        ↓
9. Repeat
```

The controller can be started and stopped through API endpoints.

---

# 🗄️ Database

## Database Name

```text
smart_traffic_db
```

### Create Database

```sql
CREATE DATABASE smart_traffic_db;
```

### Connection URL

```text
mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/smart_traffic_db
```

---

# ⚙️ Environment Variables

Create a `.env` file and configure:

```env
DB_USER=root
DB_PASSWORD=YOUR_PASSWORD
DB_HOST=localhost
DB_PORT=3306
DB_NAME=smart_traffic_db

YOLO_MODEL_PATH=yolov8s.pt
```

---

# 📋 Traffic Data

For each road, the system stores traffic-related information such as:

* Road ID
* Vehicle Count
* Queue Length
* Waiting Time
* Congestion Score
* Accident Flag
* Emergency Vehicle Flag
* Snapshot Path

Traffic information and signal decisions are persisted in **MySQL** using **SQLAlchemy**.

---

# 📁 Project Structure

```text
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

# 🛠️ Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

YOLOv8 automatically downloads:

```text
yolov8s.pt
```

during the first execution if the model is not already available.

---

# ▶️ Run the Project

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI automatically provides interactive Swagger documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

---

# 🔌 API Flow

### 1. Generate Traffic Snapshots

```http
POST /snapshots/generate
```

Randomly selects traffic images and prepares the current road snapshots.

---

### 2. Analyze Snapshots

```http
POST /snapshots/analyze
```

Runs YOLOv8 on the current snapshots and stores traffic information.

---

### 3. Get Latest Traffic Data

```http
GET /traffic/latest
```

Returns the latest traffic statistics for the roads.

---

### 4. Run Next Signal Cycle

```http
POST /signal/next-cycle
```

Calculates congestion scores and assigns the next green signal.

---

### 5. Live Dashboard

```http
GET /dashboard/live
```

Returns complete dashboard information, including traffic conditions and current signal state.

---

### 6. Start Continuous Controller

```http
POST /signal/start
```

Starts continuous traffic signal optimization.

---

### 7. Check Controller Status

```http
GET /signal/status
```

Returns:

* Active Road
* Green Time
* Remaining Time
* Running Status

---

### 8. Stop Controller

```http
POST /signal/stop
```

Stops the continuous traffic signal controller.

---

# 🧰 Technologies Used

| Technology     | Purpose                         |
| -------------- | ------------------------------- |
| **FastAPI**    | Backend REST API                |
| **MySQL**      | Traffic and signal data storage |
| **SQLAlchemy** | Database ORM                    |
| **YOLOv8**     | Vehicle detection               |
| **OpenCV**     | Image processing                |
| **NumPy**      | Numerical calculations          |
| **PyMySQL**    | MySQL database connectivity     |
| **Uvicorn**    | ASGI server                     |

---

# 🎯 Key Highlights

### AI-Based Vehicle Detection

YOLOv8 processes realistic traffic images to estimate vehicle density.

### Dynamic Signal Allocation

Signal timing is dynamically determined based on traffic congestion rather than using fixed signal timings.

### Priority-Based Optimization

The road with the highest congestion priority receives the next green signal.

### Emergency Handling

Emergency vehicles receive priority over normal traffic conditions.

### Persistent Traffic Data

Traffic information and signal decisions are stored in MySQL for tracking and dashboard visualization.

### Continuous Simulation

The signal controller continuously generates new traffic scenarios and updates signal decisions.

---

# 🚀 Future Improvements

* Train a custom YOLO model specifically for traffic detection.
* Detect emergency vehicles directly using YOLO.
* Integrate live CCTV camera feeds.
* Implement real-time traffic prediction using machine learning.
* Deploy the backend on cloud infrastructure.
* Integrate adaptive signal timing with real-world traffic controllers.
* Add historical traffic analytics and visualization.
* Add traffic forecasting for upcoming signal cycles.
* Implement reinforcement learning for advanced signal optimization.

---

# 👩‍💻 Project Objective

The primary objective of this project is to demonstrate how **computer vision, backend APIs, database systems, and dynamic decision-making** can be combined to build an intelligent traffic signal optimization system.

Instead of relying on fixed signal timings, the system continuously analyzes traffic conditions and dynamically allocates green time according to the current traffic situation.
