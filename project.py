import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageOps
import scipy as sp
from astropy.modeling import models, fitting
from matplotlib.image import imread
import os

PROBE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "probes", "red_laser.jpg")
DARK_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "darks", "dark_red_laser.jpg")
CORRECTED_PROBE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corrected_probe.png")

results = {}

def main():
    user = User(PROBE_FILE)
    process = Process_spectrum_image(PROBE_FILE, DARK_FILE, results, CORRECTED_PROBE)

def pixel_distance(p1, p2):
    if p1 == p2:
        raise ValueError("Two points are the same.")
    else:
        return np.abs(p2 - p1)

def calc_reference(some_points, x0, ratio, grating_constant, distance):
    print(some_points)
    print(x0)
    print(ratio)
    print(grating_constant)
    print(distance)
    
    
    wavelengths = []
    points = []

    for point in some_points:
        point = float(point)

        """calculating the pixelposition in m based on the ratio"""
        e = ((point - x0) / (ratio)) * 10**-3
            

        """formular of wavelength based on the maximum of order 0"""
        lambda_0 = float(grating_constant * 10**-9) * ((e) / (((distance*10**-3)**2 + (e)**2)**0.5))
        lambda_1 = lambda_0 * 10**9 #wavelength in nm

        wavelengths.append(float(lambda_1))
        points.append(point)
    print(wavelengths)
    print(points)
    return wavelengths, points

def calibrate_pixels(pixel_reference, wavelength_reference, pixel_position):
    pixel_reference = np.asarray(pixel_reference, dtype=float)
    wavelength_reference = np.asarray(wavelength_reference, dtype=float)

    fit_poly = fitting.LinearLSQFitter()
    model = models.Polynomial1D(degree=1)
    wl_calib = fit_poly(model, pixel_reference, wavelength_reference)
    return wl_calib(pixel_position)

class User:
    def __init__(self, path):
        self.path = path
        self.img = imread(self.path)

        self.maxi = self.select_points(1, "Select the first Maximum of order 0")[0]
        print(f"Selected poit for Maximum of order 0: {self.maxi}")

        self.ref = self.select_points(2, "Select two points that are 10mm apart")
        self.dist_ref = pixel_distance(self.ref[0], self.ref[1])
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


class Process_spectrum_image:
    def __init__(self, probe_path, dark_image_path, results, corrected_image_path):
        self.probe_path = probe_path
        self.dark_image_path = dark_image_path
        self.results = results
        self.corrected_image_path = corrected_image_path

        self.filter_image()

        im = Image.open(self.corrected_image_path)

        gray_array = np.array(im.convert("L"), dtype=np.uint8)

        y_values = gray_array.reshape(-1)
        x_values = np.arange(len(y_values))
        x_values = self.pixels_to_wavelength(x_values)

        fig, ax = plt.subplots()

        y_values = sp.ndimage.gaussian_filter1d(y_values, sigma=1)
        ax.plot(x_values, y_values, color='blue', label='Smoothed')

        peaks = sp.signal.find_peaks(y_values, height=50)[0]
        ax.plot(x_values[peaks], y_values[peaks], "x", label='Peaks', color='red')

        ax.set_xlabel("wavelength (nm)")
        ax.set_ylabel("intensity")
        ax.set_title("Spectral Intensity Distribution")

        ax.set_xlim(380, 780)
        ax.set_ylim(0, 255)

        fig.tight_layout()
        plt.show()

        im.close()

    def pixels_to_wavelength(self, pixel_position):
        x0 = self.results["Maximum of order 0"]
        ratio = self.results["ratio (pixels/mm)"]
        some_points = self.results["Additional points"]
        grating_constant = self.results["grating constant (nm)"]
        distance = self.results["distance (mm)"]

        wavelengths, points = calc_reference(some_points, x0, ratio, grating_constant, distance)
        return calibrate_pixels(points, wavelengths, pixel_position)

    def filter_image(self):
        with Image.open(self.dark_image_path) as dark_image, Image.open(self.probe_path) as probe_image:

            dark_gray = dark_image.convert("L")
            probe_gray = probe_image.convert("L")

            size = (probe_image.width, 1)

            probe_image = ImageOps.fit(probe_gray, size)
            dark_image = ImageOps.fit(dark_gray, size)

            dark_array = np.array(dark_image, dtype=np.float32)
            probe_array = np.array(probe_image, dtype=np.float32)

            corrected_array = probe_array - dark_array
            corrected_array[corrected_array < 0] = 0
            corrected_image = Image.fromarray(corrected_array.astype(np.uint8))
            corrected_image.save(self.corrected_image_path)



if __name__ == "__main__":
    main()