# study-drills

A Claude Code skill that turns what you are reading into practice you can do straight afterwards.

Give it a textbook chapter, a documentation page, lecture notes or just a topic. It writes 6–10 problems per study unit and builds a self-grading `quiz.html`. Every problem links back to the passage it came from, has an explanation, and long problems have stepped hints. For programming subjects it also creates a small project of exercises with tests you run yourself.

The skill does not teach: your source does that. It is meant to be quick: one read of the source, one check, a page to open. The check is a second Claude that gets the source and the problems but not the answers, solves them, and then reads the answer key against the source; tests are run against every exercise and every link is opened.

## Install

Clone the repository into your skills folder. The folder must be named `study-drills`:

```
git clone https://github.com/nathanxli/study-drills-skill.git ~/.claude/skills/study-drills
```

Claude Code picks it up in the running session. If it does not appear, run `/reload-skills` or start a new session.

You need Python 3 (tested with 3.9 on macOS). Optional, and skipped when missing:

- Chrome or Chromium, to check that the finished page renders;
- a network connection, to fetch web sources and check links. The quiz page also loads KaTeX from a CDN to display math;
- the language's own toolchain (for example Cargo) when the subject has coding exercises.

## Use

Ask in plain words, or call the skill by name:

```
make practice problems for chapter 3 of this PDF
quiz me on https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html
turn these lecture notes into exercises
/study-drills binary search
```

Claude creates a folder such as `rust-ownership-drills/` and tells you which file to open. Open `quiz.html` in a browser and work through it; your answers are kept in the browser only.

- One section or topic is built in full. For a chapter, article or book you get the first unit and a plan in `README.md`; say "next unit" or "build unit 3" for more.
- The "More practice" panel at the bottom of the page writes a request you paste back to Claude: more problems, harder ones, problems aimed at what you got wrong, or grading of your written and coding answers.

## Optional: Jev as a second checker

[Jev](https://docs.aimlapi.com/api-references/decision-models/typesafe/jev) is a decision model from TypeSafe that answers yes/no and multiple-choice questions with probabilities. The skill can use it as an extra check: to flag multiple-choice problems where a second option looks defensible, and to pre-grade written answers against their rubric before Claude makes the final call.

It is off by default. To use it:

1. Set `JEV_API_KEY` and `JEV_BASE_URL` (for example `https://api.aimlapi.com` or `https://openrouter.ai`) in your environment. `JEV_MODEL` is optional.
2. Ask for it in the request: `/study-drills jev <source>`, or add "use Jev" to your message. This applies to that request only, so add it again when you paste a grading request.

When it is on, problem text and, during grading, your written answers are sent to the provider you configured. The details are in `references/jev.md`. This integration is experimental: it follows the providers' published API but has only been run against a local stand-in, not the live service.

## Good to know

- Exercise projects have been run end to end for Rust and Python. Recipes for JavaScript, Go, Java, C and SQL are included but less tried.
- `scripts/check_exercises.py` runs the test commands stored in a bank. Only run it on banks you or Claude made.
- `examples/bank.example.json` shows the problem format with one problem of every type.

## License

MIT. See [LICENSE](LICENSE).
