import cv2
from src.video_loader import VideoLoader
from src.analyzer import TrafficAnalyzer
from src.data_logger import DataLogger

def main():
    # File paths
    VIDEO_PATH = "data/traffic_sample.mp4"
    DB_PATH = "data/traffic_data.db"

    print(f"Initializing FlowNet with video: {VIDEO_PATH}...")

    # Initialize Modules
    try:
        loader = VideoLoader(VIDEO_PATH)
        analyzer = TrafficAnalyzer(loader.width, loader.height)
        logger = DataLogger(DB_PATH)
    except Exception as e:
        print(e)
        return

    print("System Running. Press 'Q' to exit.")

    # Process Loop
    for frame in loader.get_frame():
        # 1. Analyze Frame (Detect & Count)
        processed_frame, new_vehicle_type, total_count = analyzer.process_frame(frame)

        # 2. Log Data if a new vehicle was counted
        if new_vehicle_type:
            density = analyzer.get_density_status()
            logger.log_traffic(new_vehicle_type, total_count, density)
            print(f"Logged: {new_vehicle_type} (Total: {total_count}) - Density: {density}")

        # 3. Display Visuals
        cv2.imshow("FlowNet: Traffic Density System", processed_frame)

        # Exit condition
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Cleanup
    loader.release()
    logger.close()
    cv2.destroyAllWindows()
    print("System stopped. Data saved to database.")

if __name__ == "__main__":
    main()