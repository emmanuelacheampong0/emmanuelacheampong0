# Contributing to Games Lab

Small, focused contributions are welcome: clearer instructions, a reproducible
bug report, a rule correction, or an accessibility improvement.

## Before making a change

1. Read the game README and play the version you want to change.
2. Search existing issues and pull requests for the same problem.
3. For a larger feature, describe the problem in an issue before implementing it.

## Development

Work from this directory. Python 3.10 or newer is required; the games have no
third-party dependencies. Browser editions open directly from `index.html`.

```bash
python -m unittest discover -s roshambo -p 'test_*.py'
python -m unittest discover -s neddle -p 'test_*.py'
python scripts/check_project.py
node --test scripts/browser_rules.test.cjs
```

Node.js 20 or newer is needed only for the JavaScript tests. It is not needed to
play the games. Run both Python and JavaScript checks when changing rules.

## Optional browser checks

The browser workflow exercises gameplay, replay, loss, keyboard shortcuts, and
phone/tablet/desktop widths. To run it locally:

```bash
python -m pip install playwright==1.62.0
python -m playwright install chromium
python scripts/browser_smoke.py
```

These packages are only development tools; players do not need them.

## Pull requests

- Explain the problem and the visible behavior after the change.
- Include a focused regression test for changes to game rules.
- Check mouse, keyboard, and narrow-screen behavior for browser changes.
- Keep the games usable without accounts, API keys, or network access.
- Preserve copyright notices and identify any third-party material you add.

The maintainer reviews contributions for correctness, clarity, and usefulness
to someone learning programming. Opening a pull request does not guarantee it
will be accepted. By contributing, you agree to license your contribution under
the project's MIT license.

Maintainer: [Emmanuel Sefah Acheampong](https://github.com/emmanuelacheampong0).
