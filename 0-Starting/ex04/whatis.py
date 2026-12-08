import sys

try:
    argc = len(sys.argv)
    assert argc <= 2, "more than one argument is provided"
    if argc == 2:
        assert sys.argv[1].removeprefix("-").isdecimal(), "argument is not an integer"
        number = int(sys.argv[1])
        if number % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
except AssertionError as error:
    print(f"AssertionError: {error}")