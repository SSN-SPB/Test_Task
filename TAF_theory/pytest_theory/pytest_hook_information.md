# Pytest Hooks: What They Are and How to Use Them

## 1. What are pytest hooks?

Pytest hooks are extension points that let you customize pytest's behavior during different stages of a test run.

They are useful when you need to change or observe framework-level behavior, for example:

- Add custom command-line options.
- Register markers or configure the test environment.
- Modify the collected test list.
- Add logging or reporting around test execution.
- Collect additional information when a test passes or fails.
- Customize the final terminal summary.

Hooks are usually implemented in a `conftest.py` file or in a pytest plugin. Their names and signatures are defined by pytest, so **a hook must use the exact predefined name and signature** to be recognized.

## 2. Hooks vs fixtures

| Feature | Hooks | Fixtures |
|---|---|---|
| Main purpose | Customize pytest's lifecycle and behavior | Prepare resources and data for tests |
| Typical scope | Collection, configuration, execution, reporting | Function, class, module, package, or session |
| How they are used | Pytest calls a hook at a specific lifecycle point | Tests request fixtures by name |
| Examples | Add CLI options, change collection, customize reports | Browser, API client, auth token, test data |
| Best suited for | Framework-wide behavior and extensions | Reusable setup, dependencies, and cleanup |

**Rule of thumb:** use a fixture when a test needs a resource or setup; use a hook when you need to customize what pytest does around the test run.

## 3. Pytest lifecycle and common hooks

| Hook | When it is called / what it does |
|---|---|
| `pytest_addoption` | Adds custom command-line options and configuration settings |
| `pytest_configure` | Configures pytest after options are parsed; often used to register markers |
| `pytest_unconfigure` | Performs cleanup when pytest is shutting down |
| `pytest_sessionstart` | Runs after the session is created and before collection |
| `pytest_sessionfinish` | Runs at the end of the test session |
| `pytest_collection` | Allows a plugin to customize or replace the collection process; a low-level hook |
| `pytest_collection_modifyitems` | Modifies the collected test items, for example to reorder or filter them |
| `pytest_runtest_setup` | Runs before the setup phase of an individual test |
| `pytest_runtest_call` | Runs around the test function call; a lower-level execution hook |
| `pytest_runtest_teardown` | Runs during the teardown phase of an individual test |
| `pytest_runtest_makereport` | Creates the report for a test's setup, call, or teardown phase |
| `pytest_runtest_logreport` | Receives a report after a test phase has completed |
| `pytest_terminal_summary` | Customizes or adds information to the terminal summary |

Some hooks are lower-level and are rarely needed in a typical test automation framework. Start with the hooks that solve a concrete framework requirement.

## 4. Short code examples

### 4.1 Add a command-line option — `pytest_addoption`

This example adds a `--target-env` option so a test run can choose an environment.

```python
# conftest.py
def pytest_addoption(parser):
    parser.addoption(
        "--target-env",
        action="store",
        default="test",
        help="Target environment: test, staging, or prod",
    )


import pytest

@pytest.fixture
def target_env(request):
    return request.config.getoption("--target-env")
```

Run it with:

```bash
pytest --target-env=staging
```

The hook defines the option; the fixture makes its value conveniently available to tests.

### 4.2 Register a custom marker — `pytest_configure`

```python
# conftest.py
def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "critical: marks tests covering critical business functionality",
    )
```

Then mark tests:

```python
@pytest.mark.critical
def test_payment_is_processed():
    ...
```

You can run only these tests with:

```bash
pytest -m critical
```

### 4.3 Modify collected tests — `pytest_collection_modifyitems`

This example adds a marker to tests selected for a particular run. Collection hooks can also be used to reorder or deselect items, but avoid surprising changes to the test set.

```python
# conftest.py
def pytest_collection_modifyitems(config, items):
    for item in items:
        if "critical" in item.keywords:
            item.add_marker("regression")
```

### 4.4 Log test execution phases — `pytest_runtest_setup`

```python
# conftest.py
def pytest_runtest_setup(item):
    print(f"Starting setup for: {item.nodeid}")
```

This is useful for understanding execution flow, although a configured logger is usually preferable to `print()` in a real framework.

### 4.5 Inspect the test result — `pytest_runtest_makereport`

This hook is commonly implemented as a hook wrapper. It lets you inspect the report after pytest has generated it.

```python
# conftest.py
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        print(f"Test failed: {item.nodeid}")
```

The report contains information such as the test phase (`setup`, `call`, or `teardown`) and its outcome. This can be used to trigger additional failure diagnostics or integrate with custom reporting.

### 4.6 Add information to the final summary — `pytest_terminal_summary`

```python
# conftest.py
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    terminalreporter.write_line(
        f"Custom summary: exit status = {exitstatus}"
    )
```

This hook can add framework-specific information to pytest's final terminal output.

### 4.7 Session start and finish — `pytest_sessionstart` / `pytest_sessionfinish`

```python
# conftest.py
def pytest_sessionstart(session):
    print("Test session started")


def pytest_sessionfinish(session, exitstatus):
    print(f"Test session finished; exit status: {exitstatus}")
```

Use these hooks for session-level actions or diagnostics. If you are managing test resources, fixtures and their teardown are often a better fit.

## 5. How hooks could enhance a QA automation framework

For a Python + pytest TAF, hooks can help with framework-wide behavior without putting the same logic into every test.

| Requirement | Possible solution |
|---|---|
| Select environment from CLI | `pytest_addoption` + a fixture that reads the option |
| Register project-specific markers | `pytest_configure` |
| Apply a marker or adjust selected tests | `pytest_collection_modifyitems` |
| Add diagnostics when a test fails | `pytest_runtest_makereport` |
| Add custom run information to the final report | `pytest_terminal_summary` |
| Track session-level start/end events | `pytest_sessionstart` / `pytest_sessionfinish` |

### Practical suggestions for your TAF

1. **Environment selection:** add a CLI option such as `--target-env`, and keep actual environment configuration in a fixture or configuration module.
2. **Marker management:** register markers such as `smoke`, `regression`, `api`, and `ui` in one place. Use them to select test suites in CI.
3. **Failure diagnostics:** use `pytest_runtest_makereport` to detect a failed test phase and attach relevant diagnostics. For Playwright UI tests, this could include a screenshot or page/trace information, provided the browser/page fixture is still available and the implementation handles teardown failures safely.
4. **Custom reporting:** use `pytest_terminal_summary` for concise run-level information, such as selected environment or a framework-specific count. Keep detailed test results in Allure or another dedicated report.
5. **Keep responsibilities separated:** hooks should coordinate pytest behavior; fixtures should create and manage browser/API clients, authentication, test data, and cleanup.

Do not add hooks just because they exist. Prefer the simplest pytest mechanism that solves the requirement, and keep hook code small and well documented.

## 6. Suggested implementation order

| Step | Enhancement | Why start here? |
|---|---|---|
| 1 | Register custom markers with `pytest_configure` | Simple, central configuration |
| 2 | Add environment CLI option with `pytest_addoption` | Makes local and CI runs configurable |
| 3 | Add failure diagnostics with `pytest_runtest_makereport` | Helps investigation and improves report quality |
| 4 | Add a concise terminal summary if needed | Useful once the framework has run-level metadata |

## 7. Official documentation

- [Pytest: Writing hook functions](https://docs.pytest.org/en/stable/how-to/writing_hook_functions.html)
- [Pytest: Hook reference](https://docs.pytest.org/en/stable/reference/reference.html#hooks)
- [Pytest: Plugins](https://docs.pytest.org/en/stable/how-to/plugins.html)
- [Pytest: Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
