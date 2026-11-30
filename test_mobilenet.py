import torch
import torchvision.models as models

p = r"E:\projects\agri new\model_weights\mobilenet_v2_paddy.pt"
sd = torch.load(p, map_location='cpu')

model = models.mobilenet_v2(num_classes=10)
try:
    model.load_state_dict(sd)
    print("Success! MobileNetV2 loaded perfectly.")
except Exception as e:
    print("Failed to load:", e)
