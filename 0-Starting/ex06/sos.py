import sys


def to_morse(text):
    """Traduit un texte en morse et l'affiche."""
    NESTED_MORSE = {
        " ": "/ ",
        "A": ".- ",
        "B": "-... ",
        "C": "-.-. ",
        "D": "-.. ",
        "E": ". ",
        "F": "..-. ",
        "G": "--. ",
        "H": ".... ",
        "I": ".. ",
        "J": ".--- ",
        "K": "-.- ",
        "L": ".-.. ",
        "M": "-- ",
        "N": "-. ",
        "O": "--- ",
        "P": ".--. ",
        "Q": "--.- ",
        "R": ".-. ",
        "S": "... ",
        "T": "- ",
        "U": "..- ",
        "V": "...- ",
        "W": ".-- ",
        "X": "-..- ",
        "Y": "-.-- ",
        "Z": "--.. ",
        "0": "----- ",
        "1": ".---- ",
        "2": "..--- ",
        "3": "...-- ",
        "4": "....- ",
        "5": "..... ",
        "6": "-.... ",
        "7": "--... ",
        "8": "---.. ",
        "9": "----. ",
    }
    text = text.upper()
    for c in text:
        assert c in NESTED_MORSE, "the arguments are bad"
    result = ""
    for c in text:
        result += NESTED_MORSE[c]
    print(result.rstrip())


def main():
    """Récupère le texte en argument et le traduit en morse."""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        to_morse(sys.argv[1])
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
