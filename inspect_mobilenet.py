import torch
p = r"E:\projects\agri new\model_weights\mobilenet_v2_paddy.pt"
sd = torch.load(p, map_location='cpu')
print(list(sd.keys())[:15])
