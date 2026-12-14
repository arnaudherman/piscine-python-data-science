import numpy
import matplotlib.pyplot as plt  # pyplot = fenetre
from load_image import ft_load  # load ex02


def parsing(array) -> bool:
    """Check image RGB sinon print erreur"""
    if not isinstance(array, numpy.ndarray):  # None si load rate
        print("Error: image must be a numpy array")
        return False
    # ndim = nb niveaux shape[2] = R G B
    if array.ndim != 3 or array.shape[2] != 3:
        print("Error: image must be in RGB format")
        return False
    return True


def show(array: numpy.ndarray, title: str) -> None:
    """Affiche image avec titre"""
    plt.imshow(array)  # 3 canaux pas besoin de cmap
    plt.title(title)
    plt.show()  # bloque jusqu'a fermer echelle auto


def ft_invert(array) -> numpy.ndarray:
    """Inverts the color of the image received"""
    # = + - *
    if not parsing(array):
        return None
    # 0 -> 255 200 -> 55 sur tous les pixels sans boucle
    new = 255 - array  # nouveau tableau deja pas besoin de copy
    show(new, "Invert")
    return new


def ft_red(array) -> numpy.ndarray:
    """Garde que le rouge"""
    # = *
    if not parsing(array):
        return None
    new = array.copy()  # tester reutilise array donc copy
    # [:, :, 1] = tout le vert [:, :, 2] = tout le bleu
    new[:, :, 1] = new[:, :, 1] * 0
    new[:, :, 2] = new[:, :, 2] * 0
    show(new, "Red")
    return new


def ft_green(array) -> numpy.ndarray:
    """Garde que le vert"""
    # = -
    if not parsing(array):
        return None
    new = array.copy()
    # x - x = 0 rouge et bleu off
    new[:, :, 0] = new[:, :, 0] - new[:, :, 0]
    new[:, :, 2] = new[:, :, 2] - new[:, :, 2]
    show(new, "Green")
    return new


def ft_blue(array) -> numpy.ndarray:
    """Garde que le bleu"""
    # = only donc 0 direct
    if not parsing(array):
        return None
    new = array.copy()
    new[:, :, 0] = 0
    new[:, :, 1] = 0
    show(new, "Blue")
    return new


def ft_grey(array) -> numpy.ndarray:
    """Gris en gardant 3 canaux"""
    # = /
    if not parsing(array):
        return None
    new = array.copy()
    # + interdit donc numpy.sum fonction pas operateur
    # sum evite overflow uint8 200 + 100 = 44
    # axis=2 couleurs keepdims (h, w, 1)
    grey = numpy.sum(array, axis=2, keepdims=True) / 3
    # broadcasting (h, w, 1) copie dans les 3 canaux R = G = B
    new[:, :, :] = grey  # uint8 coupe les float
    show(new, "Grey")
    return new


def main():
    """Tests perso 5 filtres puis erreur"""
    array = ft_load("landscape.jpg")
    if array is None:
        return
    print(array)  # pixels comme sujet
    ft_invert(array)
    ft_red(array)
    ft_green(array)
    ft_blue(array)
    ft_grey(array)
    print(ft_invert.__doc__)

    print("--- pas une image ---")
    print(ft_red("abc"))


if __name__ == "__main__":
    main()
