from assignment8 import verify_words, sum_scores


def test_dodona_wors_1():
    letters = [('a', 2, 1), ('x', 1, 4), ('c', 3, -2), ('b', 1, 0),
               ('r', 1, 3), ('n', 2, 15), ('s', 1, -10), ('e', 1, 3)]
    words = ['banners', 'cannas', 'brains', 'beer', 'scanner',
             'scarce', 'races', 'sacra', 'axe', 'bear',
             'bearer', 'bears', 'scar', 'scarcer']
    result = [('banners', -49), ('cannas', 70), ('brains', None),
              ('beer', None), ('scanner', 52), ('scarce', -32), ('races', -54),
              ('sacra', -8), ('axe', 2), ('bear', -10), ('bearer', None),
              ('bears', -50), ('scar', -5), ('scarcer', None)]
    assert verify_words(letters, words) == result


def test_dodona_words_2():
    letters = [('a', 3, 23), ('e', 3, 45), ('o', 2, 61), ('s', 2, 18),
               ('n', 3, 100), ('r', 2, 15)]
    words = ['reasoners', 'nonsense', 'erasers', 'serener', 'a', 'b', 'c',
             'aa', 'aaa', 'aaaa']
    result = [('reasoners', 156), ('nonsense', -16), ('erasers', 346),
              ('serener', 280), ('a', 0), ('b', None), ('c', None), ('aa', 23),
              ('aaa', 92), ('aaaa', None)]
    assert verify_words(letters, words) == result


def test_one_letter():
    letters = [('a', 5, 1)]
    words = ['a', 'aa', 'aaa', 'aaaaaaaa', 'test', 'word']
    result = [('a', 0), ('aa', 1), ('aaa', 4), ('aaaaaaaa', None),
              ('test', None), ('word', None)]
    assert verify_words(letters, words) == result


def test_simple():
    letters = [('a', 5, 1), ('b', 5, 5), ('n', 5, 8)]
    words = ['banana', 'ban', 'nanna', 'abba', 'baba', 'anna', 'nana']
    result = [('banana', 58), ('ban', 15), ('nanna', 21), ('abba', 14),
              ('baba', 18), ('anna', 23), ('nana', 30)]
    assert verify_words(letters, words) == result


def test_negative_scores():
    letters = [('a', 5, -10), ('b', 5, -5), ('n', 5, -3)]
    words = ['banana', 'ban', 'nanna', 'abba', 'baba', 'anna', 'nana']
    result = [('banana', 36), ('ban', 4), ('nanna', -56), ('abba', -5),
              ('baba', 0), ('anna', 1), ('nana', 8)]
    assert verify_words(letters, words) == result


def test_dodona_sum_1():
    result = [('banners', -49), ('cannas', 70), ('brains', None),
              ('beer',  None), ('scanner', 52), ('scarc', -32), ('races', -54),
              ('sacra', -8), ('axe', 2), ('bear', -10), ('bearer', None),
              ('bears', -50), ('scar', -5), ('scarce', -32), ('scarcer', None)]
    assert sum_scores(result) == -116


def test_dodona_sum_2():
    result = [('reasoners', 156), ('nonsense', -16), ('erasers', 346),
              ('serener', 280), ('a', 0), ('b', None), ('c', None), ('aa', 23),
              ('aaa', 92), ('aaaa', None)]
    assert sum_scores(result) == 881


def test_sum_one_letter():
    result = [('a', 0), ('aa', 1), ('aaa', 4), ('aaaaaaaa', None),
              ('test', None), ('word', None)]
    assert sum_scores(result) == 5


def test_sum_simple():
    result = [('banana', 58), ('ban', 15), ('nanna', 21), ('abba', 14),
              ('baba', 18), ('anna', 23), ('nana', 30)]
    assert sum_scores(result) == 179


def test_sum_negative():
    result = [('banana', 36), ('ban', 4), ('nanna', -56), ('abba', -5),
              ('baba', 0), ('anna', 1), ('nana', 8)]
    assert sum_scores(result) == -12
