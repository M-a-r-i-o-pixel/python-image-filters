
import filters
from PIL import Image

image_path = "input.jpg"

original = Image.open(image_path).convert('RGB')

original.show()

pixel_functions = [
    filters.complement_filter,
    filters.contrast,
    filters.grey,
    filters.contour,
    filters.to_rgb,
    filters.romanian_flag,
    filters.black_and_white,
    filters.black_and_yellow,
    filters.royal,
    filters.blue_and_white
]

pixels_functions = [
    filters.blur,
    filters.zoom,
    filters.shrink
]

#this are functions made for single pixels
def test_pixel_functions():

    for filter_func in pixel_functions:

        image = original.copy()
        pixels = image.load()

        for x in range(image.width):
            for y in range(image.height):
                r, g, b = pixels[x, y]
                pixels[x, y] = filter_func(r, g, b)

        image.show()

#this are functions made for a group of pixels
def test_pixels_functions():
    for filter_func in pixels_functions:
        image=original.copy()
        pixels=image.load()
        if filter_func==filters.zoom or filter_func==filters.shrink:
            pixels=filter_func(pixels,image.width,image.height,2)
            if pixels is False:
                continue
            height=len(pixels)
            width=len(pixels[0])
            image=Image.new("RGB",(width,height))
            for x in range(width):
                for y in range(height):
                    image.putpixel((x,y),pixels[y][x])
        else:
            filter_func(pixels,image.width,image.height)
        image.show()

def test_all():
    test_pixel_functions()
    test_pixels_functions()

test_all()
