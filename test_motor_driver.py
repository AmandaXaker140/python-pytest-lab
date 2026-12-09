"""
Лабораторна робота № 9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування ПЗ з використанням Pytest
Варіант: 2
Виконав: Михайлик Тимофій В'ячеславович
Група: СУ-52
Форма навчання: вказати свою форму навчання
"""

import pytest
from motor_driver import MotorDriver


# =====================================================================
# Завдання 2.1. Базові тести


def test_basic_functionality():
    driver = MotorDriver(3000)
    assert driver.calculate_power(220, 5) == 1100


# =====================================================================
# Завдання 2.2. Перевірка винятків


def test_invalid_type_raises_error():
    driver = MotorDriver(3000)
    with pytest.raises(TypeError):
        driver.calculate_pwm("сто")


def test_invalid_value_raises_error():
    driver = MotorDriver(3000)
    with pytest.raises(ValueError):
        driver.calculate_pwm(-50)


# =====================================================================
# Завдання 2.3. Параметризація


@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        (0.0, "NORMAL"),
        (5.0, "NORMAL"),
        (10.0, "NORMAL"),
        (10.01, "WARNING"),
        (12.0, "WARNING"),
        (15.0, "WARNING"),
        (15.01, "CRITICAL_OVERLOAD"),
        (20.0, "CRITICAL_OVERLOAD"),
    ],
)
def test_with_parametrize(input_value, expected_result):
    driver = MotorDriver(3000)
    assert driver.check_overload(input_value) == expected_result


# =====================================================================
# Завдання 2.4. Використання фікстур


@pytest.fixture
def ready_object():
    """Створює новий MotorDriver з максимальною швидкістю 2000 RPM."""
    return MotorDriver(2000)


def test_scenario_1_with_fixture(ready_object):
    assert ready_object.calculate_pwm(1000) == 127


def test_scenario_2_with_fixture(ready_object):
    assert ready_object.calculate_pwm(0) == 0


def test_scenario_3_with_fixture(ready_object):
    assert ready_object.calculate_pwm(2000) == 255
