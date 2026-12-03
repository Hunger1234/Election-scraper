# Election Scraper

A Python program that downloads the results of the 2017 Czech parliamentary election for every municipality in a chosen district and saves them to a CSV file. Created as the third project of the Engeto Online Python Academy.

## Features

- Downloads results for all municipalities in one district from the official Czech election website
- Collects the number of registered voters, issued envelopes and valid votes for each municipality
- Collects the votes for every political party, with party names as column headers
- Cleans the numbers (removes spaces used as thousand separators) so they can be used directly in Excel or pandas
- Checks the input and explains what went wrong if the URL or file name is not valid

## Requirements

Python 3.8 or newer and the libraries listed in `requirements.txt`. Using a virtual environment is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate        # on Windows use .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run the program with two arguments, the URL of a district and the name of the output CSV file.

```bash
python main.py "<district URL>" <output_file.csv>
```

To get the district URL, open the classic results page at https://volby.gov.cz/pls/ps2017nss/ps3?xjazyk=CZ and click **X** in the "Výběr obce" column next to the district you want. Keep the URL in quotes, because it contains `&` characters.

Addresses from the new volby.cz app (containing `/app/`) are not supported, because that site loads its data with JavaScript.

### Example

```bash
python main.py "https://volby.gov.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2107" results_Mlada_Boleslav.csv
```

```
Fetching data from URL: https://volby.gov.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2107
Data successfully saved to results_Mlada_Boleslav.csv.
Program completed successfully.
```

## Output

The CSV file uses a semicolon as the separator and UTF-8 encoding, so it opens correctly in Excel. Each row is one municipality.

| Column | Meaning |
|---|---|
| Code | municipality code |
| Location | municipality name |
| Registered | number of registered voters |
| Envelopes | number of issued envelopes |
| Valid | number of valid votes |
| Party columns | number of votes for each political party |

Example of the first rows (only the first three party columns shown)

```
Code;Location;Registered;Envelopes;Valid;Občanská demokratická strana;Řád národa - Vlastenecká unie;CESTA ODPOVĚDNÉ SPOLEČNOSTI;...
535427;Bakov nad Jizerou;3922;2551;2539;285;3;3;...
535443;Bělá pod Bezdězem;3805;2219;2204;215;2;0;...
```
