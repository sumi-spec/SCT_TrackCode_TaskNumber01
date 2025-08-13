def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

def convert_temperature(value, from_unit, to_unit):
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit == to_unit:
        return value

    # Convert from source to Celsius
    if from_unit == 'c':
        temp_c = value
    elif from_unit == 'f':
        temp_c = fahrenheit_to_celsius(value)
    elif from_unit == 'k':
        temp_c = kelvin_to_celsius(value)
    else:
        raise ValueError("Invalid 'from' unit.")

    # Convert from Celsius to target
    if to_unit == 'c':
        return temp_c
    elif to_unit == 'f':
        return celsius_to_fahrenheit(temp_c)
    elif to_unit == 'k':
        return celsius_to_kelvin(temp_c)
    else:
        raise ValueError("Invalid 'to' unit.")

def main():
    print("Temperature Converter")
    print("Units: C = Celsius, F = Fahrenheit, K = Kelvin")

    try:
        value = float(input("Enter the temperature value: "))
        from_unit = input("Convert from (C/F/K): ").strip()
        to_unit = input("Convert to (C/F/K): ").strip()

        result = convert_temperature(value, from_unit, to_unit)
        print(f"{value}°{from_unit.upper()} = {result:.2f}°{to_unit.upper()}")
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
