import pytest
import numpy as np
from project import pixel_distance, calc_reference, calibrate_pixels


def test_pixel_distance():
    assert pixel_distance(234.1231, 512.1251) == pytest.approx(278.002)
    assert pixel_distance(365.9666, 428.8826) == pytest.approx(62.916)
    assert pixel_distance(512.1251, 234.1231) == pytest.approx(278.002)

def test_pixel_distance_same_points():
    with pytest.raises(ValueError):
        pixel_distance(200.1, 200.1)
        
def test_calc_reference():
    wavelengths, points = calc_reference([3.0], 0.0, 1.0, 1000.0, 4.0)
    assert wavelengths == pytest.approx([600.0])
    assert points == [3.0]

    pixels = [22.77741935483871, 23.448387096774194, 24.274193548387096,
              24.893548387096775, 25.461290322580645]
    wavelengths, points = calc_reference(
        pixels, 2.596774193548387, 0.14451612903225808, 20.0, 134.0
    )
    assert wavelengths == pytest.approx(
        [14.430696207034666, 14.654836219821034, 14.915224148832854,
         15.099933743101559, 15.261712980654819]
    )
    assert points == pytest.approx(pixels)

def test_calibrate_pixels():
    pixels = [0, 10, 20, 30]
    wavelengths = [400, 420, 440, 460]

    assert calibrate_pixels(pixels, wavelengths, 15) == pytest.approx(430)
    assert calibrate_pixels(pixels, wavelengths, 50) == pytest.approx(500)
    assert calibrate_pixels(pixels, wavelengths, np.array([0, 5, 25])) == pytest.approx(
        [400, 410, 450]
    )


