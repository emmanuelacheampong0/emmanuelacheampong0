"use strict";

const NeddleRules = (() => {
  const WORD_LISTS = Object.freeze({
    4: Object.freeze(["dawn", "leaf", "moon", "star", "tree", "wave"]),
    5: Object.freeze(["apple", "bloom", "brick", "cheer", "crane", "dream", "fresh", "grape", "light", "ocean", "plant", "quiet", "slate", "smile", "toast", "train"]),
    6: Object.freeze(["bright", "coding", "design", "forest", "friend", "garden", "health", "impact", "orange", "people", "planet", "puzzle", "wonder"]),
    7: Object.freeze(["balance", "curious", "culture", "explore", "finance", "imagine", "insight", "journey", "rainbow", "playful", "product", "texture"]),
    8: Object.freeze(["building", "computer", "creative", "friendly", "kindness", "learning", "movement", "research", "sunlight"])
  });

  function scoreGuess(guess, answer) {
    guess = guess.toLowerCase();
    answer = answer.toLowerCase();
    const length = answer.length;
    if (!WORD_LISTS[length] || guess.length !== length || !/^[a-z]+$/.test(guess) || !/^[a-z]+$/.test(answer)) {
      throw new RangeError("Guess and answer must have the same length, from 4 to 8 A-Z letters.");
    }
    const feedback = Array(length).fill("absent");
    const remaining = {};

    // Reserve exact matches before assigning misplaced letters.
    for (let index = 0; index < length; index++) {
      if (guess[index] === answer[index]) feedback[index] = "correct";
      else remaining[answer[index]] = (remaining[answer[index]] || 0) + 1;
    }
    for (let index = 0; index < length; index++) {
      if (feedback[index] === "correct") continue;
      const letter = guess[index];
      if (remaining[letter] > 0) {
        feedback[index] = "present";
        remaining[letter]--;
      }
    }
    return feedback;
  }

  return Object.freeze({ WORD_LISTS, scoreGuess });
})();

if (typeof module !== "undefined" && module.exports) module.exports = NeddleRules;
