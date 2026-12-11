from random import randint

from ..service_data.pages_content import initial_users


def define_userid_by_email(list_of_users: list, required_email: str):
    for user in list_of_users:
        if user["Email"] == required_email:
            return user["UserID"]
    return f"User with email {required_email} is not found"


def get_random_email(list_of_users: list):
    random_value = randint(len(initial_users), len(list_of_users) - 1)
    return list_of_users[random_value]["Email"]
