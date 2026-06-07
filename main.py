from prospeo import search_people
from enrich import enrich_person
from brevo import send_email

domain = input("Enter company domain: ")

results = search_people(domain)

if not results:
    print("No leads found.")
    exit()

display_results = results[:5]

for i, person in enumerate(display_results, start=1):
    print(f"\nLead {i}")
    print("Name:", person["person"]["full_name"])
    print("Title:", person["person"]["current_job_title"])
    print("ID:", person["person"]["person_id"])

try:
    choice = int(input("\nSelect lead number: "))

    if choice < 1 or choice > len(display_results):
        print("Invalid selection.")
        exit()

except ValueError:
    print("Please enter a valid number.")
    exit()

selected = display_results[choice - 1]

person_id = selected["person"]["person_id"]

email = enrich_person(person_id)

if not email:
    print("Email not found.")
    exit()

print("\nSelected Lead:")
print(selected["person"]["full_name"])
print("Email:", email)

status = send_email(
    email,
    selected["person"]["full_name"]
)

print("Email Status:", status)