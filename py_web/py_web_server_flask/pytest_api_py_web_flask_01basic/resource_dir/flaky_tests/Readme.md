# Flaky test instruction

# Target of tests
Perform Flaky tests for REST API response for launched flask server from folder <br>
..\py_web_flask_01basic

# Precondition
Flask server should be started first. <br>
See ..\py_web_flask_01basic\Readme.md

## Library installation
### Repeating the tests
```commandline
pip install pytest-repeat
```
#### check by command
```
pytest -v --count=20 flaky_tests/test_flaky_server.py
or with log
pytest -v --log-cli-level=INFO --count=5 .\test_flaky_adding_users.py
```
### Install automatic retry by command
```
pip install pytest-rerunfailures
```
#### check by command
```
pytest -v --reruns 3 test_flaky_server.py
or with log
pytest -v --log-cli-level=INFO --reruns 3 .\test_flaky_adding_users.py
```

