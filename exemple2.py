import matplotlib.pyplot as plt
import numpy as np
import cv2 as cv
def main():
    im = cv.imread(r"c:/M2i/Traitement images/Lenna.png")
    plt.imshow(im[..., ::])
    plt.show()
    plt.imsave("ImageTest.png", im)
if __name__ == "__main__":
    main()