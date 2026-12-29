# Learn from the games

Start with a working game, inspect one rule, and change one thing at a time.
Use the tests to check whether your change preserves the rules.

## 1. Roshambo: functions and decisions

Open `roshambo/roshambo.py`. The `winner` function takes two throws and returns
`hero`, `villain`, or `tie`. It does not ask for input or print a result, so it can
be tested without playing a full game.

1. Predict the outcome of all nine pairs of throws.
2. Compare your predictions with `test_roshambo.py`.
3. Follow `play_round` to see how the program chooses a random opponent.
4. Follow `main` to find where input is validated and the score is updated.

Exercise: add a round counter to the terminal display. An invalid input should
not count as a round. Write down an example that would reveal that mistake.

## 2. Neddle: strings, counts, and repeated letters

Open `neddle/neddle.py`. The `score_guess` function returns one feedback label per
letter. Exact matches are allocated first; the remaining answer letters are
then counted to decide which misplaced letters can match.

Example: for the answer `apple`, the guess `allee` receives:

| Position | Guess | Feedback | Why |
| --- | --- | --- | --- |
| 1 | a | correct | Same letter and position |
| 2 | l | present | One unused l remains in the answer |
| 3 | l | absent | The answer's l has already been used |
| 4 | e | absent | The final e is reserved for an exact match |
| 5 | e | correct | Same letter and position |

Run `python neddle/neddle.py --length 4`, then try eight letters. Trace how the
word length selects an answer pool and controls input validation.

Exercise: add a new answer to a word pool. Check its length, avoid duplicate
entries, and run the tests. A guess does not have to appear in the answer pool;
the current games accept any A-Z sequence of the selected length.

## 3. Compare Python and JavaScript

The terminal and browser editions share rules, but their input and rendering
code differ. Compare `winner` with Roshambo's browser `winner`, and `score_guess`
with Neddle's `scoreGuess`.

- Python calls functions from the game loop; the browser reacts to events.
- Python prints feedback; the browser updates elements and announces status.
- Both must reserve exact matches before allocating repeated letters.

Exercise: explain a bug using a concrete input and expected output before
editing the implementation. Add that example to a test, fix the bug, and rerun
the checks.

## Scope

These are small learning projects. Neddle uses curated answer lists rather than
a dictionary service. Scores and guesses are held only for the current game;
there is no account system, leaderboard, or saved progress.
