import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter, ImageOps
import scipy as sp
from astropy.modeling import models, fitting
from matplotlib.image import imread

results = {}

def main():
    user = User(r"C:\Users\leolu\OneDrive\Dokumente\GitHub\cs50spectrometer\probes\red_laser.png")
class User:
    def __init__(self, path):
        self.path = path
        self.img = imread(self.path)

        self.maxi = self.select_points(1, "Select the first Maximum of order 0")[0]
        print(f"Selected poit for Maximum of order 0: {self.maxi}")

        self.ref = self.select_points(2, "Select two points that are 10mm apart")
        self.dist_ref = self.pixel_distance(self.ref[0], self.ref[1])
        print(f"Selected points for 10mm distance: {self.ref[0]}, {self.ref[1]} with pixel distance: {self.dist_ref}")

        self.ratio = self.dist_ref / float(10)

        self.some_points = self.select_points(5, "Select 5 additional points for analysis")

        self.grating_constant = float(input("Enter the grating constant (in nm): "))
        self.distance = float(input("Enter the distance to screen (in mm): "))

        global results 
        results = {
            "Maximum of order 0": self.maxi,
            "ratio (pixels/mm)": self.ratio,
            "Additional points": self.some_points,
            "grating constant (nm)": self.grating_constant,
            "distance (mm)": self.distance     
        }

    def select_points(self, n_points, title):
        xcords = []
        while True:
                fig, ax = plt.subplots()
                ax.imshow(self.img)
                ax.set_title(f"{title} - Select {n_points} points")
        
                points = plt.ginput(n_points, timeout=0)
        
                for i, (x, y) in enumerate(points):
                    ax.plot(x, y, 'rx')
                    ax.annotate(str(i + 1), (x, y), textcoords="offset points", xytext=(5, 5), color='red')
                    xcords.append(x)
        
                fig.canvas.draw()
                plt.show(block=False)
                plt.pause(0.1)
        
                antwort = input(f"Are you satisfied with the selected points? (y/n): ").strip().lower()
                plt.close(fig)
        
                if antwort in ("j", "ja", "y", "yes"):
                    return xcords
                else:
                    xcords.clear()
                    print("Please select the points again.")

    def pixel_distance(self, p1, p2):
                return np.abs(p2 - p1)
         

class Process_spectrum_image:
    def __init__(self, probe_path, dark_image_path):
        self.probe_path = probe_path
        self.dark_image_path = dark_image_path

    def filter_image(self):
        ...

    def wavelength_to_pixels(self):
        ...

    def calc_reference():
        ...

if __name__ == "__main__":
    main()