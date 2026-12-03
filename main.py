LINE = 'Midnight Miso-Honey Toast: toast 1 slice sourdough; spread butter, a thin swipe of white miso, drizzle honey, finish with chili flakes. Crisp, salty-sweet, faintly fiery — eat over the sink in the dark.'
LIMIT = 600


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
