# ps8.py
# Completed by: Miles Smith

# Please read the README completely before getting started
# Please make sure you read Chapter 6 of CCSPiP
# You will probably need all of these imports, with the possible exception of itertools
from pathlib import Path
from data_point import DataPoint
from kmeans import KMeans
from PIL import Image

NUM_COLORS = 7
THUMBNAIL_SIZE = (256, 256)


def get_color_points(image):
    image = image.convert("RGB")
    points = []
    for pixel in image.getdata():
        points.append(DataPoint(pixel))
    return points


def make_clusters(points, num_colors):
    kmeans = KMeans(num_colors, points)
    return kmeans.run()

def posterize(image, clusters):
    palette = []
    for cluster in clusters:
        for value in cluster.centroid.dimensions:
            palette.append(round(value))  

    while len(palette) < 256 * 3:
        palette.extend(palette[0:3])

    palette_image = Image.new("P", (1, 1))
    palette_image.putpalette(palette)

    result = image.convert("RGB").quantize(palette=palette_image, dither=Image.Dither.NONE)
    return result.convert("RGB")


if __name__ == "__main__":
    img_path = Path(__file__).with_name('sunflowers.jpeg')
    img = Image.open(img_path.absolute())
    thumbnail = img.copy()
    thumbnail.thumbnail(THUMBNAIL_SIZE)

    points = get_color_points(thumbnail)
    clusters = make_clusters(points, NUM_COLORS)

    posterized_img = posterize(img, clusters)

    posterized_img.save(Path(__file__).with_name('sunflowers_quantized.png'))
    posterized_img.show()
