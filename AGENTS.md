# Agents Context

This repository contains a compact Python CLI game. The game asks the player simple addition problems and fetches a Chuck Norris joke from the public Chuck Norris Jokes API when the player answers correctly. The sections below document the concrete agents, function contracts (derived from `src/main.py` and `src/api.py`), error modes, and developer run instructions.

## Project layout (files used)

- `src/main.py` — CLI entrypoint. Implements the game loop and input validation.
- `src/api.py` — `ChuckNorrisAPI` class wrapping the external jokes API.
- `requirements.txt` — runtime dependency: `requests`.

## Agents (concrete)

1. Player (human)
    - Role: provide numeric answers via stdin.
    - Contract: input is string lines convertible to int; special commands 'q', 'quit', or 'exit' end the session.

2. CLI Runner
    - Role: runs `src.main` as a script. Handles print/output and input prompts.

3. ChuckNorrisAPI (external HTTP)
    - Role: returns a random joke JSON from `https://api.chucknorris.io/jokes/random`.
    - Contract: GET request, optional `category` query param, returns JSON with a `value` field containing the joke string.

4. Automated Assistant (developer tooling)
    - Role: modify code, add tests, and run linters/tests.

## Function contracts (derived from code)

- src.api.ChuckNorrisAPI
   - class ChuckNorrisAPI(session: Optional[requests.Session] = None)
   - get_random_joke(category: Optional[str] = None) -> str
      - Success: returns the joke text from `response.json()["value"]`.
      - Errors: raises `requests.RequestException` on network/HTTP errors. May raise `KeyError` if the response JSON does not contain `value`.

- src.main
   - generate_problem(max_value: int = 20) -> (int, int)
      - Returns two integers to add, chosen uniformly from 0..max_value.

   - prompt_integer(prompt: str) -> int
      - Repeatedly prompts `input()` until the user supplies a valid integer or a quit command. On quit commands it raises `KeyboardInterrupt` so the main loop can exit gracefully.

   - main() -> None
      - Orchestrates the game loop: generate a problem, prompt for an answer, compare to correct value.
      - On correct answer: calls `ChuckNorrisAPI.get_random_joke()` and prints the returned joke.
      - On incorrect answer: prints the correct value and continues.
      - On KeyboardInterrupt (user quits): prints goodbye and exits.

## Data shapes and examples

- Joke response (partial):

```json
{
   "categories": [],
   "id": "abc123",
   "url": "https://api.chucknorris.io/jokes/abc123",
   "value": "Chuck Norris can divide by zero."
}
```

The game only uses the `value` string.

## Error handling and edge cases (what the code does)

- Network failures: `ChuckNorrisAPI.get_random_joke()` calls `resp.raise_for_status()` and will propagate `requests` exceptions; `src.main` catches generic exceptions around the API call and prints a friendly message before continuing.
- Invalid user input: `prompt_integer()` loops until a valid integer is entered or the user issues a quit command.
- Quit flow: entering `q`, `quit`, or `exit` raises `KeyboardInterrupt` which is handled in `main()` to exit cleanly.

## How to run (developer / player)

1. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate; pip install -r requirements.txt
```

2. Run the game from the project root:

```powershell
python -m src.main
```

Answer the addition problems shown. On a correct answer, the game will fetch and display a Chuck Norris joke.

## Notes for contributors

- Tests: when adding tests for `ChuckNorrisAPI`, mock network calls (for example, with `requests-mock` or `unittest.mock`). For `src.main`, consider extracting IO functions to make the loop easier to unit test.
- CLI features: you can add flags for difficulty (max_value), number of questions, or a score counter.

---

Updated on: 2025-10-19 (from `src/main.py` and `src/api.py`)
