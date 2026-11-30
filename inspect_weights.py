import torch
import sys

paths = [
    r"E:\projects\agri new\model_weights\spectral_net.pt",
    r"E:\projects\agri new\model_weights\spatial_net.pt",
    r"E:\projects\agri new\model_weights\temporal_net.pt",
    r"E:\projects\agri new\model_weights\ensemble.pt"
]

for p in paths:
    print(f"\n--- {p} ---")
    try:
        sd = torch.load(p, map_location='cpu')
        print(list(sd.keys())[:15])
    except Exception as e:
        print(e)
