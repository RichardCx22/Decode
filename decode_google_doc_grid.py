from html.parser import HTMLParser
import sys
from urllib.request import Request, urlopen


class _TableParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self._in_row = False
        self._in_cell = False
        self._current_row = []
        self._current_cell = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag == "tr":
            self._in_row = True
            self._current_row = []
        elif self._in_row and tag in {"td", "th"}:
            self._in_cell = True
            self._current_cell = []

    def handle_data(self, data):
        if self._in_cell:
            self._current_cell.append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self._in_cell and tag in {"td", "th"}:
            self._current_row.append("".join(self._current_cell))
            self._in_cell = False
            self._current_cell = []
        elif self._in_row and tag == "tr":
            if self._current_row:
                self.rows.append(self._current_row)
            self._in_row = False
            self._current_row = []


def _fetch_html(url):
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request) as response:
        encoding = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(encoding)


def _extract_points(html):
    parser = _TableParser()
    parser.feed(html)

    points = []
    for row in parser.rows:
        if len(row) < 3:
            continue

        x_text = row[0].strip()
        char = row[1].strip() or " "
        y_text = row[2].strip()

        if x_text.lower() == "x-coordinate":
            continue

        points.append((int(x_text), int(y_text), char))

    return points


def print_secret_message(url):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    html = _fetch_html(url)
    points = _extract_points(html)

    if not points:
        return

    max_x = max(x for x, _, _ in points)
    max_y = max(y for _, y, _ in points)
    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    for x, y, char in points:
        grid[y][x] = char

    for y in range(max_y, -1, -1):
        print("".join(grid[y]))


if __name__ == "__main__":
    example_url = (
        "https://docs.google.com/document/d/e/"
        "2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"
    )
    print_secret_message(example_url)
