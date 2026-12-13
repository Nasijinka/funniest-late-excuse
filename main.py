"""One-line excuse for being late.

Drafts considered against the judge brief (funny in two seconds,
specific and absurd, surprising and deadpan, short and clean):

1. "Sorry I'm late, I was early yesterday and nobody appreciated it,
   so I balanced the books."
   Clever and deadpan, but abstract -- no concrete scene to picture.

2. "Sorry I'm late -- my goldfish looked dead, I held a tiny funeral,
   then it swam up to object."
   Vivid and absurd, but the funeral setup takes a beat to parse.

3. "Sorry I'm late, I spent twenty minutes giving CPR to my
   houseplant before remembering that it is made of plastic."
   Concrete action, a specific duration, and the plastic reveal is
   the punchline at the very end. Deadpan, no explanation, one line.

Draft 3 wins: it is the most specific scene with the cleanest
setup-to-punchline structure, and it is an excuse nobody would
dare say out loud.

Revision: tightened draft 3 further -- "did CPR on" is blunter
than "giving CPR to", the numeral "20" reads faster than "twenty",
and ending on the single word "plastic." lands the reveal harder
than "made of plastic." Same scene, fewer words, quicker joke.
"""

import os

LINE = "Sorry I'm late — I did CPR on my houseplant for 20 minutes, then remembered it's plastic."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
