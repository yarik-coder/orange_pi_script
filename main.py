import RPi.GPIO as GPIO
import time

# Установка режима нумерации пинов
GPIO.setmode(GPIO.BCM)

# Определение пинов TRIG и ECHO
TRIG_PIN = 23
ECHO_PIN = 24

# Настройка пинов
GPIO.setup(TRIG_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)


def measure_distance():
    # Сброс TRIG
    GPIO.output(TRIG_PIN, False)
    time.sleep(2)

    # Отправка импульса для запуска датчика
    GPIO.output(TRIG_PIN, True)
    time.sleep(0.00001)
    GPIO.output(TRIG_PIN, False)

    # Ожидание начала сигнала ECHO
    while GPIO.input(ECHO_PIN) == 0:
        start_time = time.time()

    # Ожидание окончания сигнала ECHO
    while GPIO.input(ECHO_PIN) == 1:
        end_time = time.time()

    # Расчёт длительности импульса
    pulse_duration = end_time - start_time

    # Расчёт расстояния (приблизительное значение скорости звука — 34300 см/с)
    distance = pulse_duration * 0.000058

    return distance


# Основной цикл
while True:
    distance = measure_distance()
    print(f"Расстояние: {distance:.2f} см")
    time.sleep(1)  # Задержка между измерениями