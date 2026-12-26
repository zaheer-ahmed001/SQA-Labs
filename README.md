# SQA Automation Labs

Selenium WebDriver scripts in Python, written for the Software Quality Engineering lab.

| | |
| --- | --- |
| **Course** | Software Quality Engineering |
| **Student** | Zaheer Ahmed Khan |
| **Registration No.** | CSC-23F-005 |
| **Program** | BSCS, 7th Semester |
| **Section** | CS7A |
| **Lab Instructor** | Hassan Raza |

## Contents

| Lab | Topic | Scripts |
| --- | --- | :---: |
| [Lab 4](#lab-4-javascript-alerts) | JavaScript Alerts | 3 |
| [Lab 5](#lab-5-waits-and-screenshots) | Waits and Screenshots | 2 |
| [Lab 6](#lab-6-screenshot-methods) | Screenshot Methods | 3 |
| [Lab 7](#lab-7-browser-navigation) | Browser Navigation | 6 |
| [Lab 8](#lab-8-element-locators) | Element Locators | 6 |
| [Lab 9](#lab-9-form-elements) | Form Elements | 6 |

**Tools:** Python, Selenium WebDriver, `unittest`, Google Chrome

## Lab 4: JavaScript Alerts

Handling the three JavaScript dialog types on DemoQA using explicit waits.

| Script | What it does |
| --- | --- |
| [Example-1.py](Automation%20Labs/Lab%204/Example-1.py) | Reads and accepts a simple alert |
| [Example-2.py](Automation%20Labs/Lab%204/Example-2.py) | Dismisses a confirm dialog and checks the result on the page |
| [Example-3.py](Automation%20Labs/Lab%204/Example-3.py) | Types into a prompt dialog, accepts it and reads the response |

Report: [Results.pdf](Automation%20Labs/Lab%204/Results.pdf)

## Lab 5: Waits and Screenshots

Waiting for delayed elements and pages, and capturing evidence.

| Script | What it does |
| --- | --- |
| [Example-1.py](Automation%20Labs/Lab%205/Example-1.py) | Uses an implicit wait to find a button that is enabled after a delay |
| [Example-2.py](Automation%20Labs/Lab%205/Example-2.py) | Captures three websites and the python.org header, then runs a `unittest` case that saves a timestamped screenshot on failure |

Report: [Results.pdf](Automation%20Labs/Lab%205/Results.pdf)

## Lab 6: Screenshot Methods

Different ways to capture the browser and handle failures.

| Script | What it does |
| --- | --- |
| [Example-1.py](Automation%20Labs/Lab%206/Example-1.py) | Saves a full browser screenshot and reads it as Base64 and PNG bytes |
| [Example-2.py](Automation%20Labs/Lab%206/Example-2.py) | Captures a single element (the Google logo) |
| [Example-3.py](Automation%20Labs/Lab%206/Example-3.py) | Saves a screenshot when a `unittest` assertion fails |

Report: [Results.pdf](Automation%20Labs/Lab%206/Results.pdf)

## Lab 7: Browser Navigation

Opening pages, moving through history and reading titles and URLs.

| Script | What it does |
| --- | --- |
| [Example-1.py](Automation%20Labs/Lab%207/Example-1.py) | Visits Google and Wikipedia, then uses back, forward and refresh |
| [Example-2.py](Automation%20Labs/Lab%207/Example-2.py) | Prints the current URL and title of python.org |
| [Example-3.py](Automation%20Labs/Lab%207/Example-3.py) | Moves through the history of the Jenkins, Terraform and Ansible sites |
| [Example-4.py](Automation%20Labs/Lab%207/Example-4.py) | Goes back twice and forward once across three sites |
| [Example-5.py](Automation%20Labs/Lab%207/Example-5.py) | Compares the Kubernetes page title before and after a refresh |
| [Example-6.py](Automation%20Labs/Lab%207/Example-6.py) | Uses back, forward and refresh on the Jenkins and Flask sites |

Report: [Results.pdf](Automation%20Labs/Lab%207/Results.pdf)

## Lab 8: Element Locators

Finding elements with different locator strategies.

| Script | What it does |
| --- | --- |
| [Example-1.py](Automation%20Labs/Lab%208/Example-1.py) | Locates elements by ID, tag name and CSS selector |
| [Example-2.py](Automation%20Labs/Lab%208/Example-2.py) | Uses XPath with attributes, `text()`, `contains()` and parent-child paths |
| [Example-3.py](Automation%20Labs/Lab%208/Example-3.py) | Counts all links on the Wikipedia home page |
| [Example-4.py](Automation%20Labs/Lab%208/Example-4.py) | Finds one field by ID, name, CSS selector and XPath |
| [Example-5.py](Automation%20Labs/Lab%208/Example-5.py) | Lists the IDs of all text inputs on a form |
| [Example-6.py](Automation%20Labs/Lab%208/Example-6.py) | Reads a specific table cell using XPath |

Report: [Results.pdf](Automation%20Labs/Lab%208/Results.pdf)

## Lab 9: Form Elements

Automating text fields, checkboxes, radio buttons and dropdowns.

| Script | What it does |
| --- | --- |
| [Example-1.py](Automation%20Labs/Lab%209/Example-1.py) | Types, clears and submits a Google search |
| [Example-2.py](Automation%20Labs/Lab%209/Example-2.py) | Selects a checkbox and a radio button and checks their state |
| [Example-3.py](Automation%20Labs/Lab%209/Example-3.py) | Fills text fields on the practice form and verifies the values |
| [Example-4.py](Automation%20Labs/Lab%209/Example-4.py) | Toggles a checkbox twice and confirms it returns to its original state |
| [Example-5.py](Automation%20Labs/Lab%209/Example-5.py) | Confirms that only one radio button can be selected at a time |
| [Example-6.py](Automation%20Labs/Lab%209/Example-6.py) | Selects dropdown options by visible text, index and value |

Report: [Results.pdf](Automation%20Labs/Lab%209/Results.pdf)

## Structure

```text
Automation Labs/
└── Lab N/
    ├── Example-1.py
    ├── ...
    ├── Results.pdf
    └── screenshots/      (Labs 5 and 6)
```

## Setup

Requirements: Python 3, Google Chrome and an internet connection.

```bash
git clone https://github.com/zaheer-ahmed001/SQA-Labs.git
cd SQA-Labs
python -m pip install selenium
```

Some scripts in Labs 4, 5 and 6 use fixed Windows paths. Update them if your installation differs:

- Chrome: `C:\Program Files\Google\Chrome\Application\chrome.exe`
- ChromeDriver: `C:\drivers\chromedriver.exe`

## Running a script

Go into the lab folder first, so that relative screenshot files are saved there. The quotes are needed because the folder names contain spaces.

```bash
cd "Automation Labs/Lab 4"
python Example-1.py
```

## Notes

- The scripts use live websites, so a page change can break a locator. The `hplogo` ID in Lab 6, Example 2 is one to check.
- Lab 5, Example 2 includes a test that **fails on purpose** to show that the failure screenshot works.
- Lab 5, Example 2 saves images to a `screenshots/` folder beside the script. Lab 6 scripts save to the current folder.
