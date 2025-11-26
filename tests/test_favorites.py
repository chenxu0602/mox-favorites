
def test_start_values(favorites_contract):
    assert favorites_contract.retrieve() == 7

def test_can_change_values(favorites_contract):
    favorites_contract.store(42)
    assert favorites_contract.retrieve() == 42

def test_can_add_person(favorites_contract):
    new_person = 'Becca'
    favorite_num = 16
    favorites_contract.add_person(new_person, favorite_num)
    assert favorites_contract.list_of_people(0) == (favorite_num, new_person)