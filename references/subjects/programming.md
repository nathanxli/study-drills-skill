# Programming

**Natural shapes:** write code to pass tests, fix a bug, predict the output, does it compile, trace execution; explain-in-your-own-words for the "why" behind a rule; complexity when the source analyses it. A typical unit is three or four quick prediction problems that rebuild the rules, then two or three `code` problems, then one `open` "why".

**Pitfalls:**
- **Never trust your own prediction.** Run every snippet whose output or compile result a problem depends on, with the toolchain and edition the source uses, and paste the real output into the key.
- Language versions change behaviour and error messages. In `setup`, give the version the source itself requires if it states one (look at its preface or installation page), and the version you tested with ("checked with Rust 1.100"). Never state a version from memory, and do not quote error codes or messages you have not just seen.
- Use only features the source has introduced by this section, in the solution as well as in the starter. A solution that needs next chapter's tool (borrowing in a unit on moves) is the wrong exercise. The one exception is the placeholder in a write-from-scratch starter (`todo!()`, `raise NotImplementedError`, `throw new Error("todo")`): it is scaffolding the learner deletes.
- Compilers often print the fix. rustc's "help: consider cloning" answers a plain use-after-move exercise outright. Reading that help is a real skill, so one such exercise is fine, but make the others require a decision the compiler does not make: a constraint in the prompt ("without cloning", "without changing the signature"), or a choice between two valid fixes that the tests then pin down.
- Output-prediction answers must not depend on addresses, hash order, timing or locale.
- A `code` prompt states inputs, outputs and edge cases. The tests check exactly those: everything stated, nothing unstated.
- In "does it compile" problems the options are verdict plus reason, and the snippet is complete enough to compile (or fail) on its own.

**Example** (for style and field use; do not copy its content):

```json
{
  "id": "u2-p2", "type": "choice", "from": "generated",
  "anchor": { "label": "§4.1 Variables and Data Interacting with Move", "url": "https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move" },
  "prompt": "What happens when you compile and run this?",
  "code": "fn main() {\n    let s1 = String::from(\"hi\");\n    let s2 = s1;\n    println!(\"{s1} {s2}\");\n}",
  "options": [
    { "text": "It prints `hi hi`", "why": "That would need two valid owners of one heap buffer. A `String` assignment moves; it does not copy." },
    { "text": "It fails to compile: `s1` was moved into `s2`", "correct": true, "why": "`let s2 = s1;` moves ownership, so `s1` cannot be used afterwards." },
    { "text": "It compiles, then crashes with a double free", "why": "The double free is what the move rule exists to prevent, and it prevents it at compile time." }
  ],
  "explanation": "Assigning a `String` copies the pointer, length and capacity and invalidates the old variable. The compiler rejects the later use of `s1`."
}
```

## The exercises project

When a bank has `code` problems, create `exercises/` next to the bank: a minimal project in the source's language, using its standard test tool and no dependencies you can avoid.

Rules that hold in every language:

- **One test target per code problem**, runnable by itself, so one unfinished or non-compiling exercise never blocks another. The problem's `run` field is the exact command, run from `exercises/`.
- **Name files after the problem id** with `-` turned into `_`: problem `u2-p3` lives in `u2_p3.*`. When a folder holds several quiz files, prefix the chapter: `ch04_u2_p3.*`.
- **The exercise file contains the `starter` text verbatim.** Tests may sit below it in the same file or in a sibling file. Mark where the learner's part ends ("tests below: do not edit").
- **`solution` is a complete replacement for `starter`**: swapping one for the other in the file must make the test pass. `scripts/check_exercises.py` does exactly this swap, and with `--write-solutions` writes the passing file to `exercises/solutions/`.
- **The starter must fail its test for the reason the problem is about**: a `todo!()`/`NotImplementedError` for write-from-scratch, the specific bug or compile error for fix-a-bug. Read the failure output to confirm.
- Tests are readable, since the learner will open them: plain assertions with the inputs visible. Cover each case the prompt states, including edge cases.
- `exercises/solutions/` holds, for each problem, a complete copy of the exercise file with the solution in place, for the learner to compare with their own. Nothing runs it; `check_exercises.py --write-solutions` writes it after the solution has passed.
- Add a `.gitignore` for the build output the toolchain will create (`target/`, `node_modules/`, `__pycache__/`).
- `setup` in the bank gives the install requirement and how to run one exercise, in three or four lines. Do not count or number the exercises in it ("problems 8 and 9", "one of them does not compile"): more get appended later and the sentence goes stale.

Recipes:

| Language | Layout | `file` | `run` |
| - | - | - | - |
| Rust | `Cargo.toml`, an empty `src/lib.rs`, one file per problem in `tests/` holding starter and `#[test]`s | `exercises/tests/u2_p3.rs` | `cargo test --test u2_p3` |
| Python | `u2_p3.py` (starter) and `test_u2_p3.py`; `unittest` needs no install, use `pytest` only if the source does | `exercises/u2_p3.py` | `python3 -m unittest test_u2_p3 -v` |
| JavaScript / TypeScript | `package.json` with `"type": "module"`, `u2_p3.js` and `u2_p3.test.js` using the built-in `node:test` | `exercises/u2_p3.js` | `node --test u2_p3.test.js` |
| Go | one package directory per problem: `u2_p3/u2_p3.go` and `u2_p3/u2_p3_test.go`, one `go.mod` at the root | `exercises/u2_p3/u2_p3.go` | `go test ./u2_p3/` |
| Java | plain files with a `main` that asserts, run with `java -ea`, unless the source uses Maven or Gradle | `exercises/U2P3.java` | `java -ea U2P3.java` |
| C / C++ | `u2_p3.c` plus `u2_p3_test.c` using `assert.h`, and a `Makefile` target per problem | `exercises/u2_p3.c` | `make u2_p3` |
| SQL | `schema.sql`, `u2_p3.sql` (the query) and a small script comparing its output with the expected rows in SQLite | `exercises/u2_p3.sql` | `sh check.sh u2_p3` |

For other languages follow the same rules with the language's standard test runner. Whatever the layout, it is not done until `scripts/check_exercises.py` reports that every starter fails and every solution passes.

A minimal `Cargo.toml` for the Rust layout, with the edition the source uses:

```toml
[package]
name = "exercises"
version = "0.1.0"
edition = "2024"

[dependencies]
```

Rust needs the per-target layout for a specific reason: in a single crate, one exercise that does not compile stops every test from building, and "fix this compile error" is the most natural Rust exercise there is. Files in `tests/` are separate targets, so `cargo test --test u2_p3` builds only that one. Plain `cargo test` builds all of them and fails until every exercise compiles, so tell the learner in `setup` to run exercises one at a time.

In Python, name solution files so the test runner does not collect them (`solutions/u2_p3.py` is fine; `solutions/test_…` is not).
