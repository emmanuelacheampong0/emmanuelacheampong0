# Games Lab

Small games for learning programming through playable examples, readable rules,
and tests. Maintained by [Emmanuel Sefah Acheampong](https://github.com/emmanuelacheampong0).

| Game | What it does | Concepts to explore |
| --- | --- | --- |
| [Roshambo](roshambo/) | Rock, paper, scissors with score tracking and replay | Functions, conditionals, random choices, input validation |
| [Neddle](neddle/) | Guess a four-to-eight-letter word in six attempts | Strings, letter counts, game state, repeated-letter feedback |

Both games have a Python terminal edition and a browser edition. They grew from
personal learning projects and are being developed as examples others can run,
study, and improve. Feedback and contributions are welcome.

## Play in a browser

Open `index.html` directly in a browser. No installation, account, API key, or
internet connection is required. The games do not send guesses or scores to a
server. Progress lasts only for the current game.

[Play the published gallery](https://emmanuelacheampong0.github.io/emmanuelacheampong0/games/).

## Run the Python editions

Use Python 3.10 or newer. From this directory:

```bash
python roshambo/roshambo.py
python neddle/neddle.py
python neddle/neddle.py --length 8
```

No third-party Python packages are required. If your computer uses `python3`,
substitute that for `python`. When using the portfolio repository, first run
`cd games`.

## Learn and contribute

- [Learning guide](docs/learning.md): trace the rules, inspect examples, and try exercises.
- [Contribution guide](CONTRIBUTING.md): report bugs and check changes.
- [Report a bug](https://github.com/emmanuelacheampong0/emmanuelacheampong0/issues/new?template=games-lab-bug.yml): describe a problem and how to reproduce it.
- [Share feedback](https://github.com/emmanuelacheampong0/emmanuelacheampong0/issues/new?template=games-lab-feedback.yml): tell us what helped you learn or what could be clearer.
- [Roadmap](ROADMAP.md): planned improvements.
- [Changelog](CHANGELOG.md): changes being prepared for release.

## Check the project

```bash
python -m unittest discover -s roshambo -p 'test_*.py'
python -m unittest discover -s neddle -p 'test_*.py'
python scripts/check_project.py
node --test scripts/browser_rules.test.cjs
```

Node.js 20 or newer is needed only for JavaScript tests. Checks cover game rules,
repeated letters, invalid input, supported word lengths, and local page links.

## Current limits

Neddle uses small curated answer lists and accepts any A-Z guess of the selected
length. It does not check guesses against a dictionary. These games do not have
accounts, online multiplayer, saved scores, or analytics.

## License

Games Lab code and documentation are available under the [MIT license](LICENSE).
This license covers this game project; it does not license unrelated portfolio
artwork, photographs, or other projects. Neddle is an independent learning project
inspired by word-guessing games and is not affiliated with Wordle or its publisher.
