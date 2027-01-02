import sys
from pathlib import Path

import pytest

SERVER_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "py_web_flask_01basic"
)
print(SERVER_DIR)
sys.path.insert(0, str(SERVER_DIR))

from app import create_app

@pytest.fixture
def flask_test_client():

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client
