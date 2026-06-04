import requests

while True:
    print("\n=== Fact Generator ===")
    print("1. General Fact")
    print("2. Technology Fact")
    print("3. History Fact")
    print("4. Science Fact")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        url = "https://uselessfacts.jsph.pl/random.json?language=en"
    elif choice == "2":
        url = "https://uselessfacts.jsph.pl/category/Technology.json?language=en"
    elif choice == "3":
        url = "https://uselessfacts.jsph.pl/category/History.json?language=en"
    elif choice == "4":
        url = "https://uselessfacts.jsph.pl/category/Science.json?language=en"
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
        continue

    try:
        response = requests.get(url)
        response.raise_for_status()

        fact_data = response.json()
        print("\nFact:")
        print(fact_data["text"])

    except requests.exceptions.RequestException as e:
        print("Error fetching fact:", e)

    again = input("\nWould you like another fact? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break