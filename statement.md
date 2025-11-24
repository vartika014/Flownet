# FlowNet: Problem Statement

## Objective
To develop an Intelligent Traffic Density & Vehicle Classification System that automates the monitoring of road traffic.

## Core Challenges
1. **Detection:** Accurately identifying distinct vehicle types (Cars, Buses, Trucks, Motorcycles) from a moving video feed.
2. **Tracking:** Maintaining unique identities for vehicles across frames to prevent double counting.
3. **Counting:** Incrementing counters only when vehicles cross a specific virtual demarcation line.
4. **Data Persistence:** Logging real-time traffic density metrics into a structured database for future analysis.

## Target Output
A visual overlay on the video feed showing bounding boxes and counts, alongside a SQLite database recording the traffic flow events.