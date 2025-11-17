def test_starting_values(favorites):
    assert favorites.retrieve() == 12

def test_can_change_value(favorites):
    # Arrange
    new_number = 48

    # Act
    favorites.store(new_number)

    # Assert
    assert favorites.retrieve() == new_number

def test_can_add_people(favorites):
    # Arrange
    a_person = "Alice"
    a_favorite_number = 24

    # Act
    favorites.add_person(a_person, a_favorite_number)

    # Assert
    assert favorites.list_of_people(0) == (a_favorite_number, a_person)