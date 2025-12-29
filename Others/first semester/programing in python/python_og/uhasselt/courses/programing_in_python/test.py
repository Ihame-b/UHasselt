from assignment7 import check_brackets


def test_dodona_1():
    assert check_brackets('(5+6)-(25)((6*6))(+)(((5)/(5)))') is True


def test_dodona_2():
    assert check_brackets('][') is False


def test_dodona_3():
    assert check_brackets('([999]}') is False


def test_dodona_4():
    assert check_brackets('a()b') is True


def test_open_only():
    assert check_brackets('({[[{[{[(') is False


def test_close_grades():
    assert check_brackets('}}}])]}]}]]}') is False


def test_balanced():
    assert check_brackets('{}[]{}()()[]{}') is True


def test_nested():
    assert check_brackets('{[{[({[()]})]}]}') is True


def test_with_text():
    assert check_brackets('(a)z{b}y[c]x[d]w(e)v{f}') is True


def test_nested_with_text():
    assert check_brackets('a[b(c{d(e(f)g)h}i)j]k') is True
