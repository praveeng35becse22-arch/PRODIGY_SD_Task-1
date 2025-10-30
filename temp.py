def convert_temperature():
    print("Temperature Converter")
    print("---------------------")
    
    
    value = float(input("Enter the temperature value: "))
    unit = input("Enter the unit (C, F, or K): ").strip().upper()
    
    
    if unit == "C":
        celsius = value
        fahrenheit = (celsius * 9/5) + 32
        kelvin = celsius + 273.15
    elif unit == "F":
        fahrenheit = value
        celsius = (fahrenheit - 32) * 5/9
        kelvin = celsius + 273.15
    elif unit == "K":
        kelvin = value
        celsius = kelvin - 273.15
        fahrenheit = (celsius * 9/5) + 32
    else:
        print("Invalid unit entered. Please use 'C', 'F', or 'K'.")
        return
    
    
    print("\nConverted Temperatures:")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin: {kelvin:.2f} K")



if __name__ == "__main__":
    convert_temperature()
