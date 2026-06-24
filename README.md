# Kerala University Affiliated Colleges Web Scraping

A Python web scraping project that extracts information about affiliated colleges from the Kerala University website and stores the data in a structured CSV format.

## Project Overview

This project uses Python, Requests, BeautifulSoup, and Pandas to scrape affiliated college information from the Kerala University website.

The scraper performs a two-stage extraction process:

1. Scrapes the affiliated colleges listing page.
2. Visits each college's detail page using the college identifier.
3. Extracts detailed information for every college.
4. Saves the collected data as a CSV dataset.

## Features

* Extracts college names
* Extracts district information
* Extracts establishment year
* Extracts college type
* Extracts contact address
* Extracts phone numbers
* Extracts email addresses
* Extracts website URLs
* Extracts courses offered
* Exports clean CSV data

## Technologies Used

* Python 3
* Requests
* BeautifulSoup4
* Pandas
* Jupyter Notebook

## Project Structure

```text
Kerala_University_Web_Scraping/
│
├── scraper.py
├── Kerala_University_Web_Scraping.ipynb
├── kerala_university_colleges.csv
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Milan-TJ/Kerala_University_Web_Scraping.git
cd Kerala_University_Web_Scraping
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Required Packages

```bash
pip install requests
pip install beautifulsoup4
pip install pandas
pip install matplotlib
```

## Usage

Run the scraper:

```bash
python scraper.py
```

After successful execution, a CSV file will be generated:

```text
kerala_university_colleges.csv
```

## Dataset Fields

The generated dataset contains the following fields:

| Column           | Description                         |
| ---------------- | ----------------------------------- |
| college_name     | Name of the college                 |
| district         | District location                   |
| established_year | Year established                    |
| college_type     | Government / Aided / Self Financing |
| address          | Contact address                     |
| phone            | Contact numbers                     |
| email            | Email address                       |
| website          | Official website                    |
| courses_offered  | Available courses                   |

## Sample Output

| college_name                                        | district           | college_type   |
| --------------------------------------------------- | ------------------ | -------------- |
| A. J. College of Science and Technology, Thonnakkal | Thiruvananthapuram | Self Financing |

## Data Analysis

The accompanying Jupyter Notebook includes:

* Data loading
* Data cleaning
* Missing value analysis
* District-wise college distribution
* College type distribution
* Visualizations using Matplotlib

## Learning Outcomes

This project demonstrates:

* Web scraping using Requests and BeautifulSoup
* HTML parsing
* Form-based data extraction
* Data cleaning using Pandas
* Data visualization
* CSV data export

## Disclaimer

This project is intended for educational and learning purposes only. The scraped data belongs to Kerala University and is publicly available on their website.

## Author

**Milan T J**

GitHub: https://github.com/Milan-TJ
