## SCVGNN — Smart Contract Vulnerability Scanner (GNN-based)

SCVGNN is a Django web app for scanning Solidity smart contracts and generating an AI-assisted security report.
You can upload a `.sol` file or paste Solidity source code, then review detections with confidence/severity hints and keep a searchable scan history.

This project is meant to **speed up** review and triage, not replace manual auditing.

### What you can do

- **Scan Solidity contracts**: upload `.sol` or paste code.
- **Get detections**: vulnerability type, confidence %, severity label.
- **Review reports**: summary + detections table + details.
- **Track history**: searchable list of previous scans.
- **Use accounts**: login/register/logout.
- **Enjoy a modern UI**: Volt (Bootstrap 5) with an enhanced landing page and subtle animations.

### How it works (high level)

1. Solidity source is compiled to bytecode (via `py-solc-x`, version inferred from `pragma solidity`).
2. A control-flow graph is built from bytecode (`evm-cfg-builder`).
3. Opcode sequences are embedded (Word2Vec + pooling).
4. Graph Neural Network models run inference to produce detections.

### Screenshots

These images live in `docs/screenshots/` and are referenced directly below.

![Landing](docs/screenshots/index.png)
![Login](docs/screenshots/login.png)
![Scan](docs/screenshots/scan.png)
![History](docs/screenshots/history.png)

---

## Tech stack

- **Backend**: Django, Django REST Framework
- **Database**: MySQL (configured in `GNNProject/settings.py`)
- **ML/Graph**: PyTorch, PyTorch Geometric, gensim (Word2Vec), NLTK, `evm-cfg-builder`
- **UI**: Volt (Bootstrap 5), Font Awesome, Notyf, SweetAlert2

---

## Run locally (Windows / PowerShell)

### Prerequisites

- Python 3.10+ (project currently running with Python 3.11 is fine)
- MySQL running locally (or update DB settings)

### 1) Create & activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

### 2) Install Python dependencies

```powershell
pip install -r requirements.txt
```

> **Note (PyTorch Geometric on Windows)**  
> Depending on your Python/PyTorch versions, you may need PyG wheels from the official install guide:  
> `https://pytorch-geometric.readthedocs.io/`

### 3) Download NLTK tokenizer data

The scanner uses `nltk.word_tokenize`, which requires `punkt`:

```powershell
python -c "import nltk; nltk.download('punkt')"
```

### 4) Create the MySQL database

Default settings in `GNNProject/settings.py`:

- database: `gnn_db`
- user: `root`
- host: `127.0.0.1`
- port: `3306`

Create it:

```sql
CREATE DATABASE gnn_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

If your credentials differ, update them in `GNNProject/settings.py`.

### 5) Run migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 6) Start the dev server

```powershell
python manage.py runserver 127.0.0.1:8000
```

Open:

- `http://127.0.0.1:8000/` (landing)
- `http://127.0.0.1:8000/login/`
- `http://127.0.0.1:8000/scan`

---

## Deploy (Linux example)

This is a “production-ish” checklist you can adapt to your environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt')"

python manage.py migrate
python manage.py collectstatic --noinput

gunicorn GNNProject.wsgi:application --bind 0.0.0.0:8000 --workers 3
```

You’ll typically put **Nginx** in front of Gunicorn and set:

- `DEBUG=False`
- `ALLOWED_HOSTS` (no wildcard)
- a real secret key (not committed)

---

## Troubleshooting

- **I can’t scan / it says `punkt` is missing**: run `python -c "import nltk; nltk.download('punkt')"`
- **MySQL connection errors**: confirm MySQL is running and matches `GNNProject/settings.py`
- **PyTorch Geometric install fails on Windows**: follow the official PyG install guide (wheel versions matter)


