import pytest
from main import *

import serial


tested_duty_cycles = [i for i in range(9, 101, 10)]
duty_cycle_error = 0.01


@pytest.fixture
def serial_instance():
    ser = serial.Serial('/dev/ttyACM0', baudrate=250000, timeout=5)

    yield ser

    ser.close()

def test_check_uart_input_on_startup(serial_instance):
    reset()

    input = serial_instance.read_until().decode()
    print(input)

    assert check_uart_input(input, "Program start\r\n")

@pytest.mark.parametrize("set_duty_cycle", tested_duty_cycles)
def test_check_duty_cycle(serial_instance, set_duty_cycle):
    set_pwm_duty_cycle(serial_instance, set_duty_cycle)

    measured_duty_cycle = measure_duty_cycle()

    assert check_duty_cycle(measured_duty_cycle, set_duty_cycle, duty_cycle_error)
