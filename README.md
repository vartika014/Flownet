# FlowNet: Intelligent Traffic Density System

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![YOLOv8](https://img.shields.io/badge/AI-YOLOv8-magenta)
![OpenCV](https://img.shields.io/badge/Vision-OpenCV-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-orange)

![Real Time Preview](assets/111.png)

## 🚀 Key Features

* **Multi-Class Detection:** Accurately identifies **Cars, Buses, Trucks, and Motorcycles**.
* **Object Tracking:** Uses YOLOv8's tracking capabilities to maintain vehicle identity across frames (preventing double counting).
* **Virtual Line Counting:** Increments counts only when a vehicle's center point crosses a defined horizontal line.
* **Real-Time Density Estimation:** Categorizes traffic flow as *Low*, *Moderate*, or *High* based on active volume.
* **Persistent Logging:** Automatically saves timestamped data to a SQLite database (`traffic_data.db`).
* **Visual Overlay:** Draws bounding boxes, class labels, IDs, and the counting line on the output video.

A Python-based computer vision project that detects, tracks, and counts vehicles (Cars, Buses, Trucks, Motorcycles) from a video feed and logs traffic density data to a database.

##  Project Structure

```text
FlowNet_Traffic_Project/
│
├── data/
│   ├── traffic_data.db      # SQLite Database (Auto-generated on first run)
│   └── traffic_sample.mp4   # Input Video (User provided)
│
├── src/
│   ├── __init__.py
│   ├── analyzer.py          # Core AI logic (YOLOv8 + Counting algorithm)
│   ├── data_logger.py       # Database management (SQLite)
│   └── video_loader.py      # Video feed handling (OpenCV)
│
├── main.py                  # Application Entry Point
├── requirements.txt         # Python Dependencies
├── statement.md             # Problem Statement & Objectives
└── README.md                # Project Documentation