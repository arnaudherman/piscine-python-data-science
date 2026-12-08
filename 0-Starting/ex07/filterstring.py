import sys


def keep_words(word_list, test):
    """Renvoie les mots de la liste pour lesquels test(word) est True."""
    return [word for word in word_list if test(word)]


def main():
    """Affiche les mots du texte plus longs que N."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        text = sys.argv[1]
        assert sys.argv[2].isdecimal(), "the arguments are bad"
        for char in text:
            assert char.isalnum() or char == " ", "the arguments are bad"
        n = int(sys.argv[2])
        word_list = text.split()  # split comme en c
        long_words = keep_words(word_list, lambda w: len(w) > n)
        print(long_words)
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
