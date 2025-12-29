from Jeanbosco_Ishimwe_assignment5 import number_to_text


def test_dodona_1():
    assert number_to_text(10) == "Ten"


def test_dodona_2():
    assert number_to_text(0.23) == "23/100"


def test_dodona_3():
    assert number_to_text(112.43) == "One Hundred Twelve and 43/100"


def test_dodona_4():
    assert (
        number_to_text(999999)
        == "Nine Hundred Ninety Nine Thousand Nine Hundred Ninety Nine"
    )


def test_eight():
    assert number_to_text(8) == "Eight"


def test_fourteen():
    assert number_to_text(14) == "Fourteen"


def test_twentytwo():
    assert number_to_text(22.36) == "Twenty Two and 36/100"


def test_hundreds():
    assert number_to_text(365) == "Three Hundred Sixty Five"


def test_thousands():
    assert number_to_text(10020) == "Ten Thousand Twenty"


def test_hundred_thousands():
    assert (
        number_to_text(123456.78)
        == "One Hundred Twenty Three Thousand Four Hundred Fifty Six and 78/100"
    )
