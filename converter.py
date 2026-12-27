def km_to_miles(km):
  return km * 0.621371


def miles_to_km(miles):
  return miles / 0.621371


def kg_to_pounds(kg):
  return kg * 2.20462


def pounds_to_kg(lbs):
  return lbs / 2.20462


def celsius_to_fahrenheit(c):
  return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
  return (f - 32) * 5 / 9


def read_number(msg):
  while True:
    text = input(msg).strip()
    if text == "":
      print("Please enter a value, can't leave this blank.")
      continue
    try:
      return float(text)
    except ValueError:
      print("That is not a number. Try again.")


while True:
  print("\n=== Unit Converter ===")
  print("1) km to miles")
  print("2) miles to km")
  print("3) kg to pounds")
  print("4) pounds to kg")
  print("5) °C to °F")
  print("6) °F to °C")
  print("0) Exit")

  choice = input("Choose: ").strip()

  if choice == "0":
    print("Exiting...")
    break
  elif choice == "1":
    n = read_number("Distance in km: ")
    print(f"{n:.2f} km = {km_to_miles(n):.2f} miles")
  elif choice == "2":
    n = read_number("Distance in miles: ")
    print(f"{n:.2f} miles = {miles_to_km(n):.2f} km")
  elif choice == "3":
    n = read_number("Weight in kg: ")
    print(f"{n:.2f} kg = {kg_to_pounds(n):.2f} pounds")
  elif choice == "4":
    n = read_number("Weight in pounds: ")
    print(f"{n:.2f} pounds = {pounds_to_kg(n):.2f} kg")
  elif choice == "5":
    n = read_number("Temperature in °C: ")
    print(f"{n:.2f} °C = {celsius_to_fahrenheit(n):.2f} °F")
  elif choice == "6":
    n = read_number("Temperature in °F: ")
    print(f"{n:.2f} °F = {fahrenheit_to_celsius(n):.2f} °C")
  else:
    print("Invalid option, pick a number from 0 to 6.")