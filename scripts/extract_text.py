"""Извлечение текста из PDF постранично.

Запуск (из виртуального окружения с pypdf):
    python extract_text.py <файл.pdf> <выход.txt>

Маркеры страниц в выходе: =====PAGE N=====
"""
import sys

from pypdf import PdfReader


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("usage: extract_text.py <input.pdf> <output.txt>")
    reader = PdfReader(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8") as out:
        for number, page in enumerate(reader.pages, 1):
            out.write(f"\n=====PAGE {number}=====\n")
            out.write(page.extract_text() or "")
    print(f"pages: {len(reader.pages)}")


if __name__ == "__main__":
    main()
