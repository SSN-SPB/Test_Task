# Target of tests
Testing REST API response for launched flask server from folder <br>
..\py_web_flask_01basic

# Precondition
Flask server should be started first. <br>
See ..\py_web_flask_01basic\Readme.md

# Start tests
run command: 
```
pytest
or with logging
pytest --log-cli-level=DEBUG 
pytest --log-cli-level=INFO     # hides DEBUG
pytest --log-cli-level=WARNING  # hides DEBUG, INFO
pytest --log-cli-level=ERROR    # hides DEBUG, INFO, WARNING
# for headless=False, run as follow:
pytest --log-cli-level=INFO --headless=False
```
in the root directory

# Covered endpoints

The suite contains live API tests for the following endpoints:

- `GET /api/health` checks the `200` response, status, and service name.
- `GET /api/users` checks the `200` response and the returned list of users.

The Flask server must be running at `http://127.0.0.1:5000` before starting the tests.