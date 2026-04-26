"""Model utilities for YOLO26 inference"""
import cv2
import numpy as np
from pathlib import Path
from typing import Union, List, Tuple
import torch
from ultralytics import YOLO
import yaml


class YOLODetector:
    """Production-grade YOLO26 detector with segmentation support"""
    
    def __init__(self, model_path: str, config_path: str = "config/config.yaml"):
        """
        Initialize YOLO26 detector
        
        Args:
            model_path: Path to trained YOLO26 model
            config_path: Path to configuration file
        """
        self.config = self._load_config(config_path)
        self.model = self._load_model(model_path)
        self.device = self.config['model']['device']
        self.conf_threshold = self.config['model']['conf_threshold']
        self.iou_threshold = self.config['model']['iou_threshold']
        
        # Detection visualization parameters
        self.box_color = tuple(self.config['detection']['box_color'])
        self.mask_color = tuple(self.config['detection']['mask_color'])
        self.box_thickness = self.config['detection']['box_thickness']
        self.text_scale = self.config['detection']['text_scale']
        
    def _load_config(self, config_path: str) -> dict:
        """Load configuration from YAML file"""
        base_dir = Path(__file__).parent.parent
        full_path = base_dir / config_path
        with open(full_path, 'r') as f:
            return yaml.safe_load(f)
    
    def _load_model(self, model_path: str) -> YOLO:
        """Load YOLO26 model with error handling"""
        try:
            if not Path(model_path).exists():
                print(f"Trained model not found. Using pretrained yolo26m.pt")
                model_path = "yolo26m.pt"
            
            model = YOLO(model_path)
            print(f"✅ Model loaded successfully: {model_path}")
            return model
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            raise
    
    def detect_image(self, image: np.ndarray) -> Tuple[np.ndarray, dict]:
        """
        Detect potholes in a single image
        
        Args:
            image: Input image as numpy array (BGR)
            
        Returns:
            annotated_image: Image with detections drawn
            stats: Detection statistics
        """
        # Run inference
        results = self.model.predict(
            image,
            conf=self.conf_threshold,
            iou=self.iou_threshold,
            device=self.device,
            verbose=False
        )[0]
        
        # Get annotated image
        annotated_image = self._draw_detections(image.copy(), results)
        
        # Calculate statistics
        stats = self._calculate_stats(results)
        
        return annotated_image, stats
    
    def detect_video(self, video_path: str, output_path: str = None) -> dict:
        """
        Detect potholes in video with frame-by-frame processing
        
        Args:
            video_path: Path to input video
            output_path: Path to save output video (optional)
            
        Returns:
            stats: Video-level detection statistics
        """
        cap = cv2.VideoCapture(video_path)
        
        # Get video properties
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Initialize video writer if output path provided
        writer = None
        if output_path:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        # Process frames
        frame_count = 0
        total_detections = 0
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            # Detect in current frame
            annotated_frame, frame_stats = self.detect_image(frame)
            total_detections += frame_stats['total_detections']
            
            if writer:
                writer.write(annotated_frame)
            
            frame_count += 1
        
        # Cleanup
        cap.release()
        if writer:
            writer.release()
        
        return {
            'total_frames': total_frames,
            'processed_frames': frame_count,
            'total_detections': total_detections,
            'avg_detections_per_frame': total_detections / frame_count if frame_count > 0 else 0
        }
    
    def detect_webcam_frame(self, frame: np.ndarray) -> Tuple[np.ndarray, dict]:
        """
        Detect potholes in webcam frame (optimized for real-time)
        
        Args:
            frame: Single webcam frame
            
        Returns:
            annotated_frame: Frame with detections
            stats: Frame statistics
        """
        return self.detect_image(frame)
    
    def _draw_detections(self, image: np.ndarray, results) -> np.ndarray:
        """
        Draw bounding boxes and segmentation masks on image
        
        Args:
            image: Original image
            results: YOLO results object
            
        Returns:
            annotated_image: Image with visualizations
        """
        annotated = image.copy()
        
        if results.boxes is not None and len(results.boxes) > 0:
            boxes = results.boxes.xyxy.cpu().numpy()
            confidences = results.boxes.conf.cpu().numpy()
            classes = results.boxes.cls.cpu().numpy() if results.boxes.cls is not None else None
            
            # Draw segmentation masks first (underneath boxes)
            if results.masks is not None:
                masks = results.masks.data.cpu().numpy()
                for mask in masks:
                    # Resize mask to image size
                    mask_resized = cv2.resize(mask, (image.shape[1], image.shape[0]))
                    mask_binary = (mask_resized > 0.5).astype(np.uint8)
                    
                    # Create red overlay
                    red_overlay = annotated.copy()
                    red_overlay[mask_binary == 1] = self.mask_color
                    
                    # Blend with original
                    annotated = cv2.addWeighted(annotated, 0.6, red_overlay, 0.4, 0)
            
            # Draw bounding boxes and labels
            for i, (box, conf) in enumerate(zip(boxes, confidences)):
                x1, y1, x2, y2 = map(int, box)
                
                # Draw yellow bounding box
                cv2.rectangle(annotated, (x1, y1), (x2, y2), self.box_color, self.box_thickness)
                
                # Prepare label
                if classes is not None:
                    cls_id = int(classes[i])
                    if cls_id < len(self.config['classes']):
                        class_name = self.config['classes'][cls_id]
                    else:
                        class_name = f"class_{cls_id}"
                else:
                    class_name = "pothole"
                label = f"{class_name}: {conf:.2f}"
                
                # Draw label background
                (text_width, text_height), baseline = cv2.getTextSize(
                    label, cv2.FONT_HERSHEY_SIMPLEX, self.text_scale, 2
                )
                cv2.rectangle(
                    annotated,
                    (x1, y1 - text_height - baseline - 10),
                    (x1 + text_width + 10, y1),
                    self.box_color,
                    -1
                )
                
                # Draw label text
                cv2.putText(
                    annotated,
                    label,
                    (x1 + 5, y1 - baseline - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    self.text_scale,
                    (0, 0, 0),
                    2
                )
        
        return annotated
    
    def _calculate_stats(self, results) -> dict:
        """Calculate detection statistics"""
        stats = {
            'total_detections': 0,
            'high_confidence': 0,
            'medium_confidence': 0,
            'low_confidence': 0,
            'avg_confidence': 0.0,
            'class_counts': {}
        }
        
        if results.boxes is not None and len(results.boxes) > 0:
            confidences = results.boxes.conf.cpu().numpy()
            classes = results.boxes.cls.cpu().numpy() if results.boxes.cls is not None else None
            
            stats['total_detections'] = len(confidences)
            stats['avg_confidence'] = float(np.mean(confidences))
            
            # Confidence categorization
            stats['high_confidence'] = int(np.sum(confidences >= 0.75))
            stats['medium_confidence'] = int(np.sum((confidences >= 0.5) & (confidences < 0.75)))
            stats['low_confidence'] = int(np.sum(confidences < 0.5))
            
            # Class counts
            if classes is not None:
                for cls in classes:
                    cls_id = int(cls)

                    if cls_id < len(self.config['classes']):
                        class_name = self.config['classes'][cls_id]
                    else:
                        class_name = f"class_{cls_id}"

                    stats['class_counts'][class_name] = stats['class_counts'].get(class_name, 0) + 1
                    stats['class_counts'][class_name] = stats['class_counts'].get(class_name, 0) + 1
        
        return stats
