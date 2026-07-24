# ==============================================================
#          Real-Time Weather & Currency Data Fetcher
# --------------------------------------------------------------
# File Name : data_fetcher.py
#
# Description:
# This program fetches real-time weather information and
# currency exchange rates using public APIs. It also allows
# users to save the latest fetched data into a JSON file
# and view the previously saved data.
#
# Assignment:
# Real-Time Weather & Currency Data Fetcher
#
# ==============================================================


# ==============================================================
#               Import Required Modules
# ==============================================================

import json
import os
from datetime import datetime

import requests


# ==============================================================
#                     Global Constants
# ==============================================================

WEATHER_API_URL = "https://wttr.in/{}?format=j1"

CURRENCY_API_URL = "https://open.er-api.com/v6/latest/{}"

JSON_FILE_NAME = "data.json"


# ==============================================================
#                      Global Variable
# ==============================================================

latest_data = None


# ==============================================================
#                    Weather Function
# ==============================================================

def weather():
    """
    Fetch and display the current weather information
    of a user specified city.
    """

    global latest_data

    print("\n========== Current Weather ==========\n")

    city = input("Enter city name: ").strip()

    # ----------------------------------------------------------
    #                   Input Validation
    # ----------------------------------------------------------

    if city == "":
        print("\nCity name cannot be empty.")
        return

    api_url = WEATHER_API_URL.format(city)

    # ----------------------------------------------------------
    #                     Request Weather API
    # ----------------------------------------------------------

    try:

        response = requests.get(
            api_url,
            timeout=15
        )

        response.raise_for_status()

    except requests.exceptions.Timeout:

        print("\nRequest timed out.")
        return

    except requests.exceptions.ConnectionError:

        print("\nInternet connection failed.")
        return

    except requests.exceptions.HTTPError:

        print("\nUnable to retrieve weather information.")
        return

    except requests.exceptions.RequestException:

        print("\nWeather API request failed.")
        return

    # ----------------------------------------------------------
    #                Convert Response to JSON
    # ----------------------------------------------------------

    try:

        weather_data = response.json()

    except ValueError:

        print("\nInvalid weather data received.")

        return

    # ----------------------------------------------------------
    #                    Verify API Structure
    # ----------------------------------------------------------

    if "current_condition" not in weather_data:

        print("\nWeather information is unavailable.")

        return

    try:

        current = weather_data["current_condition"][0]

        # ----------------------------------------------------------
        #                Read Weather Information
        # ----------------------------------------------------------

        temperature = int(current["temp_C"])

        humidity = int(current["humidity"])

        wind_speed = current["windspeedKmph"]

        condition = current["weatherDesc"][0]["value"]

        # ----------------------------------------------------------
        #            Try to Get City Name from API
        # ----------------------------------------------------------

        city_name = city.title()


    except (KeyError, IndexError, TypeError, ValueError):

        print("\nUnable to process weather information.")

        return

    # ----------------------------------------------------------
    #                 Current Date & Time
    # ----------------------------------------------------------

    fetched_time = datetime.now()

    display_time = fetched_time.strftime(
        "%d-%m-%Y %I:%M %p"
    )

    save_time = fetched_time.strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # ----------------------------------------------------------
    #                Display Weather Report
    # ----------------------------------------------------------

    print("\n------ Weather Report ------")

    print(f"City: {city_name}")

    print(f"Temperature: {temperature}°C")

    print(f"Humidity: {humidity}%")

    print(f"Wind Speed: {wind_speed} km/h")

    print(f"Condition: {condition}")

    print(f"Fetched At: {display_time}")

    print("----------------------------")

    # ----------------------------------------------------------
    #               Store Latest Weather Data
    # ----------------------------------------------------------

    latest_data = {

        "type": "weather",

        "city": city_name,

        "temperature": temperature,

        "humidity": humidity,

        "condition": condition,

        "time": save_time

    }

# ==============================================================
#               Currency Exchange Rate Function
# ==============================================================

