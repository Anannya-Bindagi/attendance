import pytest
from attendance import check_attendance

def test_check_attendance():
    classes_held = 100
    classes_attended = 82
    expected_output = 82
    assert check_attendance(classes_held, classes_attended) == expected_output