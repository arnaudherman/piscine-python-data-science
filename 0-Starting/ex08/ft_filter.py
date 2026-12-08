def ft_filter(function, iterable):
    """Return an iterator yielding those items of iterable for which
function(item) is true.  If function is None, return the items that
are true."""
    if function is None:  # none c'est pas une fonction, donc if item
        for item in iterable:  # parcourt chaque élément
            if item:  # garde les éléments "vrais" (pas 0, "", None)
                yield item  # donne l'élément, puis PAUSE
    else:
        for item in iterable:
            if function(item):  # appelle le test sur l'élément
                yield item


def main():
    """Teste ft_filter sur l'exemple du sujet."""
    print(list(ft_filter(lambda x: x % 2 == 0, range(10))))


if __name__ == "__main__":
    main()
