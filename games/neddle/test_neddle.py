"""Tests for Neddle feedback and the playable game loop."""

import unittest

from neddle import ABSENT, CORRECT, PRESENT, WORD_LISTS, play_game, score_guess


class FeedbackTests(unittest.TestCase):
    def test_exact_matches(self):
        self.assertEqual(score_guess("crane", "crane"), [CORRECT] * 5)

    def test_misplaced_and_absent_letters(self):
        self.assertEqual(
            score_guess("stare", "tears"),
            [PRESENT, PRESENT, CORRECT, CORRECT, PRESENT],
        )
        self.assertEqual(
            score_guess("crane", "slate"),
            [ABSENT, ABSENT, CORRECT, ABSENT, CORRECT],
        )

    def test_duplicate_guess_letters_are_not_overcounted(self):
        self.assertEqual(
            score_guess("allee", "apple"),
            [CORRECT, PRESENT, ABSENT, ABSENT, CORRECT],
        )

    def test_invalid_length_or_characters_raise(self):
        with self.assertRaises(ValueError):
            score_guess("four", "apple")
        with self.assertRaises(ValueError):
            score_guess("appl!", "apple")

    def test_supported_lengths_and_case(self):
        for word in ("dawn", "apple", "coding", "journey", "computer"):
            with self.subTest(word=word):
                self.assertEqual(score_guess(word.upper(), word), [CORRECT] * len(word))

    def test_exact_matches_reserve_duplicate_letters(self):
        self.assertEqual(score_guess("eerie", "cheer"),
                         [PRESENT, PRESENT, PRESENT, ABSENT, ABSENT])
        self.assertEqual(score_guess("aaaa", "dawn"),
                         [ABSENT, CORRECT, ABSENT, ABSENT])

    def test_non_ascii_and_unsupported_lengths_are_rejected(self):
        for guess, answer in (("café", "dawn"), ("cat", "cat"), ("abcdefghi", "abcdefghi")):
            with self.subTest(guess=guess), self.assertRaises(ValueError):
                score_guess(guess, answer)

    def test_answer_pools_have_the_advertised_lengths(self):
        self.assertEqual(set(WORD_LISTS), {4, 5, 6, 7, 8})
        for length, words in WORD_LISTS.items():
            self.assertTrue(words)
            self.assertEqual(len(words), len(set(words)))
            for word in words:
                self.assertTrue(len(word) == length and word.isascii() and word.isalpha())


class GameTests(unittest.TestCase):
    def test_player_can_win(self):
        guesses = iter(("no", "crane"))
        messages = []
        won = play_game("crane", lambda _prompt: next(guesses), messages.append)
        self.assertTrue(won)
        self.assertTrue(any("Enter exactly 5 letters" in line for line in messages))
        self.assertTrue(any("found it" in line for line in messages))

    def test_player_loses_after_six_guesses(self):
        guesses = iter(("slate",) * 6)
        messages = []
        won = play_game("crane", lambda _prompt: next(guesses), messages.append)
        self.assertFalse(won)
        self.assertTrue(any("CRANE" in line for line in messages))

    def test_each_length_can_be_played(self):
        for length, words in WORD_LISTS.items():
            answer = words[0]
            with self.subTest(length=length):
                self.assertTrue(play_game(answer, lambda _: answer, lambda _: None,
                                          word_length=length))

    def test_invalid_guesses_do_not_consume_attempts(self):
        guesses = iter(("x", "12345", "caféx", *("slate",) * 5, "crane"))
        self.assertTrue(play_game("crane", lambda _: next(guesses), lambda _: None))

    def test_invalid_configuration_fails_before_prompting(self):
        for answer, length in (("dawn", 5), ("café", 4), ("apple", 9)):
            with self.subTest(answer=answer, length=length), self.assertRaises(ValueError):
                play_game(answer, lambda _: self.fail("Should not prompt"),
                          lambda _: None, word_length=length)


if __name__ == "__main__":
    unittest.main()

