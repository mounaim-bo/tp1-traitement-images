import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("lenna.png")

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)