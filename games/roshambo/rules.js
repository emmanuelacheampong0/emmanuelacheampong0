"use strict";

const RoshamboRules = (() => {
  const choices = Object.freeze(["r", "p", "s"]);
  const beats = Object.freeze({ r: "s", p: "r", s: "p" });

  function winner(player, computer) {
    player = player.toLowerCase();
    computer = computer.toLowerCase();
    if (!choices.includes(player) || !choices.includes(computer)) {
      throw new RangeError("Choices must be r, p, or s.");
    }
    if (player === computer) return "tie";
    return beats[player] === computer ? "hero" : "villain";
  }

  return Object.freeze({ choices, winner });
})();

if (typeof module !== "undefined" && module.exports) module.exports = RoshamboRules;
