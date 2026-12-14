import os
import numpy
from PIL import Image  # PIL = pillow


def ft_load(path: str) -> numpy.ndarray:
    """Load image JPG/JPEG affiche la shape et renvoie pixels."""
    try:
        if not isinstance(path, str):
            raise TypeError("path must be a str")
        if not path.lower().endswith((".jpg", ".jpeg")):  # .JPG aussi
            raise ValueError("only .jpg and .jpeg files are handled")
        if not os.path.isfile(path):
            raise FileNotFoundError(f"{path} not found")

        with Image.open(path) as img:  # ferme tout seul comme fclose
            # img = objet pillow pas un tableau, juste format mode size
            rgb = img.convert("RGB")  # charge les pixels, 3 canaux R G B
        arr = numpy.array(rgb)  # tableau de tableau de tableau
        print(f"The shape of image is: {arr.shape}")  # (hauteur, largeur, 3)
        return arr  # return pas print pour zoom rotate etc
    except (TypeError, ValueError, OSError) as e:  # OSError = faux jpg aussi
        print("Error:", e)
        return None


def main():
    """Tests perso, cas valide puis cas d'erreur."""
    print("--- sujet ---")
    print(ft_load("landscape.jpg"))

    print("--- pas un str ---")
    print(ft_load(42))

    print("--- mauvaise extension ---")
    print(ft_load("image.png"))

    print("--- fichier qui existe pas ---")
    print(ft_load("nope.jpg"))


if __name__ == "__main__":
    main()
