# Pytest summary 

## Running Tests

To run the tests, use the following command:
```bash
pytest
```

You can also run tests for a specific page by navigating to the corresponding test folder and executing:
```bash
pytest .\tests\<page_name>\test_<page_name>_page.py
```

## Run in parallel

### Install library
```bash
python -m pip install pytest-xdist
```

### Run in parallel
```bash
pytest -n 2	      # Run using 2 worker processes
pytest -n 4	      # Run using 4 worker processes
pytest -n auto	  # Choose worker count automatically
pytest -n 0	      # Explicitly disable xdist
```

####Measure Powershell
```bash
Measure-Command { pytest }
Measure-Command { pytest -n 2 }
Measure-Command { pytest -n 4 }
Measure-Command { pytest -n 4 --dist loadscope }
```


## Allure Reporting

Test results are automatically saved to the `allure-results/` directory. To view the report:

1. **Install Allure CLI** (if not already installed):
   - **Windows (Scoop):** `scoop install allure`
   - **Windows (npm):** `npm install -g allure-commandline`
   - **macOS (Homebrew):** `brew install allure`
   - **Linux:** Download from [Allure releases](https://github.com/allure-framework/allure2/releases)

2. **Generate and open the report:**
   ```bash
   allure serve allure-results
   ```

   Or generate a static report:
   ```bash
   allure generate allure-results -o allure-report --clean
   allure open allure-report
   ```

The report includes:
- Test results grouped by **Feature** (Schulte Table) and **Story** (grid size)
- Human-readable test titles
- **Screenshots attached automatically on test failure**

## Python related codestyle checking

Feel free to contribute to this project by submitting issues or pull requests. 
Make sure to follow the coding standards:
   ```bash
   black .
   flake8 .
   isort .
   ```

and include tests for any new features or bug fixes.


## Good practice for Readme.md completion
## License

This project is licensed under the MIT License. See the LICENSE file for more details.

pip install -r requirements.txt
pytest
allure serve allure-results