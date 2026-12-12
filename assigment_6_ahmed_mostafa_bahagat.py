INPUT_FILE = "contacts_raw.txt"
CLEAN_FILE = "contacts_clean.txt"
REJECTED_FILE = "contacts_rejected.txt"
VALID_PREFIXES = ("010", "011", "012", "015")
VALID_EXTENSIONS = (".com", ".eg")


def normalize_spaces(text):
    """Remove leading/trailing spaces and collapse repeated spaces."""
    return " ".join(text.split())


def clean_name(name):
    name = normalize_spaces(name)
    # Title case only for English names (Arabic has no letter case)
    if name.isascii():
        name = name.title()
    return name


def clean_phone(phone):
    phone = phone.strip().replace(" ", "")
    if phone.startswith("+20"):
        phone = "0" + phone[3:]
    return phone


def clean_email(email):
    return email.strip().replace(" ", "")


def read_records(filename):
    records = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) != 3:
                parts += [""] * (3 - len(parts))
            name, phone, email = parts[0], parts[1], parts[2]
            records.append((name, phone, email))
    return records


def validate_phone(phone):
    reasons = []
    if len(phone) != 11:
        reasons.append("Invalid phone number length")
    if not phone.isdigit():
        reasons.append("Phone number contains non-digit characters")
    if not phone.startswith(VALID_PREFIXES):
        reasons.append("Invalid phone number prefix")
    return reasons


def validate_email(email):
    reasons = []
    if email.count("@") != 1:
        reasons.append("Invalid email address")
    if not email.endswith(VALID_EXTENSIONS):
        reasons.append("Invalid email extension")
    return reasons


def process_records(records):
    valid, rejected = [], []
    for raw_name, raw_phone, raw_email in records:
        name = clean_name(raw_name)
        phone = clean_phone(raw_phone)
        email = clean_email(raw_email)
        reasons = validate_phone(phone) + validate_email(email)
        if reasons:
            rejected.append((name, phone, email, reasons))
        else:
            valid.append((name, phone, email))
    return valid, rejected


def write_valid(filename, valid):
    with open(filename, "w", encoding="utf-8") as file:
        for name, phone, email in valid:
            file.write(f"{name};{phone};{email}\n")


def write_rejected(filename, rejected):
    with open(filename, "w", encoding="utf-8") as file:
        for name, phone, email, reasons in rejected:
            file.write(f"{name};{phone};{email};{' | '.join(reasons)}\n")


def main():
    records = read_records(INPUT_FILE)
    valid, rejected = process_records(records)
    write_valid(CLEAN_FILE, valid)
    write_rejected(REJECTED_FILE, rejected)
    print(f"Total: {len(records)} | Valid: {len(valid)} | Rejected: {len(rejected)}")


if __name__ == "__main__":
    main()