import user
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter, ImageOps
import scipy as sp
from astropy.modeling import models, fitting
from matplotlib.image import imread

image_path = r"C:\Users\leolu\OneDrive\DSA2026\Code\probes\spektrum_1.png"           #WICHTIG!!!!!!!!!!!!
dark_image_path = r"C:\Users\leolu\OneDrive\DSA2026\Code\darks\dark.png" 

def main():
    ...

class user:
    def __init__(self, path):
        self.path = path

    def select_points(self, n_points, title):
        ...

    def pixel_distance(self, p1, p2):
        ...

class process_spectrum_image:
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