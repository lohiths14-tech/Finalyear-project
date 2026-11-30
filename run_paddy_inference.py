import os
import sys
import json
import cv2
from pathlib import Path

# Add backend to path
ROOT = Path(r"e:\projects\agri new\backend")
sys.path.insert(0, str(ROOT))

from app.core.config import settings
from app.services.inference_service import InferenceService

def main():
    photos_dir = Path(r"e:\projects\agri new\paddy photos")
    
    # Check if models exist
    model_paths = settings.get_model_paths()
    print("Model paths found:", model_paths)
    
    # Initialize the inference service with dummy model paths to trigger the loading of the new weights
    print("Initializing InferenceService with trained weights...")
    svc = InferenceService(model_paths={"dummy": "dummy"})
    
    results = {}
    
    for img_file in photos_dir.glob("*.JPG"):
        print(f"Processing {img_file.name}...", flush=True)
        img = cv2.imread(str(img_file))
        if img is None:
            print(f"Failed to read {img_file.name}")
            continue
            
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Call analyze_leaf
        result = svc.analyze_leaf(img_rgb, assess_quality=False)
        print(f"  Result: {result['disease_type']} | Severity: {result['severity']} | Confidence: {result['confidence']}")
        
        results[img_file.name] = {
            "disease_type": result.get("disease_type"),
            "severity": result.get("severity"),
            "confidence": result.get("confidence"),
            "treatment": result.get("treatment")
        }
        
    out_file = r"e:\projects\agri new\paddy_inference_results.json"
    with open(out_file, "w") as f:
        json.dump(results, f, indent=4)
        
    print(f"Done. Results saved to {out_file}")

if __name__ == "__main__":
    main()
