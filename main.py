import csv
import sys
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

ALLOWED_URLS = (
    "https://volby.gov.cz/pls/ps2017nss/",
    "https://www.volby.cz/pls/ps2017nss/",
)

def main():
    """Main function to control the flow of the program."""
    argument_control()
    url = sys.argv[1]
    file = sys.argv[2]
    soup_one = get_response(url)
    results, header = municipality_links(soup_one, url)
    save_to_csv(results, header, file)
    print(f"Data successfully saved to {file}.\n"
          f"Program completed successfully.\n")


def argument_control():
    """Control the command line arguments."""
    if len(sys.argv) != 3:
        print("Improper argument entry.\nSee README.md for details and try again.")
        sys.exit(1)
    elif "/app/" in sys.argv[1]:
        print("This is the new volby.cz app, which cannot be scraped.\n"
              "Use a district page from https://volby.gov.cz/pls/ps2017nss/ps3?xjazyk=CZ instead.")
        sys.exit(1)
    elif not sys.argv[1].startswith(ALLOWED_URLS):
        print("Improper URL entry.\nSee README.md for details and try again.")
        sys.exit(1)
    elif not sys.argv[2].endswith(".csv"):
        print("Improper file name entry.\nSee README.md for details and try again.")
        sys.exit(1)
    else:
        print(f"Fetching data from URL: {sys.argv[1]}")


def get_response(url):
    """Get response from the URL."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def create_header(soup_two):
    """Create header for the CSV file."""
    header = ["Code", "Location", "Registered", "Envelopes", "Valid"]
    for political_party in soup_two.find_all("td", {"class": "overflow_name"}):
        header.append(political_party.text)
    return header


def municipality_links(soup_one, url):
    """Collect links to municipalities from the first page."""
    results = []
    header = []
    rows = soup_one.find_all("tr")
    for row in rows:
        code_cell = row.find("td", {"class": "cislo"})
        name_cell = row.find("td", {"class": "overflow_name"})

        if not code_cell or not name_cell:
            continue

        code = code_cell.text.strip()
        name = name_cell.text.strip()
        link = code_cell.a["href"]

        soup_two = get_response(urljoin(url, link))

        if not header:
            header = create_header(soup_two)

        numbers = collect_numbers(soup_two)
        line = [code, name] + numbers
        results.append(line)

    return results, header


def clean_data(number):
    """Clean the numbers by removing unwanted characters."""
    return number.replace("\xa0", "").replace(" ", "").strip()

def collect_votes(soup_two):
    """Collect votes for each political party."""
    data_votes = []
    tables = soup_two.find_all("table")
    for number in range(1, len(tables)):
        votes = soup_two.find_all(
            "td", {"headers": f"t{number}sa2 t{number}sb3"}
        )
        for each_vote in votes:
            data_votes.append(clean_data(each_vote.text))
    return data_votes

def collect_numbers(soup_two):
    """Collect numbers from the municipality page."""
    numbers = []
    registered = soup_two.find("td", {"headers": "sa2"}).text
    numbers.append(clean_data(registered))
    envelopes = soup_two.find("td", {"headers": "sa3"}).text
    numbers.append(clean_data(envelopes))
    valid = soup_two.find("td", {"headers": "sa6"}).text
    numbers.append(clean_data(valid))
    numbers.extend(collect_votes(soup_two))
    return numbers


def save_to_csv(results: list, header: list, file: str):
    """Save the collected data to a CSV file."""
    with open(file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";", dialect="excel")
        writer.writerow(header)
        writer.writerows(results)


if __name__ == "__main__":
    main()