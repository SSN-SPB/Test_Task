# Schema of project

project/<br>
│<br>
├── features/<br>
│   ├── string_function.feature<br>
│   ├── environment.py # organize import from arithmetic_functions.py <br>
│   └── steps/<br>
│       └── string_function_steps.py<br>
├── string_functions.py # function to test <br>
<br>
# Install library
pip install behave <br>
<br>
# Run test<br>
in root of project run command:<br>
<br>
1. behave <br>
2. behave  --format plain  => Separate block for each test like <br>  Given <br>    Then ..<br>
2.1. behave --format plain --no-capture => --no-capture displays your print() output immediately instead of capturing it.
3. behave  --format pretty  => nice format <br>
4. behave  -v  => with Traceback of failed tests<br>
5. behave  --junit  => output to xml at report/*.xml <br>
<br>

## Other formatters
To see all possible options use: 
```
behave --format help
```
| Formatter | Purpose |
|---|---|
| `pretty` | Colourful Gherkin-style output |
| `plain` | Simple, readable output |
| `progress` | Progress per scenario |
| `progress2` | Progress per step |
| `progress3` | Detailed step-level progress |
| `json.pretty` | Structured JSON report |