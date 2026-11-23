from enum import Enum
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class UserType(Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    CUSTOMER = "customer"


def create_user(user: UserType):
    user_data = {
        "email": f"{user.value}@amplio.com",
        "user_type": {user.value},
        "password": f"{user.value}_password",
    }
    return user_data


user_one = create_user(UserType.ADMIN)
logger.info(user_one)
