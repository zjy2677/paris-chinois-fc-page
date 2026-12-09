from pathlib import Path

import pytest
from bs4 import BeautifulSoup

from etl.config import SourceConfig
from etl.parse_standings import parse_standings

FIXTURE = Path(__file__).parents[2] / "etl/tests/fixtures/standings.html"


@pytest.mark.parametrize("extra_header", ["Pts/M", "Unknown"])
def test_standings_only_accepts_known_extra_column(extra_header):
    original = FIXTURE.read_text()
    soup = BeautifulSoup(original, "html.parser")
    table = soup.select_one("table")
    header = soup.new_tag("th")
    header.string = extra_header
    table.select("thead th")[3].insert_after(header)
    for row in table.select("tbody tr"):
        cell = soup.new_tag("td")
        cell.string = "1,57"
        row.select("td")[3].insert_after(cell)

    config = SourceConfig()
    if extra_header == "Pts/M":
        assert parse_standings(str(soup), config) == parse_standings(original, config)
    else:
        with pytest.raises(ValueError, match="Expected exactly one complete standings table"):
            parse_standings(str(soup), config)
