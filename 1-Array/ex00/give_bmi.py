import numpy


def parsing(lst: list, name: str) -> None:
    """Parse pour nombres > 0."""
    if not isinstance(lst, list):
        raise TypeError(f"{name} must be a list")
    for x in lst:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError(f"{name} must contain only int or float")
        if x <= 0:
            raise ValueError(f"{name} can't be negative or equal to zero")


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Parse les entrées puis calcule le BMI poids / taille au carré."""
    try:
        parsing(height, "height")
        parsing(weight, "weight")
        if len(height) != len(weight):
            raise ValueError("height and weight must have the same size")
        h = numpy.array(height)
        w = numpy.array(weight)
        bmi = w / h ** 2  # l'imc il faut la cal avec la taille au carré
        return bmi.tolist()
    except (TypeError, ValueError) as e:
        print("Error:", e)
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Renvoie True pour chaque BMI < de limit."""
    try:
        parsing(bmi, "bmi")
        if isinstance(limit, bool) or not isinstance(limit, int):
            raise TypeError("limit must be an int")
        b = numpy.array(bmi)
        above = b > limit
        return above.tolist()
    except (TypeError, ValueError) as e:
        print("Error:", e)
        return []


def main():
    """Tests perso : cas valides puis cas d'erreur, avec l'attendu."""
    print("===== CAS VALIDES =====")

    print("--- sujet ---")
    bmi = give_bmi([2.71, 1.15], [165.3, 38.4])
    print(bmi, type(bmi))
    print("expected: [22.507863455018317, 29.0359168241966] <class 'list'>")
    print(apply_limit(bmi, 26))
    print("expected: [False, True]")

    print("--- int au lieu de float ---")
    print(give_bmi([2, 1], [80, 50]))
    print("expected: [20.0, 50.0]")

    print("--- liste vide ---")
    print(give_bmi([], []))
    print("expected: []")

    print("\n===== CAS D'ERREUR =====")

    print("--- tailles differentes ---")
    print(give_bmi([1.8, 1.7], [70]))
    print("expected: Error: height and weight must have the same size / []")

    print("--- element non numerique ---")
    print(give_bmi([1.8, "a"], [70, 60]))
    print("expected: Error: height must contain only int or float / []")

    print("--- bool (True == 1) ---")
    print(give_bmi([True, 1.7], [70, 60]))
    print("expected: Error: height must contain only int or float / []")

    print("--- taille a zero ---")
    print(give_bmi([1.8, 0], [70, 60]))
    print("expected: Error: height can't be negative or equal to zero / []")

    print("--- pas une liste ---")
    print(give_bmi("abc", [70]))
    print("expected: Error: height must be a list / []")

    print("--- apply_limit : bmi invalide ---")
    print(apply_limit([22.5, "x"], 26))
    print("expected: Error: bmi must contain only int or float / []")

    print("--- apply_limit : limit invalide ---")
    print(apply_limit([22.5, 29.0], "26"))
    print("expected: Error: limit must be an int / []")

    print("--- apply_limit : limit float ---")
    print(apply_limit([22.5, 29.0], 26.5))
    print("expected: Error: limit must be an int / []")


if __name__ == "__main__":
    main()
