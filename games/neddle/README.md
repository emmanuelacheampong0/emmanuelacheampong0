# Neddle

Find a hidden word in six guesses. Choose a length from four to eight letters.
Exact matches are marked first; remaining letters are counted before misplaced
matches are awarded, so repeated letters are not over-counted.

## Python

From the Games Lab directory:

```bash
python neddle/neddle.py
python neddle/neddle.py --length 4
python neddle/neddle.py --length 8
python -m unittest discover -s neddle -p 'test_*.py'
```

The default is five letters. Invalid inputs do not consume a guess. Ctrl+C or
end-of-input exits without a traceback. After a completed game, enter `y` to replay.

## Browser

Open `index.html` in this folder. Use the on-screen keyboard or type A-Z on your
keyboard; Enter submits and Backspace deletes a letter. The word-length field
and Start / change length button start a fresh round. Clear row clears only the
current guess. After a win or loss, Play again starts another round.

Feedback is available in text labels and status announcements as well as color.
Browser shortcuts remain available. Animations respect reduced-motion settings.

## Rules and limits

Both versions accept any A-Z sequence of the selected length; they do not use a
dictionary to validate guesses. Answers come from small curated lists. Guesses
and scores are not saved or transmitted. No packages, external fonts, or API keys
are needed to play.

Read [the learning guide](../docs/learning.md) for a repeated-letter example.
