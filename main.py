import serial
import subprocess
import time


def open_serial():
    ser = serial.Serial('/dev/ttyACM0', baudrate=250000, timeout=5)

    reset()
    print(ser.read_until())

    ser.close()

def reset():
    command = "wlink reset"
    command = command.split()

    output = subprocess.check_output(command).decode()
    # print(output)

def set_pwm_duty_cycle(duty_cycle):
    serial_bytes = f"pwm {duty_cycle:03d}".encode()

    ser = serial.Serial('/dev/ttyACM0', baudrate=250000, timeout=5)

    ser.write(serial_bytes)

    ser.close()

def check_duty_cycle():
    command = "sigrok-cli -d fx2lafw -c samplerate=8m -P pwm -C D0 --time 5 -A pwm=duty-cycle"
    command = command.split()

    output = subprocess.check_output(command).decode()
    # print(output)

    duty_cycle_values = output.splitlines()

    for i, line in enumerate(duty_cycle_values):
        duty_cycle_values[i] = float(line[7:15])

    average = sum(duty_cycle_values) / len(duty_cycle_values)
    print(average)

open_serial()
set_pwm_duty_cycle(50)
check_duty_cycle()
