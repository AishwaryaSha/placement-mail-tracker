from datetime import datetime
from dateutil.parser import parse

NONE_VALUES = {
    "",
    "none",
    "null",
    "n/a",
    "na",
    "not applicable",
    "-"
}

COMPANY_ALIASES = {
    "amazon india": "Amazon",
    "amazon development centre india": "Amazon",
    "amazon development center india": "Amazon",
    "infosys limited": "Infosys",
    "tata consultancy services": "TCS",
}


def normalize_text(value):
    if value is None:
        return None

    if not isinstance(value, str):
        return value

    value = value.strip()

    if value.lower() in NONE_VALUES:
        return None

    return value


def normalize_company(company):
    company = normalize_text(company)

    if company is None:
        return None

    key = company.lower()

    return COMPANY_ALIASES.get(key, company)


def normalize_date(date_string):
    date_string = normalize_text(date_string)

    if date_string is None:
        return None

    try:
        dt = parse(date_string, fuzzy=True)
        return dt.strftime("%Y-%m-%d %H:%M")
    except Exception:
        return date_string


def normalize_branches(branches):

    if branches is None:
        return []

    if isinstance(branches, str):
        branches = [branches]

    cleaned = []

    for branch in branches:

        branch = normalize_text(branch)

        if branch:
            cleaned.append(branch)

    return sorted(list(set(cleaned)))


def normalize_category(category):

    category = normalize_text(category)

    if category is None:
        return "placement"

    category = category.lower()

    if "hack" in category:
        return "hackathon"

    return "placement"


def is_expired(deadline):

    if deadline is None:
        return False

    try:

        dt = datetime.strptime(
            deadline,
            "%Y-%m-%d %H:%M"
        )

        return dt < datetime.now()

    except Exception:
        return False


def normalize_json(data):

    deadline = normalize_date(
        data.get("deadline")
    )

    return {

        "company": normalize_company(
            data.get("company")
        ),

        "category": normalize_category(
            data.get("category")
        ),

        "title": normalize_text(
            data.get("title")
        ),

        "role": normalize_text(
            data.get("role")
        ),

        "deadline": deadline,

        "oa_date": normalize_date(
            data.get("oa_date")
        ),

        "interview_date": normalize_date(
            data.get("interview_date")
        ),

        "ctc": normalize_text(
            data.get("ctc")
        ),

        "location": normalize_text(
            data.get("location")
        ),

        "cgpa_cutoff": normalize_text(
            data.get("cgpa_cutoff")
        ),

        "eligible_branches": normalize_branches(
            data.get("eligible_branches")
        ),

        "registration_link": normalize_text(
            data.get("registration_link")
        ),

        "summary": normalize_text(
            data.get("summary")
        ),

        "is_expired": is_expired(deadline)
    }