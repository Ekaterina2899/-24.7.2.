import pytest
from api import PetFriends

pf = PetFriends()

@pytest.fixture
def valid_auth_key():
    status, result = pf.get_api_key('valid_email@example.com', 'valid_password')
    assert status == 200
    return result

def test_get_api_key_valid():
    status, result = pf.get_api_key('valid_email@example.com', 'valid_password')
    assert status == 200
    assert 'key' in result

def test_get_api_key_invalid_password():
    status, _ = pf.get_api_key('valid_email@example.com', 'wrong_password')
    assert status == 403

def test_create_pet_simple_valid(valid_auth_key):
    status, result = pf.create_pet_simple(valid_auth_key, 'Buddy', 'dog', '4')
    assert status == 200
    assert result['name'] == 'Buddy'

def test_create_pet_simple_missing_name(valid_auth_key):
    status, _ = pf.create_pet_simple(valid_auth_key, '', 'dog', '4')
    assert status == 400 or status == 403

def test_create_pet_simple_invalid_auth_key():
    status, _ = pf.create_pet_simple({'key': 'invalid_key'}, 'Buddy', 'dog', '4')
    assert status == 403 or status == 401

def test_delete_pet_invalid_id(valid_auth_key):
    status, _ = pf.delete_pet(valid_auth_key, 'invalid_pet_id_12345')
    assert status == 404 or status == 400

def test_create_pet_simple_long_name(valid_auth_key):
    long_name = 'a' * 1000
    status, result = pf.create_pet_simple(valid_auth_key, long_name, 'cat', '2')
    assert status == 200 or status == 400

def test_get_list_of_pets_empty_filter(valid_auth_key):
    status, result = pf.get_list_of_pets(valid_auth_key, filter='unknownfilter')
    assert status == 200
    assert isinstance(result['pets'], list)

def test_create_pet_simple_missing_age(valid_auth_key):
    status, _ = pf.create_pet_simple(valid_auth_key, 'Buddy', 'dog', '')
    assert status == 400 or status == 403

def test_create_pet_simple_negative_age(valid_auth_key):
    status, _ = pf.create_pet_simple(valid_auth_key, 'Buddy', 'dog', '-5')
    assert status == 400 or status == 403
