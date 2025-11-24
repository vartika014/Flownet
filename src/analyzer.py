import cv2
from ultralytics import YOLO
import numpy as np

class TrafficAnalyzer:
    def __init__(self, video_width, video_height):
        # Load YOLOv8 Nano model (lightweight and fast)
        # It will download 'yolov8n.pt' automatically on first run
        self.model = YOLO('yolov8n.pt')
        
        # COCO Class IDs for interest
        # 2: Car, 3: Motorcycle, 5: Bus, 7: Truck
        self.target_classes = [2, 3, 5, 7]
        self.class_names = {2: 'Car', 3: 'Motorcycle', 5: 'Bus', 7: 'Truck'}
        
        # Counting variables
        self.counts = {'Car': 0, 'Motorcycle': 0, 'Bus': 0, 'Truck': 0}
        self.counted_ids = []
        
        # Define the Counting Line (Horizontal line at 60% height)
        self.line_y = int(video_height * 0.6)
        self.line_start = (0, self.line_y)
        self.line_end = (video_width, self.line_y)
        self.offset = 6  # Pixel buffer for line crossing detection

    def process_frame(self, frame):
        # Run tracking (persist=True maintains IDs between frames)
        results = self.model.track(frame, persist=True, verbose=False, classes=self.target_classes)
        
        # Check if we have detections
        if results[0].boxes.id is not None:
            boxes = results[0].boxes.xyxy.cpu().numpy()
            track_ids = results[0].boxes.id.int().cpu().numpy()
            class_ids = results[0].boxes.cls.int().cpu().numpy()

            for box, track_id, class_id in zip(boxes, track_ids, class_ids):
                x1, y1, x2, y2 = map(int, box)
                cx, cy = (x1 + x2) // 2, (y1 + y2) // 2  # Center point
                
                vehicle_type = self.class_names[class_id]

                # Draw bounding box and label
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, f"{vehicle_type} #{track_id}", (x1, y1 - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                
                # Draw center point
                cv2.circle(frame, (cx, cy), 4, (255, 0, 0), -1)

                # --- COUNTING LOGIC ---
                # If vehicle crosses the line (within offset range) and hasn't been counted
                if (self.line_y - self.offset) < cy < (self.line_y + self.offset):
                    if track_id not in self.counted_ids:
                        self.counted_ids.append(track_id)
                        self.counts[vehicle_type] += 1
                        
                        # Return data to be logged
                        return frame, vehicle_type, self.counts[vehicle_type]

        # Draw the virtual line
        cv2.line(frame, self.line_start, self.line_end, (0, 0, 255), 2)
        
        # Display stats on screen
        self._draw_stats(frame)
        
        return frame, None, None

    def _draw_stats(self, frame):
        y_pos = 30
        cv2.putText(frame, "Traffic Count:", (10, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        for v_type, count in self.counts.items():
            y_pos += 30
            cv2.putText(frame, f"{v_type}: {count}", (10, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    def get_density_status(self):
        # Simple logic: Calculate total vehicles counted
        total = sum(self.counts.values())
        if total < 10: return "Low"
        elif total < 30: return "Moderate"
        else: return "High"