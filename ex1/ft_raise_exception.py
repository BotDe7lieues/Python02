#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    # ValueError est l'erreur prévue par Python quand une donnée
    # a le bon type mais une valeur inappropriée
    if temp < 0:
        # lance l'erreur avec un message précis à l'intérieur
        # dès qu'une erreur est levée Python interrompt la fonction
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    for temp_str in ("25", "abc", "100", "-50"):
        print(f"Input data is '{temp_str}'")
        try:
            print(f"Temperature is now {input_temperature(temp_str)}°C")
        # je récupère l'erreur dans la variabl e
        # except ValueError attrape les erreurs de son type, qu'elles soient
        # internes (int("abc")) comme manuelle avec raise
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
