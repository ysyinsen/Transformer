import torch

x = torch.tensor([1, 2, 3, 4, 5])
# x = torch.unsqueeze(x, 1)
# print(x)
# x = torch.unsqueeze(x, 1)
# print(x)
# Size[5]
x.shape 

# x.unsqueeze(0)

[1,5]

# [[1,2,3,4,5]]

x.unsqueeze(1)

[5,1]

[[],[],[],[],[]]

x.unsqueeze(0,1,2)

[1,5,1]

[[[],[],[],[],[]]]
[5,1,1]
[5,1,1]