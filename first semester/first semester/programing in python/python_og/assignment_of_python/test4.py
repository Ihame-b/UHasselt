from assignment4 import elect


def test_dodona_1():
    assert (
        elect("A:1 B:6 C:5 D:4 E:7 F:3 G:10 H:2 I:9 J:8 K:11")
        == "Inhabitant D (id: 4) is the new Monarch"
    )


def test_dodona_2():
    assert elect("A:4 B:2 C:1 D:3 E:5") == "Inhabitant C (id: 1) is the new Monarch"


def test_dodona_3():
    assert (
        elect("A:Im_special:5:1")
        == "Inhabitant A:Im_special:5 (id: 1) is the new Monarch"
    )


def test_dodona_4():
    assert (
        elect(
            "abc:70 DEf:83 longer-name:20 g:68 e:50 f:67 DE:40 Ef:177\
                 xyz:130 x:179 xx:95 xxx:123 winner:100 name:134 john:89\
                 doe:205 jane:175 bob:303 Bob:33 BOB:725 last:51"
        )
        == "Inhabitant winner (id: 100) is the new Monarch"
    )


def test_one_round_inc():
    assert (
        elect("A:1 B:2 C:3 D:4 E:5 F:6 G:7 H:8 I:9")
        == "Inhabitant A (id: 1) is the new Monarch"
    )


def test_one_round_dec():
    assert (
        elect("A:9 B:8 C:7 D:6 E:5 F:4 G:3 H:2 I:1")
        == "Inhabitant I (id: 1) is the new Monarch"
    )


def test_two_rounds():
    assert (
        elect("Alan:10 Barbara:3 Carter:5 Daniel:4 Ethan:7")
        == "Inhabitant Daniel (id: 4) is the new Monarch"
    )


def test_three_rounds():
    assert (
        elect(
            "Albert:100 Brecht:9 Clara:500 Daisy:27\
                 Emma:150 Finn:6 Gabriel:55 Hank:8"
        )
        == "Inhabitant Hank (id: 8) is the new Monarch"
    )


def test_four_rounds():
    assert (
        elect(
            "Isabella:100 Jack:12 Klara:500 Laura:4 Marcel:150 Nathan:5 \
                 Oscar:55 Peter:3 Quinn:11 Richard:10 Sara:7 Thomas:15 Uriel:5\
                  Vance:68 Walter:6"
        )
        == "Inhabitant Walter (id: 6) is the new Monarch"
    )


def test_weird_names():
    assert (
        elect("A:1B:6C:5 D:4E:7F:3 G:10H:2I:9 J:8K:11L:6")
        == "Inhabitant J:8K:11L (id: 6) is the new Monarch"
    )
