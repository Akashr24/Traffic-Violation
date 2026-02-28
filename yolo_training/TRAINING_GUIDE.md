# Advanced YOLO Training Guide

## Quick Start

```bash
# 1. Install dependencies
pip install ultralytics roboflow opencv-python torch torchvision

# 2. Download custom dataset from Roboflow
python advanced_training.py --mode train --epochs 100 --batch-size 16

# 3. Validate model
python advanced_training.py --mode validate

# 4. Test on image
python advanced_training.py --mode test --image path/to/image.jpg

# 5. Test on video
python advanced_training.py --mode test --video path/to/video.mp4

# 6. Export for deployment
python advanced_training.py --mode export
```

## Dataset Structure

```
datasets/traffic_violation/
├── images/
│   ├── train/
│   │   ├── img_001.jpg
│   │   ├── img_002.jpg
│   │   └── ...
│   ├── val/
│   ├── test/
└── labels/
    ├── train/
    │   ├── img_001.txt
    │   └── ...
    ├── val/
    └── test/
```

## YOLO Label Format

```txt
<class_id> <x_center> <y_center> <width> <height>
0 0.5 0.5 0.4 0.3
1 0.2 0.7 0.15 0.2
```

## Model Sizes & Speed

| Model | Size | mAP50 | Speed (GPU) | Memory |
|-------|------|-------|-----------|--------|
| YOLOv8n | 3.2M | 37.3 | 6.3ms | 165MB |
| YOLOv8s | 11.2M | 44.9 | 6.6ms | 457MB |
| YOLOv8m | 25.9M | 50.2 | 8.4ms | 1.11GB |
| YOLOv8l | 43.7M | 52.9 | 12.3ms | 1.91GB |
| YOLOv8x | 71.4M | 54.4 | 20.1ms | 2.88GB |

## Training Tips

1. **Learning Rate**: Start with 0.01, reduce if diverging
2. **Batch Size**: Higher batch = better stability (16-32 recommended)
3. **Epochs**: 100-200 for good convergence
4. **Augmentation**: Enable for small datasets
5. **Early Stopping**: Stop if validation loss plateaus

## Hyperparameter Tuning

```python
# Grid search for optimal hyperparameters
hyperparams = {
    'lr0': [0.001, 0.01, 0.1],
    'momentum': [0.6, 0.8, 0.9],
    'weight_decay': [0.0, 0.0005, 0.001],
}
```

## Performance Optimization

- **Half Precision**: Use `half=True` for 2x speedup
- **TensorRT**: Export to TensorRT for Nvidia GPUs
- **ONNX**: Cross-platform deployment
- **Quantization**: Reduce model size by 4x

## Metrics Explained

- **Precision**: TP / (TP + FP) - False positive rate
- **Recall**: TP / (TP + FN) - False negative rate
- **mAP**: Mean Average Precision across all classes
- **F1 Score**: Harmonic mean of precision and recall

## Common Issues

### Low Accuracy
- Check dataset quality and labels
- Increase training time/epochs
- Adjust learning rate
- Use augmentation

### Overfitting
- Use regularization (weight_decay)
- Data augmentation
- Early stopping
- More diverse training data

### Undertraining
- Increase epochs
- Lower learning rate
- Check for bugs in data loading
