import matplotlib.pyplot as plt
import numpy as np
import cv2

img = cv2.imread('lenna.png')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

img_rgb[0:255, 0:255, 0] = 0
img_rgb[0:255, 256:512, 1] = 0
img_rgb[256:512, 0:255, 2] = 0

plt.imshow(img_rgb)
plt.show()