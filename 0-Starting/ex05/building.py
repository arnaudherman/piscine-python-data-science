import sys
import string


def count_chars(text):
    """Compter le nombre de char et affiche leur type"""
    up = 0
    low = 0
    space = 0
    numb = 0
    punct = 0

    for x in text:
        if x.isupper():
            up += 1
        elif x.islower():
            low += 1
        elif x.isspace():
            space += 1
        elif x.isdigit():
            numb += 1
        elif x in string.punctuation:
            punct += 1

    print(f"The text contains {len(text)} characters:")
    print(f"{up} upper letters")
    print(f"{low} lower letters")
    print(f"{punct} punctuation marks")
    print(f"{space} spaces")
    print(f"{numb} digits")


def main():
    """Récupère le texte (argument ou saisie) et le compte."""
    try:
        argc = len(sys.argv)
        assert argc <= 2, "more than one argument is provided"
        if argc == 2 and sys.argv[1] != "":
            text = sys.argv[1]
        else:
            print("What is the text to count?")
            text = sys.stdin.readline()  # Pour l'entrée de l'user
        count_chars(text)
    except AssertionError as error:
        print(f"AssertionError: {error}")
    except KeyboardInterrupt:  # Si je veux sortir
        print()


if __name__ == "__main__":
    main()
