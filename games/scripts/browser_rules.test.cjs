"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { winner } = require("../roshambo/rules.js");
const { WORD_LISTS, scoreGuess } = require("../neddle/rules.js");

test("Roshambo resolves all nine pairs", () => {
  const cases = [
    ["r", "r", "tie"], ["p", "p", "tie"], ["s", "s", "tie"],
    ["r", "s", "hero"], ["p", "r", "hero"], ["s", "p", "hero"],
    ["s", "r", "villain"], ["r", "p", "villain"], ["p", "s", "villain"]
  ];
  for (const [player, computer, result] of cases) assert.equal(winner(player, computer), result);
});

test("Roshambo handles case and rejects invalid throws", () => {
  assert.equal(winner("R", "S"), "hero");
  assert.throws(() => winner("x", "r"), RangeError);
  assert.throws(() => winner("r", ""), RangeError);
});

test("Neddle reserves exact matches and limits duplicate feedback", () => {
  assert.deepEqual(scoreGuess("allee", "apple"), ["correct", "present", "absent", "absent", "correct"]);
  assert.deepEqual(scoreGuess("eerie", "cheer"), ["present", "present", "present", "absent", "absent"]);
  assert.deepEqual(scoreGuess("aaaa", "dawn"), ["absent", "correct", "absent", "absent"]);
});

test("Neddle supports every advertised length", () => {
  assert.deepEqual(Object.keys(WORD_LISTS), ["4", "5", "6", "7", "8"]);
  for (const [length, words] of Object.entries(WORD_LISTS)) {
    assert.ok(words.length > 0);
    assert.equal(new Set(words).size, words.length);
    for (const word of words) {
      assert.equal(word.length, Number(length));
      assert.match(word, /^[a-z]+$/);
      assert.deepEqual(scoreGuess(word.toUpperCase(), word), Array(word.length).fill("correct"));
    }
  }
});

test("Neddle rejects mismatched lengths and non-ASCII guesses", () => {
  for (const [guess, answer] of [["four", "apple"], ["café", "dawn"], ["appl!", "apple"], ["cat", "cat"]]) {
    assert.throws(() => scoreGuess(guess, answer), RangeError);
  }
});

test("browser page scripts parse", () => {
  for (const file of ["index.html", "roshambo/index.html", "neddle/index.html"]) {
    const html = fs.readFileSync(path.join(__dirname, "..", file), "utf8");
    for (const match of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)) {
      if (match[1].trim()) assert.doesNotThrow(() => new vm.Script(match[1], { filename: file }));
    }
  }
});