def currency():
    """
    Fetch and display the exchange rate between
    two currencies entered by the user.
    """

    global latest_data

    print("\n========== Currency Exchange Rate ==========\n")

    # ----------------------------------------------------------
    #                      User Input
    # ----------------------------------------------------------

    base_currency = input("Base Currency: ").strip().upper()
    target_currency = input("Target Currency: ").strip().upper()

    # ----------------------------------------------------------
    #                     Input Validation
    # ----------------------------------------------------------

    if base_currency == "":
        print("\nBase Currency cannot be empty.")
        return

    if target_currency == "":
        print("\nTarget Currency cannot be empty.")
        return

    if len(base_currency) != 3 or not base_currency.isalpha():
        print("\nInvalid Base Currency Code.")
        return

    if len(target_currency) != 3 or not target_currency.isalpha():
        print("\nInvalid Target Currency Code.")
        return

    api_url = CURRENCY_API_URL.format(base_currency)

    # ----------------------------------------------------------
    #                 Request Currency API
    # ----------------------------------------------------------

    try:

        response = requests.get(
            api_url,
            timeout=15
        )

        response.raise_for_status()

    except requests.exceptions.Timeout:

        print("\nRequest timed out.")
        return

    except requests.exceptions.ConnectionError:

        print("\nInternet connection failed.")
        return

    except requests.exceptions.HTTPError:

        print("\nUnable to retrieve exchange rate.")
        return

    except requests.exceptions.RequestException:

        print("\nCurrency API request failed.")
        return

    # ----------------------------------------------------------
    #              Convert API Response to JSON
    # ----------------------------------------------------------

    try:

        currency_data = response.json()

    except ValueError:

        print("\nInvalid response received from Currency API.")

        return

    # ----------------------------------------------------------
    #                 Validate API Response
    # ----------------------------------------------------------

    if currency_data.get("result") != "success":

        print("\nInvalid Base Currency.")

        return

    rates = currency_data.get("rates")

    if not isinstance(rates, dict):

        print("\nExchange rate data is unavailable.")

        return

    if target_currency not in rates:

        print("\nInvalid Target Currency.")

        return

    # ----------------------------------------------------------
    #                  Read Exchange Rate
    # ----------------------------------------------------------

    try:

        exchange_rate = float(rates[target_currency])

    except (TypeError, ValueError):

        print("\nUnable to process exchange rate.")

        return

    # ----------------------------------------------------------
    #               Current Date & Time
    # ----------------------------------------------------------

    fetched_time = datetime.now()

    display_time = fetched_time.strftime(
        "%d-%m-%Y %I:%M %p"
    )

    save_time = fetched_time.strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # ----------------------------------------------------------
    #                       Display Result
    # ----------------------------------------------------------

    print("\n------ Currency Exchange ------")

    print(
        f"1 {base_currency} = "
        f"{exchange_rate:.2f} {target_currency}"
    )

    print(f"Fetched At: {display_time}")

    print("-------------------------------")

    # ----------------------------------------------------------
    #             Store Latest Currency Data
    # ----------------------------------------------------------

    latest_data = {

        "type": "currency",

        "base": base_currency,

        "target": target_currency,

        "rate": round(exchange_rate, 2),

        "time": save_time

    }

# ==============================================================
#              Save Latest Result to JSON File
# ==============================================================

def save_json():
    """
    Save the latest fetched weather or currency data
    into data.json.
    """

    global latest_data

    # ----------------------------------------------------------
    #                Check Whether Data Exists
    # ----------------------------------------------------------

    if latest_data is None:

        print("\nNo data available to save.")

        print("Please fetch Weather or Currency data first.")

        return

    # ----------------------------------------------------------
    #                   Save JSON File
    # ----------------------------------------------------------

    try:

        with open(
            JSON_FILE_NAME,
            "w",
            encoding="utf-8"
        ) as json_file:

            json.dump(

                latest_data,

                json_file,

                indent=4,

                ensure_ascii=False

            )

        print("\nLatest data saved successfully.")

        print(f"File Name : {JSON_FILE_NAME}")

    except PermissionError:

        print("\nPermission denied while saving the file.")

    except OSError:

        print("\nUnable to save the JSON file.")

    except Exception as error:

        print("\nUnexpected Error:")

        print(error)


# ==============================================================
#              View Previously Saved JSON Data
# ==============================================================

