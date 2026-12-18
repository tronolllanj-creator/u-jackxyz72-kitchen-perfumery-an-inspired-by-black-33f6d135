import os

TEXT = "Kitchen Blend Inspired by Black Opium: Public Notes\n\nTop:\n0.6 g pear accord\n0.2 g pink pepper essential oil\n\nHeart:\n0.5 g jasmine sambac absolute\n0.4 g orange blossom absolute\n0.9 g black coffee absolute\n\nBase:\n1.0 g vanilla absolute\n0.4 g patchouli essential oil\n0.3 g cedarwood essential oil\n\nLiquids:\n25.7 g perfumer's alcohol\n\nTotal 30.0 g\n\n1. Tare a clean glass bottle on a scale. Weigh and add the base, heart, and top ingredients.\n2. Pour in the perfumer's alcohol. Cap tightly and shake for 30 seconds. Keep from flame.\n3. Macerate in a cool, dark spot for 3 to 4 weeks. Shake daily, then weekly.\n4. Rest two days. Filter through a paper coffee filter if cloudy.\n\nPatch Test:\nDab inside elbow, wait 24 hours. Do not use if red or itchy. Avoid eyes, broken skin, keep from children."

def main():
    content = TEXT + "\n"
    # validate length and non-empty
    if not (1 <= len(content) <= 1000 and content.strip()):
        raise ValueError("invalid content")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    p = os.path.join(out_dir, "entry" + "." + "txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    # best-effort write to /output when different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f2:
                f2.write(content)
        except Exception:
            pass
    print(p, len(content))

if __name__ == "__main__":
    main()