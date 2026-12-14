import numpy
import matplotlib.pyplot as plt  # pyplot = fenetre
from load_image import ft_load  # load ex02


def zoom(img: numpy.ndarray) -> numpy.ndarray:
    """Cut 400x400 et passe en gris"""
    # load check fichier ici check tableau
    # ndim = nb niveaux shape[2] = R G B
    if img.ndim != 3 or img.shape[2] != 3:
        raise ValueError("image must be in RGB format")
    # trop petite = crop vide sans erreur
    if img.shape[0] < 500 or img.shape[1] < 850:
        raise ValueError("image is too small to zoom")

    # zoom = crop [Y, X] comme ex01 x2
    cut = img[100:500, 450:850]  # 400x400 img intacte

    # gris = moyenne R G B par pixel
    # axis=2 couleurs keepdims (400, 400, 1)
    grey = cut.mean(axis=2, keepdims=True)

    # float -> uint8 0-255 unsigned char
    return grey.astype(numpy.uint8)  # main recup


def transpose(arr: numpy.ndarray) -> numpy.ndarray:
    """Transpose switch H W"""
    # bouger pixels via indices
    h, w = arr.shape  # 2D only d'ou squeeze
    # new tableau sinon ecrase pixels
    # malloc + bzero (w, h) inverse
    new = numpy.zeros((w, h), dtype=arr.dtype)  # garde uint8
    for y in range(h):  # double boucle comme C
        for x in range(w):
            new[x][y] = arr[y][x]  # swap indices
    return new


def main():
    """Load animal.jpeg zoom transpose print avant apres"""
    try:
        img = ft_load("animal.jpeg")
        if img is None:
            return

        square = zoom(img)  # zoom ex03
        print(f"The shape of image is: {square.shape}")
        print(square)  # avant

        # squeeze (400, 400, 1) -> (400, 400)
        new = transpose(square.squeeze())
        print(f"New shape after Transpose: {new.shape}")
        print(new)  # 1re col = 1re ligne

        plt.imshow(new, cmap="gray")  # deja 2D
        plt.show()  # bloque jusqu'a fermer echelle auto
    except KeyboardInterrupt:  # Ctrl+C pas une Exception
        print()
    except Exception as e:  # jamais de crash
        print("Error:", e)


if __name__ == "__main__":
    main()
