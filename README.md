
# Addition + Chuck Norris Joke CLI Game

[![Tests](https://github.com/taylor-djohn/is4010-project-midterm/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/taylor-djohn/is4010-project-midterm/actions/workflows/tests.yml)

[![Tests](https://img.shields.io/badge/tests-passing-brightgreen)](./test/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

A simple and fun command-line game: answer randomly generated addition problems, and if you answer correctly, you'll receive a Chuck Norris joke fetched from the public [Chuck Norris Jokes API](https://api.chucknorris.io/).

---

## Features

- Presents random addition problems in the terminal.
- Fetches and displays a Chuck Norris joke for every correct answer.
- Supports CLI options for difficulty, number of rounds, joke category, offline mode, and reproducible randomness.
- Clean architecture with testable API integration and robust error handling.

---

## Installation

1. **Clone the repository:**
	```powershell
	git clone https://github.com/taylor-djohn/is4010-project-midterm.git
	cd is4010-project-midterm
	```

2. **Create a virtual environment and install dependencies:**
	```powershell
	python -m venv .venv
	.\.venv\Scripts\Activate
	pip install -r requirements.txt
	```

---


## 🚀 Quick Start: [Run Locally](#run-locally)

---

## Usage


### Run Locally

From the project root, run:

```powershell
python -m src.main
```

### CLI Options

- `--max <int>`: Maximum value for generated addends (default: 20)
- `--rounds <int>`: Number of rounds to play (default: infinite until you quit)
- `--category <str>`: Optional joke category for the API
- `--no-api`: Play without fetching jokes (offline/testing mode)
- `--seed <int>`: Seed the random number generator for reproducible problems

#### Examples

Play 5 rounds with addends up to 50:
```powershell
python -m src.main --max 50 --rounds 5
```

Play offline (no API calls):
```powershell
python -m src.main --no-api --rounds 3
```

---

## Testing

Tests are written with `pytest` and use `unittest.mock` to avoid real API calls.

To run all tests:
```powershell
pytest
```

---

## Agents and Architecture

See [AGENTS.md](./AGENTS.md) for a detailed description of the system's agents, contracts, and data flows.

---

## License

This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.

---

## Acknowledgments

- [Chuck Norris Jokes API](https://api.chucknorris.io/)
- Python community and open source contributors
# is4010-project-midterm
Midterm for IS4010
