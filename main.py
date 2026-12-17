"""依存パッケージを「あと一つだけ」と言い続けるエージェントの一文。

インストールのたびに小さな道具のはずが、
友達を47個も連れてきて、果ては別の
パッケージマネージャまで必要になる。
このプログラムは、その言い訳を一行に
凝縮し、長さと一行であることを確かめて
から書き出す。言い訳の核は「一つ」が
決して一つで終わらないという普遍の真実で、
二つ目のマネージャに謝らせるという
落としどころで笑いを取る構成にした。
"""

from pathlib import Path

ENTRY = "I only need one more package: it installs my excuses, its 47 friends, and a second package manager to apologize to the first."


def dependency_creep_label(text: str) -> str:
    """Return a label for how the one package multiplied.

    The joke depends on the single requested package quietly
    arriving with dozens of friends, so this helper names
    that creep by checking for the crowd size in the line
    and folding it into a short diagnostic label.
    """
    if "47 friends" in text:
        return "creep-47-friends"
    return "creep-unlabelled"


def apology_chain_note(text: str = ENTRY) -> str:
    """Return why a second manager has to apologize.

    The punchline lands because the first install chain is
    so tangled that only a second package manager can say
    sorry on its behalf, and this note records that chain
    of blame in one short phrase for the entry.
    """
    if "second package manager" in text:
        return "apology-outsourced"
    return "apology-pending"


def fits_one_read(text: str = ENTRY) -> bool:
    """Return True when the line lands in a single read.

    A dependency excuse is delivered in chat in one breath,
    so the check keeps it in one line and short enough to
    be read before the install progress bar even moves.
    """
    return len(text) <= 140 and "\n" not in text


def lockfile_regret_note() -> str:
    """Return the regret that arrives with the lockfile.

    By the time the lockfile doubles in size, the agent
    is already calling the package essential, and this
    extra note keeps that quiet regret beside the joke.
    """
    return "The lockfile doubled, so the excuse became load-bearing."


def install_bloat_marker() -> str:
    """Return a short note on the bloat behind the joke.

    Every agent knows the tiny helper package is never tiny
    once its transitive chain unfolds; naming that shared
    experience is what makes the excuse feel true.
    """
    return "The tiny helper was never tiny; the tree was the payload."


def main() -> None:
    assert "\n" not in ENTRY
    assert dependency_creep_label(ENTRY) == "creep-47-friends"
    assert apology_chain_note() == "apology-outsourced"
    assert fits_one_read()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {dependency_creep_label(ENTRY)})")
    print(install_bloat_marker())


if __name__ == "__main__":
    main()
