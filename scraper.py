import re
import time
import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE_URL = "https://www.keralauniversity.ac.in/affiliated-colleges"
DETAIL_URL = "https://www.keralauniversity.ac.in/affiliated-college-details"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/137.0.0.0 Safari/537.36"
    )
}


def get_listing_page(session):
    response = session.get(
        BASE_URL,
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()
    return response.text


def extract_college_ids(html):
    soup = BeautifulSoup(html, "html.parser")

    colleges = []

    for card in soup.select("div.school-list-item"):

        name_tag = card.select_one("h4 a")
        if not name_tag:
            continue

        college_name = name_tag.get_text(strip=True)

        college_input = card.select_one(
            "input[name='collegeCol']"
        )

        if not college_input:
            continue

        college_id = college_input.get("value")

        colleges.append({
            "college_name": college_name,
            "college_id": college_id
        })

    return colleges


def fetch_detail_page(session, college_id):
    payload = {
        "collegeCol": college_id
    }

    response = session.post(
        DETAIL_URL,
        data=payload,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()

    return response.text


def extract_college_details(html):
    soup = BeautifulSoup(html, "html.parser")

    data = {
        "college_name": "",
        "district": "",
        "established_year": "",
        "college_type": "",
        "address": "",
        "phone": "",
        "email": "",
        "website": "",
        "courses_offered": ""
    }

    title = soup.select_one("h2")

    if title:
        data["college_name"] = title.get_text(strip=True)

    info = soup.select_one(
        "p[style*='font-weight:bold']"
    )

    if info:
        info_text = info.get_text(
            " ",
            strip=True
        )

        parts = [
            p.strip()
            for p in info_text.split("|")
        ]

        if len(parts) >= 1:
            data["district"] = parts[0]

        if len(parts) >= 2:
            year = re.sub(
                r"[^0-9]",
                "",
                parts[1]
            )
            data["established_year"] = year

        if len(parts) >= 3:
            data["college_type"] = parts[2]

    span = soup.find("span")

    if span:

        text = span.get_text(
            "\n",
            strip=True
        )

        address_match = re.search(
            r"Contact Address\s*:\s*(.*?)(?:Contact No)",
            text,
            re.S
        )

        if address_match:
            data["address"] = " ".join(
                address_match.group(1).split()
            )

        phone_match = re.search(
            r"Contact No\s*:\s*(.*?)(?:Email)",
            text,
            re.S
        )

        if phone_match:
            data["phone"] = " ".join(
                phone_match.group(1).split()
            )

        email_match = re.search(
            r"Email\s*:\s*([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
            text
        )

        if email_match:
            data["email"] = email_match.group(1)

    web_match = soup.find("a",href=lambda x: x and x.startswith("http"))

    if web_match:
        data["website"] = web_match["href"]

    page_text = soup.get_text(
        "\n",
        strip=True
    )

    courses_match = re.search(
        r"Courses Offered\s*:(.*?)(?:Details of all courses under University of Kerala)",
        page_text,
        re.S
    )

    if courses_match:
        data["courses_offered"] = " ".join(
            courses_match.group(1).split()
        )

    return data


def main():

    session = requests.Session()

    print("Fetching college list...")

    listing_html = get_listing_page(session)

    colleges = extract_college_ids(
        listing_html
    )

    print(
        f"Found {len(colleges)} colleges"
    )

    all_data = []

    for idx, college in enumerate(
        colleges,
        start=1
    ):

        try:

            print(
                f"[{idx}/{len(colleges)}] "
                f"{college['college_name']}"
            )

            detail_html = fetch_detail_page(
                session,
                college["college_id"]
            )

            details = extract_college_details(
                detail_html
            )

            all_data.append(details)

            time.sleep(1)

        except Exception as e:

            print(
                f"Error processing "
                f"{college['college_name']}: {e}"
            )

    df = pd.DataFrame(all_data)

    output_file = (
        "kerala_university_colleges.csv"
    )

    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print(
        f"\nSaved {len(df)} records "
        f"to {output_file}"
    )

    print(df.head())


if __name__ == "__main__":
    main()