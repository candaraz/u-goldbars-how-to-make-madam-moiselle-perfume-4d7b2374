import os

ENTRY = (
    "DIY Madam Moiselle-style: drops in 8ml perfumer alcohol—top orange4 "
    "mandarin4 bergamot(FCF)3 orange blossom3; heart Turkish rose5 jasmine4 "
    "ylang ylang2 mimosa2; base patchouli3 white musk3 vanilla2 vetiver1 "
    "tonka1 opoponax1. Macerate dark 14d, shake daily. Patch-test; flammable."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
