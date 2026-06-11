import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from urllib.request import urlretrieve

flags = {
    "Uzbekistan": "https://flagcdn.com/w320/uz.png",
    "USA": "https://flagcdn.com/w320/us.png",
    "Turkey": "https://flagcdn.com/w320/tr.png",
    "Japan": "https://flagcdn.com/w320/jp.png"
}

for country, url in flags.items():
    filename = country + ".png"
    urlretrieve(url, filename)

    img = mpimg.imread(filename)

    plt.figure(figsize=(4, 2))
    plt.imshow(img)
    plt.axis("off")
    plt.title(country)
    plt.show()