def view_json():
    """
    Display the last saved weather or currency data.
    """

    # ----------------------------------------------------------
    #               Check Whether File Exists
    # ----------------------------------------------------------

    if not os.path.exists(JSON_FILE_NAME):

        print("\nNo saved data found.")

        return

    # ----------------------------------------------------------
    #                    Read JSON File
    # ----------------------------------------------------------

    try:

        with open(
            JSON_FILE_NAME,
            "r",
            encoding="utf-8"
        ) as json_file:

            saved_data = json.load(json_file)

    except json.JSONDecodeError:

        print("\nSaved JSON file is corrupted.")

        return

    except PermissionError:

        print("\nPermission denied while reading the file.")

        return

    except OSError:

        print("\nUnable to read the JSON file.")

        return

    except Exception as error:

        print("\nUnexpected Error:")

        print(error)

        return

    # ----------------------------------------------------------
    #                  Display Saved Data
    # ----------------------------------------------------------

    print("\n========== Last Saved Data ==========")

    data_type = saved_data.get("type")

    # ----------------------------------------------------------
    #                      Weather Data
    # ----------------------------------------------------------

    if data_type == "weather":

        print("Type          : Weather")

        print(f"City          : {saved_data.get('city')}")

        print(
            f"Temperature   : "
            f"{saved_data.get('temperature')}°C"
        )

        print(
            f"Humidity      : "
            f"{saved_data.get('humidity')}%"
        )

        print(
            f"Condition     : "
            f"{saved_data.get('condition')}"
        )

        print(
            f"Saved Time    : "
            f"{saved_data.get('time')}"
        )

    # ----------------------------------------------------------
    #                     Currency Data
    # ----------------------------------------------------------

    elif data_type == "currency":

        print("Type          : Currency")

        print(f"Base          : {saved_data.get('base')}")

        print(f"Target        : {saved_data.get('target')}")

        print(f"Rate          : {saved_data.get('rate')}")

        print(f"Saved Time    : {saved_data.get('time')}")

    # ----------------------------------------------------------
    #                      Unknown Data
    # ----------------------------------------------------------

    else:

        print("Unknown data format.")

    print("====================================")

# ==============================================================
#                         Main Menu
# ==============================================================

def main_menu():
    """
    Display the main menu and execute
    the selected option.
    """

    while True:


        print("+" + "-" * 63 + "+")
        print("|           Real-Time Weather & Currency Data Fetcher           |")
        print("|                  Developed by MD. RIPON MIAH                  |")
        print("+" + "-" * 63 + "+")

        print("\n========== Data Fetcher ==========")
        print("1. Current Weather")
        print("2. Currency Exchange Rate")
        print("3. Save Result to JSON File")
        print("4. View Previous Saved Data")
        print("5. Exit")
        print("==================================")

        choice = input("Enter your choice: ").strip()

        # ----------------------------------------------------------
        #                    Option 1 : Weather
        # ----------------------------------------------------------

        if choice == "1":

            weather()

        # ----------------------------------------------------------
        #                   Option 2 : Currency
        # ----------------------------------------------------------

        elif choice == "2":

            currency()

        # ----------------------------------------------------------
        #                 Option 3 : Save JSON
        # ----------------------------------------------------------

        elif choice == "3":

            save_json()

        # ----------------------------------------------------------
        #                    Option 4 : View JSON
        # ----------------------------------------------------------

        elif choice == "4":

            view_json()

        # ----------------------------------------------------------
        #                      Option 5 : Exit
        # ----------------------------------------------------------

        elif choice == "5":

           print("\n==================================================")
           print("        🎉 Thank You for Using Data Fetcher 🎉")
           print("--------------------------------------------------")
           print("             ✔ Weather Information")
           print("             ✔ Currency Exchange Rate")
           print("             ✔ JSON Data Management")
           print("--------------------------------------------------")
           print("         Program Closed Successfully. ✅")
           print("             Have a Great Day! 😊")
           print("==================================================")

           break

        # ----------------------------------------------------------
        #                        Invalid Choice
        # ----------------------------------------------------------

        else:

            print("\nInvalid Choice!")

            print("Please enter a number between 1 and 5.")


# ==============================================================
#                   Program Starts Here
# ==============================================================

if __name__ == "__main__":

    main_menu()