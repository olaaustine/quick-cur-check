from pyexpat.errors import messages

from openai import OpenAI
import re
from decimal import Decimal, ROUND_HALF_UP


def get_currency_rates(old_cur: str, new_cur: str) -> Decimal | None:
    # This function would be used to fetch currency rates using openai
    client = OpenAI(api_key="settings.OPENAI_API_KEY")

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages = [
            {"role": "system", "content": "You are a helpful assistant that helps people find information."},
            {"role": "user", "content": f"Get currency rates for {old_cur} to {new_cur}, just give me a value. The response should be only a number."}
        ]
    )

    content = response.choices[0].message.content.strip()
    match = re.search(r"\d+(\.\d+)?", content)
    if not match:
        raise ValueError("No valid currency rate found in response")
    return Decimal(match.group())

def convert_currency(old_value: int, old_cur: str, new_cur: str) -> Decimal:
    rate = get_currency_rates(old_cur, new_cur)

    new_value = Decimal(old_value) * rate

    return new_value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

def validate_currency_code(currency_code: str) -> bool:
    valid_currency_codes = ['USD', 'EUR', 'GBP', 'JPY', 'AUD', 'CAD', 'CHF', 'CNY', 'SEK', 'NZD']
    return currency_code in valid_currency_codes


