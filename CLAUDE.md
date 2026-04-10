# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

**Run the app:**
```bash
python src/app.py
```
App runs at `http://127.0.0.1:5000`.

**Install dependencies:**
```bash
uv pip install -r requirements.txt
```

**Run tests:**
```bash
python -m unittest discover -s tests
```

**Run a single test:**
```bash
python -m unittest tests.test_app.AppTestCase.test_index
```

## Architecture

This is a minimal Flask app with no database — course data is stored as a plain Python list of `Course` objects in [src/models.py](src/models.py).

- [src/app.py](src/app.py) — Flask app entry point; registers URL routes pointing to view functions
- [src/views.py](src/views.py) — View functions (`index`, `course`) that render Jinja2 templates
- [src/models.py](src/models.py) — `Course` dataclass and the in-memory `courses` list
- [src/templates/](src/templates/) — Jinja2 templates; `layout.html` is the base template extended by `index.html` and `course.html`

The `course` view currently only passes `course_id` to the template; it does not look up course data from `models.py`. Wiring views to models is the main gap in the starter template.

Tests in [tests/test_app.py](tests/test_app.py) use Flask's built-in test client. The `src/` directory is manually added to `sys.path` at the top of the test file so imports resolve correctly.

## Add unit tests

- Whenever you add any changes add unit tests and run and make sure the test passes
