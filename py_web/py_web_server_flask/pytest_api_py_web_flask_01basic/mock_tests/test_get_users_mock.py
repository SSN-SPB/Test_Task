from unittest.mock import patch


def test_get_users_returns_mocked_database_data(
    flask_test_client,
):

    mocked_users = [
        {
            "UserID": 1,
            "FirstName": "John",
            "LastName": "Smith",
            "Email": "john@test.com",
            "City": "Malaga",
        },
        {
            "UserID": 2,
            "FirstName": "Jane",
            "LastName": "Brown",
            "Email": "jane@test.com",
            "City": "Madrid",
        },
    ]

    with patch(
        "app.routes.get_all_users",
        return_value=mocked_users,
    ) as mock_get_users:

        response = flask_test_client.get("/api/users")

    assert response.status_code == 200

    assert response.json == mocked_users

    mock_get_users.assert_called_once_with()