# Пример заглушки класса PetFriends для тестов
class PetFriends:
    def get_api_key(self, email, password):
        return 200, {"key": "valid_key"}

    def create_pet_simple(self, auth_key, name, animal_type, age):
        return 200, {"name": name}

    def delete_pet(self, auth_key, pet_id):
        return 404, {}

    def get_list_of_pets(self, auth_key, filter=''):
        return 200, {"pets": []}
