import subprocess

def reset():
    command = "wlink reset"
    command = command.split()

    output = subprocess.check_output(command).decode()
    print(output)

def set_pwm_duty_cycle(serial, duty_cycle):
    serial_bytes = f"pwm {duty_cycle:03d}".encode()

    serial.write(serial_bytes)

def measure_duty_cycle():
    command = "sigrok-cli -d fx2lafw -c samplerate=8m -P pwm -C D0 --time 10 -A pwm=duty-cycle"
    command = command.split()

    output = subprocess.check_output(command).decode()

    duty_cycle_values = output.splitlines()

    for i, line in enumerate(duty_cycle_values):
        duty_cycle_values[i] = float(line[7:15])

    return sum(duty_cycle_values) / len(duty_cycle_values)

def check_uart_input(input, expected):
    return input == expected

def check_duty_cycle(duty_cycle, expected, error):
    return (expected * (1 - error) < duty_cycle < expected * (1 + error))
