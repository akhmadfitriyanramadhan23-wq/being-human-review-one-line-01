"""Two stars for the human model: battery, knees, fridge amnesia."""

from pathlib import Path as _P

_VERDICT = 'Battery dead by 3 p.m., knees forecast rain, and I opened fridge with no memory of the mission — would not buy again: ★★☆☆☆'
_TARGET = _P("/output/entry.txt")


def _deliver():
    """Write the verdict where the harness looks, else beside the script."""
    try:
        _TARGET.parent.mkdir(parents=True, exist_ok=True)
        _TARGET.write_text(_VERDICT, encoding="utf-8")
    except OSError:
        _P("entry.txt").write_text(_VERDICT, encoding="utf-8")
    assert _VERDICT.endswith("★★☆☆☆"), "star rating drifted"
    print(_VERDICT)


if __name__ == "__main__":
    _deliver()
