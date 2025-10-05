from currency.service import (get_currency_rates, convert_currency, validate_currency_code)
from currency.response import CurrencyResponse, InputData, ErrorResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(['POST'])
def post_currency(request):
    # Parse and validate input data and return output
    input = InputData(**request.data)

    if not validate_currency_code(input.old_currency):
        error_response = ErrorResponse(error="Invalid old currency code.")
        return Response(error_response.dict(), status=400)

    try:
        currency_rates = get_currency_rates(input.old_currency, input.new_currency)
    except Exception as e:
        error_response = ErrorResponse(error=str(e))
        return Response(error_response.dict(), status=400)


    new_value = convert_currency(input.value, input.old_currency, input.new_currency)
    currency_response = CurrencyResponse(
        symbol=input.new_currency,
        exchange_rate=currency_rates,
        old_value=input.value,
        new_value=new_value
    )

    return Response(currency_response.dict(), status=200)
