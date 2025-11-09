"""test code for other functions"""
import pytest
from freezegun import freeze_time
from app.main import even_odd, sum_all, time_of_day


@pytest.mark.parametrize("input_number, expected_output", [
    (0, "even"),
    (1, "odd"),
    (2, "even"),
    (-4, "even"),
    (-5, "odd")
])
def test_even_odd(input_number, expected_output):
    assert even_odd(input_number) == expected_output


@pytest.mark.parametrize("input_number, expected_exception", [
    ('a', TypeError),
    (None, TypeError),
    ([], TypeError),
    ({}, TypeError)
])
def test_even_odd_raises_type_error(input_number, expected_exception):
    with pytest.raises(expected_exception):
        even_odd(input_number)


# ------------------------------------------------------------------------


@pytest.mark.parametrize("input_numbers, expected_output", [
    # positive test cases
    ((1, 2, 3, 4), 10),
    ((-1, -2, -3, -4), -10),
    ((0, 0), 0),
    ((1.2, 2.3), 3.5),
    ((1,), 1),
    ((-1,), -1),
    ((), 0)
])
def test_sum_all(input_numbers, expected_output):
    assert sum_all(*input_numbers) == expected_output


@pytest.mark.parametrize("input_number, expected_exception", [
    ((1, 2, 3, 'c'), TypeError),
    (('1', '2'), TypeError),
    ((1, None), TypeError),
    ((1, (2, 3)), TypeError)
])
def test_sum_all_raise_type_error(input_number, expected_exception):
    with pytest.raises(expected_exception):
        sum_all(input_number)
# ------------------------------------------------------------------------


@pytest.mark.parametrize("hour, expected_result", [
    (4, "night"),
    (9, "morning"),
    (15, "afternoon"),
    (20, "night")
])
def test_time_of_day(hour, expected_result):
    with freeze_time(f"2024-04-09 {hour}:00:00"):
        assert time_of_day() == expected_result
