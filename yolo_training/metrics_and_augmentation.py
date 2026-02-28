import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, classification_report, precision_recall_curve, auc
import seaborn as sns

class YOLOMetricsEvaluator:
    """Comprehensive YOLO model evaluation and metrics"""
    
    def __init__(self):
        self.metrics = {}
    
    def calculate_ap(self, tp, fp, n_gt):
        """Calculate Average Precision (AP)"""
        tp = np.cumsum(tp)
        fp = np.cumsum(fp)
        
        recall = tp / n_gt
        precision = tp / (tp + fp)
        
        # Calculate AP using trapezoid rule
        ap = np.trapz(precision, recall)
        return ap, precision, recall
    
    def calculate_map(self, predictions, groundtruth, iou_threshold=0.5):
        """Calculate mAP (mean Average Precision)"""
        aps = []
        
        for class_id in range(4):  # 4 classes: red_light, speeding, parking, vehicle
            tp = []
            fp = []
            n_gt = 0
            
            for pred, gt in zip(predictions, groundtruth):
                # Count ground truth
                n_gt += len([g for g in gt if g['class'] == class_id])
                
                # Calculate IoU and match predictions
                for p in pred:
                    if p['class'] != class_id:
                        continue
                    
                    max_iou = 0
                    max_gt_idx = -1
                    
                    for gt_idx, g in enumerate(gt):
                        if g['class'] != class_id:
                            continue
                        
                        iou = self.calculate_iou(p['bbox'], g['bbox'])
                        if iou > max_iou:
                            max_iou = iou
                            max_gt_idx = gt_idx
                    
                    if max_iou >= iou_threshold:
                        tp.append(1)
                        fp.append(0)
                    else:
                        tp.append(0)
                        fp.append(1)
            
            if n_gt > 0:
                ap, _, _ = self.calculate_ap(np.array(tp), np.array(fp), n_gt)
                aps.append(ap)
        
        return np.mean(aps)
    
    def calculate_iou(self, box1, box2):
        """Calculate Intersection over Union"""
        x1_min, y1_min, x1_max, y1_max = box1
        x2_min, y2_min, x2_max, y2_max = box2
        
        inter_xmin = max(x1_min, x2_min)
        inter_ymin = max(y1_min, y2_min)
        inter_xmax = min(x1_max, x2_max)
        inter_ymax = min(y1_max, y2_max)
        
        if inter_xmax < inter_xmin or inter_ymax < inter_ymin:
            return 0
        
        inter_area = (inter_xmax - inter_xmin) * (inter_ymax - inter_ymin)
        box1_area = (x1_max - x1_min) * (y1_max - y1_min)
        box2_area = (x2_max - x2_min) * (y2_max - y2_min)
        
        union_area = box1_area + box2_area - inter_area
        iou = inter_area / union_area
        
        return iou
    
    def plot_precision_recall_curve(self, precision, recall, class_name):
        """Plot precision-recall curve"""
        plt.figure(figsize=(10, 6))
        plt.plot(recall, precision, 'b-', linewidth=2)
        plt.xlabel('Recall')
        plt.ylabel('Precision')
        plt.title(f'Precision-Recall Curve: {class_name}')
        plt.grid(True, alpha=0.3)
        plt.savefig(f'pr_curve_{class_name}.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_confusion_matrix(self, predictions, groundtruth, class_names):
        """Plot confusion matrix"""
        true_labels = []
        pred_labels = []
        
        for pred, gt in zip(predictions, groundtruth):
            for g in gt:
                true_labels.append(g['class'])
            for p in pred:
                pred_labels.append(p['class'])
        
        cm = confusion_matrix(true_labels, pred_labels)
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                    xticklabels=class_names, yticklabels=class_names)
        plt.xlabel('Predicted')
        plt.ylabel('Ground Truth')
        plt.title('Confusion Matrix')
        plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
        plt.close()


class DataAugmentationPipeline:
    """Advanced data augmentation techniques"""
    
    @staticmethod
    def mosaic_augmentation(images, labels, tile_size=640):
        """Mosaic augmentation - combine 4 images"""
        h, w = tile_size, tile_size
        mosaic = np.zeros((h * 2, w * 2, 3), dtype=np.uint8)
        
        # Random cuts
        cx = np.random.randint(w // 2, w + w // 2)
        cy = np.random.randint(h // 2, h + h // 2)
        
        positions = [(0, 0, cx, cy), (cx, 0, w, cy), 
                     (0, cy, cx, h), (cx, cy, w, h)]
        
        new_labels = []
        
        for i, (x1, y1, x2, y2) in enumerate(positions):
            if i < len(images):
                img = images[i]
                # Resize and place
                img_resized = cv2.resize(img, (x2 - x1, y2 - y1))
                mosaic[y1:y2, x1:x2] = img_resized
                
                # Adjust labels
                for label in labels[i]:
                    new_label = label.copy()
                    new_label['bbox'] = (
                        label['bbox'][0] + x1,
                        label['bbox'][1] + y1,
                        label['bbox'][2] + x1,
                        label['bbox'][3] + y1,
                    )
                    new_labels.append(new_label)
        
        return mosaic, new_labels
    
    @staticmethod
    def mixup_augmentation(img1, img2, alpha=0.5):
        """Mixup augmentation - blend two images"""
        blended = cv2.addWeighted(img1, alpha, img2, 1 - alpha, 0)
        return blended
    
    @staticmethod
    def cutout_augmentation(image, num_holes=4, hole_size=32):
        """Cutout augmentation - randomly mask patches"""
        h, w = image.shape[:2]
        
        for _ in range(num_holes):
            y = np.random.randint(0, h)
            x = np.random.randint(0, w)
            
            y1 = max(0, y - hole_size // 2)
            y2 = min(h, y + hole_size // 2)
            x1 = max(0, x - hole_size // 2)
            x2 = min(w, x + hole_size // 2)
            
            image[y1:y2, x1:x2] = 0
        
        return image


# Usage
if __name__ == "__main__":
    evaluator = YOLOMetricsEvaluator()
    augmentation = DataAugmentationPipeline()
    
    print("✅ Metrics evaluator and augmentation pipeline ready")
