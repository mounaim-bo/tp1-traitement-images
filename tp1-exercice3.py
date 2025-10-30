import cv2
import matplotlib.pyplot as plt
import numpy as np

img = cv2.imread("lenna.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def inverserCouleur(couleur):

    inverted = 255 - couleur

    plt.imshow(inverted, cmap='gray')

    plt.show()

inverserCouleur(gray)