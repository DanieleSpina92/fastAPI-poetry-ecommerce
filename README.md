# E-commerce with FastAPI and Poetry

## Requirements
- Python 3.x
- SQLite
- Poetry 2.x


### 1. Clone repository
```bash
git clone <repository-url>
cd module
```

### 2. Environment preparation
On Linux/macOS (non tested):
```bash
# Installation poetry (if not installed):
curl -sSL https://install.python-poetry.org | python3 -

# Verify poetry installation:
poetry --version

# Installing dependencies:
poetry install --no-root

# Activate venv:
source .venv/bin/activat
```

On Windows:
```bash
# Installation poetry (if not installed). Open powershell in administator mode:
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -

# Verify poetry installation:
poetry --version

# Installing dependencies:
poetry install --no-root

# Find the path of the venv:
poetry env info --path

# set variable VENV_PATH for open the path returned by the previous command:
set VENV_PATH=<path_returned_by_poetry_env_info>

# Activate venv
%VENV_PATH%\Scripts\activate.bat

```

### 3. Start FastAPI server
```bash
uvicorn app.main:app --reload
```
