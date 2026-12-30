"""KidsLab Colour Mixing Lab - what happens when colours meet?"""

MIXES = {
    frozenset(("red", "yellow")): "orange",
    frozenset(("red", "blue")): "purple",
    frozenset(("blue", "yellow")): "green",
    frozenset(("red", "white")): "pink",
    frozenset(("black", "white")): "grey",
    frozenset(("red", "green")): "brown",
}
COMPLEMENTS = {"red": "green", "blue": "orange", "yellow": "purple",
               "green": "red", "orange": "blue", "purple": "yellow"}
RAINBOW = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

def mix(colour_a, colour_b):
    """Mix two paint colours; same colour stays the same."""
    a, b = colour_a.lower(), colour_b.lower()
    if a == b:
        return a
    return MIXES.get(frozenset((a, b)), "a muddy new colour - try it and see!")

def blend_rgb(rgb_a, rgb_b):
    """Average two RGB colours, returning (r, g, b) and a hex string."""
    blended = tuple(round((x + y) / 2) for x, y in zip(rgb_a, rgb_b))
    hex_code = "#" + "".join(f"{v:02X}" for v in blended)
    return blended, hex_code

def tint(rgb, amount=0.5):
    """Lighten a colour toward white by amount (0-1)."""
    return tuple(round(v + (255 - v) * amount) for v in rgb)

def shade(rgb, amount=0.5):
    """Darken a colour toward black by amount (0-1)."""
    return tuple(round(v * (1 - amount)) for v in rgb)

def rainbow_position(colour):
    colour = colour.lower()
    if colour in RAINBOW:
        return f"{colour.capitalize()} is number {RAINBOW.index(colour) + 1} in the rainbow."
    return f"{colour.capitalize()} is not one of the seven rainbow colours."

def quiz():
    print("\n--- Colour Quiz (answers shown) ---")
    for a, b in [("blue", "yellow"), ("red", "white"), ("red", "blue")]:
        print(f"Q: {a} + {b} = ?  Answer: {mix(a, b)}")

def main():
    print("=== KidsLab Colour Mixing Lab ===")
    print("Primary colours: red, blue, yellow")
    print("\nMixing chart:")
    for pair, result in MIXES.items():
        print(f"  {' + '.join(sorted(pair))} = {result}")
    print("\nOn a screen (RGB blending):")
    blended, hex_code = blend_rgb((255, 0, 0), (0, 0, 255))
    print(f"  Red (255,0,0) + Blue (0,0,255) -> {blended} {hex_code}")
    print(f"  Light red tint: {tint((255, 0, 0))}   Dark red shade: {shade((255, 0, 0))}")
    print("\nOpposite (complementary) colours:")
    for colour, opposite in COMPLEMENTS.items():
        print(f"  {colour} <-> {opposite}")
    print("\nRainbow order:", " -> ".join(RAINBOW))
    print(rainbow_position("green"))
    quiz()

def extra_practice():
    """Warm and cool colours, plus a mixing chain."""
    print("\n--- Extra Practice ---")
    warm = ["red", "orange", "yellow"]
    cool = ["green", "blue", "indigo", "violet"]
    print("Warm colours (like sunshine):", ", ".join(warm))
    print("Cool colours (like water):", ", ".join(cool))
    print("Primary colours cannot be mixed from others: red, blue, yellow")
    step1 = mix("red", "yellow")
    step2 = mix(step1, "blue")
    print(f"Mixing chain: red + yellow = {step1}, then {step1} + blue = {step2}")
    for colour in ("orange", "violet", "pink"):
        print(" ", rainbow_position(colour))
    print("Complementary pairs sit opposite on the colour wheel,")
    print("so they make each other look brighter side by side.")

if __name__ == "__main__":
    main()
    extra_practice()
