# It is example of a pytest fixture that creates users for testing purposes.
# The fixture allows you to create users of different types
# (admin or ordinary user) and ensures that they
# are deleted after the test is completed.


import pytest

@pytest.fixture()
def user_factory():

    created_users = []

    def create_user(user_type="ordinary_user"):

        user_data = {
            "admin": {
                "city": "Malaga",
                "name": "Admin",
                "last_name": "Test",
                "email": "admin@test.com",
            },
            "ordinary_user": {
                "city": "Madrid",
                "name": "Ordinary",
                "last_name": "User",
                "email": "user@test.com",
            },
        }

        if user_type not in user_data:
            raise ValueError(f"Unknown user type: {user_type}")

        selected_user = user_data[user_type]

        response_code, response_message = adding_user(
            endpoint=ENDPOINT,
            user_city=selected_user["city"],
            user_email=selected_user["email"],
            first_name=selected_user["name"],
            last_name=selected_user["last_name"],
        )

        assert response_code == 201

        created_users.append(response_message["UserID"])

        return response_message

    yield create_user

    # Teardown: delete all users created by this fixture
    for user_id in created_users:
        deleting_user_by_id(ENDPOINT, user_id)