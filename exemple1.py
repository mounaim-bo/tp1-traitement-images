import matplotlib.pyplot as plt
import numpy as np
import cv2 as cv
def main():
    matrice = cv.imread(r"c:/M2i/Traitement images/Lenna.png")
    matG = cv.cvtColor(matrice, cv.COLOR_BGR2GRAY)
    cv.imwrite("resultat.jpg", matG)
    cv.imshow("Image de matG", matG)
    cv.waitKey(0)
    cv.destroyAllWindows()
    print(matG.shape)
    print(matG[0,0])
    #plt.grid()
    #x = np.linspace(-7, 2, 50)
    #y = x*x+1
    #print(x)
    #print(y)
    #plt.plot(x, y)
    #plt.show()

if __name__ == "__main__":
    main()