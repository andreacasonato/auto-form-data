# Form Filler

Copies personal info fields to your clipboard on demand. No more typing the same email, phone, or address into forms.

## Setup

1. Install the dependency:
```bash
pip3 install pyperclip
```

2. Create your personal data file:
```bash
touch data.json
```

3. Fill it with your info:
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@example.com",
  "phone": "098 765 432",
  "address": "Street Address 00",
  "city": "Los Angeles",
  "country": "USA",
  "website": "https://website.com"
}
```

Note: `data.json` is intentionally excluded from this repo. Create it locally with your own data.

## Usage

```bash
python3 form.py <field>
python3 form.py --list
```

## Example

```bash
python3 form.py email      # copies your email
python3 form.py phone      # copies your phone number
python3 form.py --list     # shows all available fields
```
