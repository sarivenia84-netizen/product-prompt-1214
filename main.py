"""Product Photo Prompt Formula — turns any small product into a studio-quality e-commerce photo."""

ENTRY_TEXT = "Studio e-commerce photo of a [PRODUCT], [COLOR/MATERIAL] on [SURFACE], background [BACKGROUND], [KEY LIGHT] key light, [FILL] fill light, [RIM LIGHT] rim light; [CAMERA ANGLE] angle, [LENS] lens at [APERTURE], sharp focus, soft shadow under the product, [STYLE] style, true-to-life colors, [ASPECT RATIO] aspect ratio. Example: vintage brass pocket watch on polished walnut block against seamless light-gray sweep; large softbox key 45° camera-left, white reflector fill camera-right, subtle warm rim light behind; 30° three-quarter eye-level angle, 100mm macro lens at f/8; clean minimalist catalog look, 1:1"

def main():
    import os
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
        f.write("\n")
    print(ENTRY_TEXT)

if __name__ == "__main__":
    main()
