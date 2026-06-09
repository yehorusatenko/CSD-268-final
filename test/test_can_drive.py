import pytest

def can_drive(age):

    driving_age = 16

    return age >= driving_age

def test_can_drive_15_years():
    result = can_drive(15)
    assert result == False

def test_can_drive_16_years():
    result = can_drive(16)
    assert result == True

def test_can_drive_18_years():
    result = can_drive(18)
    assert result == True

def test_can_drive_8_years():
    result = can_drive(8)
    assert result == False

def test_can_drive_30_years():
    result = can_drive(30)
    assert result == True