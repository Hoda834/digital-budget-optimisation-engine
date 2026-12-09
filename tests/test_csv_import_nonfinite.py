"""Non-finite cells in CSV exports must not contaminate finite campaign totals."""
import pytest

from claro_engine.core.csv_import import parse_platform_csv


@pytest.mark.parametrize("invalid", ["NaN", "inf", "-Infinity", "1e999", "NaN%"])
def test_nonfinite_csv_cells_are_treated_like_missing_values(invalid):
    header = "Campaign,Amount spent,Number of days,Impressions\n"
    finite = "first,25,7,100\n"
    expected = parse_platform_csv(header + finite + "second,,,\n", "fb")
    actual = parse_platform_csv(header + finite + f"second,{invalid},{invalid},{invalid}\n", "fb")

    assert expected["budget"] == 25
    assert expected["historical_days"] == 7
    assert actual == expected
