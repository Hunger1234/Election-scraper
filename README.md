# My Project
This is a 3rd project by Engeto Online Python Academy

# Program description 
Program scrapes election results from the official Czech election website (https://www.volby.cz) and exports the data into a CSV file. 

# Requirments & library install
Python 3.8 or higher and as for libraries see atached file: requirments.txt.
Installing virtual enviroment prior to library instalation is highely recomended. 

$ pip3 --version                    # verifies manager version
$ pip3 install -r requirements.txt  # installs libraries 

# Usage & argument rules 
Run the program from the command line with two arguments:
	1.	The URL of the district/territorial unit you want to scrape.
	2.	The name of the output CSV file

The first argument must be a valid URL from https://www.volby.cz/pls/ps2017nss/.
The second argument must end with .csv.
If arguments are missing or incorrect, the program will display an error and exit.

Template for the correct input:
    python main.py <"The-URL-of-the-district/territorial-unit-you-want-to-scrape"> <"name-of-the-output-file.csv">

# Output 
The resulting CSV file will contain:
    Code – municipality code
    Location – municipality name
    Registered – number of registered voters
    Envelopes – number of issued envelopes
    Valid – number of valid votes
    Votes for each party – number of valid votes for each political party

# Example of a run 
Results of district/territorial unit Mladá Boleslav
Arguments:
    1. https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2107
    2. results_Mlada_Boleslav.csv

Imput:
    python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2107" results_Mlada_Boleslav.csv

Scraping process:
    Fetching data from URL: https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2107
    Data successfully saved to results_Mlada_Boleslav.csv.
    Program completed successfully.

Partial output:
    Code;Location;Registered;Envelopes;Valid;Občanská demokratická strana; ...
    535427;Bakov nad Jizerou;3922;2551;2539;285; ...
    535443;Bělá pod Bezdězem;3805;2219;2204;215; ...
    535451;Benátky nad Jizerou;5596;3269;3254;533; ...
    ...
