"""Sauvage at Home: one DIY recipe for a solid cologne."""


def build_recipe():
    """Return the full DIY solid cologne recipe as one paragraph."""
    return (
        "DIY solid cologne, Sauvage-style (one 30 ml tin). "
        "30 g beeswax, 30 ml jojoba oil, 15 drops bergamot oil, "
        "10 drops lavender oil, 5 drops black pepper oil, 5 drops cedarwood oil. "
        "Melt beeswax and jojoba in a double boiler on low heat, remove from heat, "
        "stir in the oils, pour into a clean tin, and let it set 2 hours at room "
        "temperature. Apply a pea-sized amount to pulse points; it keeps 6 months "
        "in a cool, dark place. Patch-test on skin first."
    )


RECIPE = build_recipe()


def main():
    print(RECIPE)


if __name__ == "__main__":
    main()
