import numpy


def slice_me(family: list, start: int, end: int) -> list:
    """Affiche la shape de family, la découpe de start à end, et la renvoie."""
    try:
        if not isinstance(family, list) or len(family) == 0:  # stance check t
            raise TypeError("family must be a non-empty list")
        for row in family:
            if not isinstance(row, list):  # Si c'est pas une list
                raise TypeError("each row of family must be a list")
            if len(row) != len(family[0]):  # Check len car même nb d'ellement
                raise ValueError("all rows must have the same size")
        for n in (start, end):
            if isinstance(n, bool) or not isinstance(n, int):  # bool 0-1
                raise TypeError("start and end must be int")

        arr = numpy.array(family)  # Go en numpy list
        if arr.ndim != 2:
            raise ValueError("family must be a 2D array")
        print(f"My shape is : {arr.shape}")  # shape me dit la dimension
        new = arr[start:end]
        print(f"My new shape is : {new.shape}")
        return new.tolist()  # return list pas numpy
    except (TypeError, ValueError) as e:
        print("Error:", e)
        return []


def main():
    """Tests perso : cas du sujet puis cas d'erreur."""
    family = [[1.80, 78.4], [2.15, 102.7], [2.10, 98.5], [1.88, 75.2]]

    print("--- sujet ---")
    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))

    print("--- pas une liste ---")
    print(slice_me("abc", 0, 2))

    print("--- lignes de tailles differentes ---")
    print(slice_me([[1.80, 78.4], [2.15]], 0, 1))

    print("--- start pas un int ---")
    print(slice_me(family, "0", 2))


if __name__ == "__main__":
    main()
