import matplotlib.pyplot as plt
import numpy as np
import cv2 as cv
def main():
    matG = cv.imread(r"c:/M2i/Traitement images/Lenna.png", 0)
    plt.imshow(matG, cmap='gray')
    plt.show()
if __name__ == "__main__":
    main()