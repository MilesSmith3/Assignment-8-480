# ps8.py
# Completed by: Miles Smith

# Please read the README completely before getting started
# Please make sure you read Chapter 6 of CCSPiP
# You will probably need all of these imports, with the possible exception of itertools
from pathlib import Path
from data_point import DataPoint
from kmeans import KMeans
from PIL import Image
import itertools

NUM_COLORS = 7
THUMBNAIL_SIZE = (256, 256)


def get_data_points(image: Image.Image) -> list[DataPoint]:
    """Turn every pixel of the image into a 3-dimensional (R, G, B) DataPoint."""
    rgb = image.convert("RGB")
    return [DataPoint(pixel) for pixel in rgb.getdata()]


def cluster_colors(points: list[DataPoint], k: int) -> list[KMeans.Cluster]:
    """Run the book's k-means on the color points and return the clusters."""
    kmeans: KMeans[DataPoint] = KMeans(k, points)
    return kmeans.run()


def quantize_image(image: Image.Image, centroids: list[DataPoint]) -> Image.Image:
    """Recolor image using only the centroid colors as the palette (no dithering)."""
    palette_colors = [tuple(round(v) for v in c.dimensions) for c in centroids]
 
    while len(palette_colors) < 256:
        palette_colors.append(palette_colors[0])
    flat_palette = list(itertools.chain.from_iterable(palette_colors))

    palette_img = Image.new("P", (1, 1))
    palette_img.putpalette(flat_palette)

    quantized = image.convert("RGB").quantize(palette=palette_img, dither=Image.Dither.NONE)
    return quantized.convert("RGB")


if __name__ == "__main__":
    img_path = Path(__file__).with_name('sunflowers.jpeg')
    img = Image.open(img_path.absolute())
    thumbnail = img.copy()
    thumbnail.thumbnail(THUMBNAIL_SIZE)

    points = get_data_points(thumbnail)                     
    clusters = cluster_colors(points, NUM_COLORS)
    centroids = [cluster.centroid for cluster in clusters]
    posterized_img = quantize_image(img, centroids)         

    posterized_img.save(Path(__file__).with_name('sunflowers_quantized.png'))
    posterized_img.show()
