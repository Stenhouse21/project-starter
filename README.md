# Project Starter

A small, well-organised starter repository you can copy for any new project. It comes with the pieces a good repository should have from day one: a clear README, a license, a contributing guide, issue and pull request templates, a sensible `.gitignore`, and a CI workflow that actually runs.

![CI](https://github.com/Stenhouse21/project-starter/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)

## Why use this starter?

- **Clear README** with the sections people actually look for: what it is, how to install it, how to run it.
- **MIT license** so others know what they are allowed to do with the code.
- **Contributing guide** that explains how to report bugs, suggest features and open pull requests.
- **Issue and PR templates** that keep reports tidy and easy to act on.
- **Continuous integration** on every push and pull request, so breakage is caught early.
- **Small working example** (`hello.py` plus tests) that gives CI something real to run.

## Getting started

Requirements: Python 3.11 or newer and Git.

```bash
git clone https://github.com/Stenhouse21/project-starter.git
cd project-starter
python3 hello.py
python3 -m unittest discover -s tests -v
```

## Usage

```python
from hello import greet

print(greet("Mason"))  # Hello, Mason!
```

## Project structure

```
project-starter/
├── .github/
│   ├── ISSUE_TEMPLATE/     # Bug report and feature request forms
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml    # Runs tests on every push and pull request
├── tests/
│   └── test_hello.py       # Unit tests for hello.py
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── hello.py                # Small working example
├── LICENSE
└── README.md
```

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first, then open an issue or a pull request.

## License

Released under the [MIT License](LICENSE).
