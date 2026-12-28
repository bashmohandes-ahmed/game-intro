# game-intro

A small Python program that sets up a player's starting profile: it
asks for the player's age, name, and experience level, validates each
answer (re-prompting on bad input), and prints a confirmed profile
card with a suggested starting difficulty. Standard library only.

## Run

Interactive:

```bash
python3 main.py
```

```text
Welcome! Let's set up your player profile.
Enter your age: 21
Enter your name: Ahmed
Enter your level (beginner/intermediate/advanced/expert): advanced
--- Player Profile ---
Name  : Ahmed
Age   : 21
Level : Advanced
Suggested difficulty: Hard
Your information has been confirmed.
```

Or pass the answers as flags:

```bash
python3 main.py --name Ahmed --age 21 --level advanced
```

## Validation rules

- **Age** — a whole number between 1 and 120.
- **Name** — non-empty, at most 60 characters; extra spaces are trimmed.
- **Level** — one of `beginner`, `intermediate`, `advanced`, `expert`
  (case-insensitive).

Invalid flag values exit with code `2` and an error message; in
interactive mode each question allows up to three attempts.

| Level        | Suggested difficulty |
|--------------|----------------------|
| beginner     | Easy                 |
| intermediate | Normal               |
| advanced     | Hard                 |
| expert       | Nightmare            |

## Tests

```bash
python3 -m unittest -v
```

## Author

Ahmed Farag — [portfolio](https://bashmohandes-ahmedgithubio.vercel.app)

## License

MIT — see [LICENSE](LICENSE).
