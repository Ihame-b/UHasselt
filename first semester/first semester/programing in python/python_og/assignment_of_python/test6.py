from assignment6 import top_student


def test_dodona_1():
    grades = [('Alice', 'Bio',1), ('Bob', 'NED',8), ('Bob', 'Bio',0),
              ('Alice', 'LO',7), ('Alice', 'NED',9), ('Bob', 'LO',10)]
    weights = [('Bio', 3), ('NED', 5), ('LO', 2)]
    assert top_student(grades, weights) == 'Alice'


def test_dodona_2():
    grades = [('Liam', 'lat',6), ('Liam', 'math',5), ('Violet', 'lat',7),
              ('Nora', 'math',5), ('Nora', 'lat',2), ('Violet', 'math',8)]
    weights = [('lat', 1), ('math', 4)]
    assert top_student(grades, weights) == 'Violet'


def test_same_weights():
    grades = [('Liam', 'lat',0), ('Liam', 'math',1), ('Liam', 'bio',2),
              ('Rose', 'lat',3), ('Rose', 'math',4), ('Rose', 'bio',5),
              ('Sean', 'lat',6), ('Sean', 'math',7), ('Sean', 'bio',8)]
    weights = [('lat', 2), ('math', 2), ('bio', 2)]
    assert top_student(grades, weights) == 'Sean'


def test_same_grades():
    grades = [('Liam', 'lat', 2), ('Liam', 'math', 2), ('Liam', 'bio', 2),
              ('Rose', 'lat', 6), ('Rose', 'math', 6), ('Rose', 'bio', 6),
              ('Sean', 'lat', 3), ('Sean', 'math', 3), ('Sean', 'bio', 3)]
    weights = [('lat', 1), ('math', 7), ('bio', 3)]
    assert top_student(grades, weights) == 'Rose'


def test_one_student():
    grades = [('Liam', 'lat',6), ('Liam', 'math',5), ('Liam', 'bio',7),
              ('Liam', 'eng',5), ('Liam', 'lit',2), ('Liam', 'spa',8)]
    weights = [('lat', 1), ('math', 2), ('bio', 3),
               ('eng', 4), ('lit', 5), ('spa', 6)]
    assert top_student(grades, weights) == 'Liam'


def test_one_course():
    grades = [('Liam', 'PIP', 6), ('Rose', 'PIP', 5), ('Alice', 'PIP', 7),
              ('Bob', 'PIP', 3), ('Peter', 'PIP', 2), ('Sam', 'PIP', 8)]
    weights = [('PIP', 1)]
    assert top_student(grades, weights) == 'Sam'


def test_one_student_one_course():
    grades = [('Bob', 'PIP', 3)]
    weights = [('PIP', 1)]
    assert top_student(grades, weights) == 'Bob'
