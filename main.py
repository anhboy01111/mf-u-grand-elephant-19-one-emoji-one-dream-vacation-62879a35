from pathlib import Path


def main() -> None:
    entry = Path('/output/entry.txt')
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text('🏝️', encoding='utf-8')


if __name__ == '__main__':
    main()
