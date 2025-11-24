import cv2
import os

class VideoLoader:
    def __init__(self, video_path):
        self.video_path = video_path
        self.cap = cv2.VideoCapture(video_path)
        
        if not self.cap.isOpened():
            raise ValueError(f"Error: Could not open video at {video_path}")

        # Get video properties
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.fps = int(self.cap.get(cv2.CAP_PROP_FPS))

    def get_frame(self):
        """Yields frames one by one."""
        while self.cap.isOpened():
            success, frame = self.cap.read()
            if success:
                yield frame
            else:
                break
    
    def release(self):
        """Releases resources."""
        self.cap.release()