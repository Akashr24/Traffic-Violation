import os
import yaml
import torch
import cv2
import numpy as np
from pathlib import Path
from ultralytics import YOLO
from roboflow import Roboflow
import shutil

class YOLOTrainer:
    """Advanced YOLO v8 training with custom dataset and optimization"""

    def __init__(self, project_name="traffic-violation", model_size="m"):
        """
        Initialize YOLO trainer
        
        Args:
            project_name: Project name for Roboflow
            model_size: Model size (n, s, m, l, x)
        """
        self.project_name = project_name
        self.model_size = model_size
        self.model = YOLO(f"yolov8{model_size}.pt")
        self.device = 'cuda' if torch.cuda.is_available() else 'cpu'
        print(f"Using device: {self.device}")

    def download_custom_dataset(self):
        """Download custom dataset from Roboflow"""
        print("📥 Downloading custom dataset from Roboflow...")
        
        rf = Roboflow(api_key="YOUR_ROBOFLOW_API_KEY")
        project = rf.workspace().project(self.project_name)
        dataset = project.download("yolov8")
        
        print(f"✅ Dataset downloaded to: {dataset.location}")
        return dataset.location

    def create_dataset_yaml(self, dataset_path):
        """Create dataset.yaml configuration"""
        yaml_content = {
            'path': dataset_path,
            'train': 'images/train',
            'val': 'images/val',
            'test': 'images/test',
            'nc': 4,
            'names': {
                0: 'red_light_violation',
                1: 'speeding_violation',
                2: 'parking_violation',
                3: 'vehicle'
            }
        }
        
        yaml_path = os.path.join(dataset_path, 'data.yaml')
        with open(yaml_path, 'w') as f:
            yaml.dump(yaml_content, f)
        
        print(f"✅ Dataset config created: {yaml_path}")
        return yaml_path

    def train_model(self, data_yaml, epochs=100, img_size=640, batch_size=16):
        """
        Train YOLO model with advanced settings
        
        Args:
            data_yaml: Path to data.yaml
            epochs: Number of training epochs
            img_size: Image size for training
            batch_size: Batch size
        """
        print(f"🚀 Starting training for {epochs} epochs...")
        
        results = self.model.train(
            data=data_yaml,
            epochs=epochs,
            imgsz=img_size,
            batch=batch_size,
            device=self.device,
            
            # Optimization settings
            optimizer='SGD',                    # or 'Adam', 'AdamW'
            lr0=0.01,                          # Initial learning rate
            lrf=0.01,                          # Final learning rate (lr0 * lrf)
            momentum=0.937,
            weight_decay=0.0005,
            warmup_epochs=3,
            warmup_momentum=0.8,
            
            # Augmentation
            hsv_h=0.015,                       # HSV-Hue augmentation
            hsv_s=0.7,                         # HSV-Saturation augmentation
            hsv_v=0.4,                         # HSV-Value augmentation
            degrees=10,                        # Rotation
            translate=0.1,                     # Translation
            scale=0.5,                         # Scaling
            flipud=0.5,                        # Flip upside-down
            fliplr=0.5,                        # Flip left-right
            mosaic=1.0,                        # Mosaic augmentation
            
            # EarlyStopping
            patience=20,
            
            # Saving
            save=True,
            save_period=10,
            save_txt=True,
            
            # Validation
            val=True,
            plots=True,
            
            # Name
            name='traffic_violation_detector',
            project='runs/detect',
            
            # Half precision
            half=True if self.device == 'cuda' else False,
        )
        
        print(f"✅ Training completed!")
        return results

    def validate_model(self, data_yaml):
        """Validate trained model"""
        print("📊 Validating model...")
        
        metrics = self.model.val(data=data_yaml)
        
        print(f"mAP50: {metrics.box.map50:.3f}")
        print(f"mAP50-95: {metrics.box.map:.3f}")
        print(f"Precision: {metrics.box.mp:.3f}")
        print(f"Recall: {metrics.box.mr:.3f}")
        
        return metrics

    def test_on_images(self, image_path, conf_threshold=0.5):
        """Test model on single image"""
        print(f"🧪 Testing on image: {image_path}")
        
        results = self.model.predict(
            source=image_path,
            conf=conf_threshold,
            save=True,
            line_width=2,
            agnostic_nms=True,
        )
        
        for result in results:
            print(f"Found {len(result.boxes)} objects")
            for box in result.boxes:
                print(f"  - {result.names[int(box.cls)]}: {box.conf:.3f}")
        
        return results

    def test_on_video(self, video_path, conf_threshold=0.5):
        """Test model on video"""
        print(f"🎥 Testing on video: {video_path}")
        
        results = self.model.predict(
            source=video_path,
            conf=conf_threshold,
            save=True,
            line_width=2,
            agnostic_nms=True,
        )
        
        print("✅ Video processing completed")
        return results

    def export_model(self, export_format='onnx'):
        """
        Export model to different formats
        
        Args:
            export_format: Format (pytorch, onnx, coreml, tflite, pb, etc.)
        """
        print(f"📤 Exporting model to {export_format}...")
        
        path = self.model.export(format=export_format, half=True)
        
        print(f"✅ Model exported to: {path}")
        return path

    def optimize_for_inference(self):
        """Optimize model for inference"""
        print("⚡ Optimizing model for inference...")
        
        # Export to ONNX
        onnx_path = self.export_model('onnx')
        
        # Quantization (optional)
        print("Applying quantization...")
        torch.quantization.quantize_dynamic(
            self.model.model,
            {torch.nn.Linear},
            dtype=torch.qint8
        )
        
        print("✅ Optimization completed")
        return onnx_path

    def compare_models(self, model1_path, model2_path, test_image_path):
        """Compare two models side by side"""
        print("🔍 Comparing models...")
        
        model1 = YOLO(model1_path)
        model2 = YOLO(model2_path)
        
        img = cv2.imread(test_image_path)
        
        # Predict with both models
        results1 = model1.predict(source=test_image_path, conf=0.5)
        results2 = model2.predict(source=test_image_path, conf=0.5)
        
        print(f"Model 1 detections: {len(results1[0].boxes)}")
        print(f"Model 2 detections: {len(results2[0].boxes)}")
        
        # Compare metrics
        print(f"Model 1 inference time: {results1[0].speed['inference']:.2f}ms")
        print(f"Model 2 inference time: {results2[0].speed['inference']:.2f}ms")

    def fine_tune_on_custom_data(self, custom_data_path, epochs=50):
        """Fine-tune pre-trained model on custom data"""
        print("🎯 Fine-tuning on custom data...")
        
        # Create data.yaml for custom data
        data_yaml = self.create_dataset_yaml(custom_data_path)
        
        # Train with lower learning rate for fine-tuning
        results = self.model.train(
            data=data_yaml,
            epochs=epochs,
            imgsz=640,
            batch=8,
            device=self.device,
            lr0=0.001,  # Lower learning rate for fine-tuning
            patience=15,
            half=True if self.device == 'cuda' else False,
        )
        
        return results


