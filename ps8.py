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

def posterize(image, num_colors):
    """Return a new image that uses only num_colors colors, found with k-means."""
    rgb = image.convert("RGB")
    colors = list(rgb.getdata())  

    points = [DataPoint(color) for color in colors]
    original = {id(p): c for p, c in zip(points, colors)}

    kmeans = KMeans(num_colors, points)
    clusters = kmeans.run()


    cluster_color = {}
    for cluster in clusters:
        if not cluster.points:
            continue
        n = len(cluster.points)
        avg = tuple(
            round(sum(original[id(p)][i] for p in cluster.points) / n)
            for i in range(3)
        )
        for p in cluster.points:
            cluster_color[id(p)] = avg

    new_pixels = [cluster_color[id(p)] for p in points]
    result = Image.new("RGB", rgb.size)
    result.putdata(new_pixels)
    return result


if __name__ == "__main__":
    img_path = Path(__file__).with_name('sunflowers.jpeg')
    img = Image.open(img_path.absolute())
    thumbnail = img.copy()
    thumbnail.thumbnail(THUMBNAIL_SIZE)
    
    posterized_img = posterize(thumbnail, NUM_COLORS)

    posterized_img.save(Path(__file__).with_name('sunflowers_quantized.png'))
    posterized_img.show()
