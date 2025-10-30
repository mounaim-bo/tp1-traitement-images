import matplotlib.pyplot as plt
import numpy as np
import cv2

img = cv2.imread('lenna.png')

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

img_array = np.array(img_rgb)

img_array[:, 100] = [255, 255, 255]

img_array[100, :] = [255, 255, 255]

plt.imshow(img_array)
plt.show()
