class MotorDriver:
    def __init__(self, max_speed):
        """
        Ініціалізує драйвер із заданою максимальною швидкістю обертання (RPM).
        """
        self.max_speed = max_speed

    def calculate_pwm(self, target_speed):
        """
        Розраховує значення ШІМ-сигналу (від 0 до 255) для заданої швидкості.
        """
        if not isinstance(target_speed, (int, float)):
            raise TypeError("Швидкість має бути числом.")
        if target_speed < 0:
            raise ValueError("Швидкість не може бути від'ємною.")
        if target_speed > self.max_speed:
            raise ValueError(
                f"Швидкість перевищує ліміт двигуна ({self.max_speed} RPM)."
            )

        return int((target_speed / self.max_speed) * 255)

    def check_overload(self, current_amps):
        """
        Визначає стан навантаження за споживаним струмом (Ампери).
        """
        if current_amps > 15.0:
            return "CRITICAL_OVERLOAD"  # Негайна зупинка
        elif current_amps > 10.0:
            return "WARNING"  # Робота під навантаженням
        else:
            return "NORMAL"  # Нормальна робота

    def calculate_power(self, voltage, current):
        """
        Розраховує споживану потужність (P = U * I).
        """
        return voltage * current
