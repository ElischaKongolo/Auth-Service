# Troubleshooting: Python not found

Your terminal output says **“Python was not found”**. That means either Python isn’t installed, or the `python`/`py` launcher isn’t on PATH.

## Option A — Quick install (recommended)
1. Install **Python 3.x** from https://www.python.org/downloads/windows/
2. During installation, ensure **“Add Python to PATH”** is checked.
3. Restart VSCode (sometimes needed).

## Option B — Use the Windows Python launcher (`py`)
On many Windows setups, `py` exists even when `python` isn’t in PATH.

Try:
```bat
py --version
py -m pip --version
```

If that works, run pytest with:
```bat
py -m pytest -q
```

## Create an isolated venv and run tests (works once Python is available)
From this project folder (`auth-service`), run:
```bat
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest -q
```

## Verify the command names
Run:
```bat
where python
where py
```
If `where python` returns nothing, use `py` instead.

## If VSCode still can’t run Python
- Check VSCode: **Command Palette → “Python: Select Interpreter”**
- Select the interpreter inside `.venv\Scripts\python.exe`

## Expected result
`pytest -q` should run the provided `test_auth.py` tests and return success.

