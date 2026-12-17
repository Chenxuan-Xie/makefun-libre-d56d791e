"""Kitchen Perfumery: inspired-by Libre recipe entry (max 800 chars)."""
import os

ENTRY = """Libre-inspired kitchen perfume (original blend, one 30 g bottle)
Top: lavender oil 0.60 g, mandarin oil 0.40 g, blackcurrant bud absolute 0.10 g, petitgrain oil 0.30 g.
Heart: lavender absolute 0.50 g, orange blossom absolute 0.40 g, jasmine absolute 0.30 g.
Base: musk accord 0.60 g, vanilla absolute 0.50 g, cedarwood oil 0.30 g, ambergris accord 0.20 g.
Carrier: perfumer's alcohol 25.80 g. Total: 30.00 g.
Mix: put base, then heart, then top into a clean glass bottle on a 0.01 g kitchen scale, add the alcohol, cap and swirl gently. Macerate 14 days in a dark cupboard, shaking once daily, then rest 2 days before spraying.
Patch test: dab a little on the inner elbow, wait 24 hours, and do not use it if redness or itching appears. Keep away from flames and eyes."""
LIMIT = 800


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


# Entry point: write the blend exactly as judged.
if __name__ == "__main__":
    main()