def main():
    """Example usage"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Advanced YOLO Training')
    parser.add_argument('--mode', choices=['train', 'validate', 'test', 'export', 'compare'],
                        default='train', help='Operation mode')
    parser.add_argument('--model-size', choices=['n', 's', 'm', 'l', 'x'],
                        default='m', help='Model size')
    parser.add_argument('--epochs', type=int, default=100, help='Training epochs')
    parser.add_argument('--batch-size', type=int, default=16, help='Batch size')
    parser.add_argument('--image', type=str, help='Image path for testing')
    parser.add_argument('--video', type=str, help='Video path for testing')
    
    args = parser.parse_args()
    
    trainer = YOLOTrainer(model_size=args.model_size)
    
    if args.mode == 'train':
        print("📥 Using pre-downloaded dataset...")
        dataset_path = 'datasets/traffic_violation'
        data_yaml = trainer.create_dataset_yaml(dataset_path)
        trainer.train_model(data_yaml, epochs=args.epochs, batch_size=args.batch_size)
        trainer.validate_model(data_yaml)
        
    elif args.mode == 'validate':
        dataset_path = 'datasets/traffic_violation'
        data_yaml = trainer.create_dataset_yaml(dataset_path)
        trainer.validate_model(data_yaml)
        
    elif args.mode == 'test':
        if args.image:
            trainer.test_on_images(args.image)
        elif args.video:
            trainer.test_on_video(args.video)
        else:
            print("Provide --image or --video argument")
    
    elif args.mode == 'export':
        trainer.optimize_for_inference()
        trainer.export_model('onnx')
        trainer.export_model('tflite')
        
    elif args.mode == 'compare':
        print("Model comparison example")


if __name__ == '__main__':
    main()
