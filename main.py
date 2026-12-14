"""Product Photo Prompt Formula — turns any small product into a studio-quality e-commerce photo."""

ENTRY_TEXT = """A premium e-commerce product photography prompt template designed to transform any small item into a market-ready studio image. This formula generates a complete photographic specification featuring a [product] as the central subject positioned on a [surface/background] background surface, captured from a [camera angle] perspective with professional composition. The technical specifications include [lens/aperture] aperture settings for controlled depth of field, [lighting setup] lighting arrangement for flawless illumination, and [style] style styling for brand consistency. The output is optimized at [aspect ratio] aspect ratio for major e-commerce platforms, ensuring the [product] presents beautifully and professionally to potential customers."""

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
