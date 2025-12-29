def number_to_text(value) -> str:

    start_numbers = [
        "",
        "One",
        "Two",
        "Three",
        "Four",
        "Five",
        "Six",
        "Seven",
        "Eight",
        "Nine",
        "Ten",
        "Eleven",
        "Twelve",
        "Thirteen",
        "Fourteen",
        "Fifteen",
        "Sixteen",
        "Seventeen",
        "Eighteen",
        "Nineteen",
    ]
    tens_words = [
        "",
        "",
        "Twenty",
        "Thirty",
        "Forty",
        "Fifty",
        "Sixty",
        "Seventy",
        "Eighty",
        "Ninety",
    ]

    def convert_less_than_hundred(num):

        if num < 20:
            return start_numbers[num]
        tens = num // 10
        ones = num % 10
        if ones == 0:
            return tens_words[tens]
        else:
            return tens_words[tens] + " " + start_numbers[ones]

    def convert_less_than_thousand(num):

        if num < 100:
            return convert_less_than_hundred(num)
        hundreds = num // 100
        remainder = num % 100
        if remainder == 0:
            return start_numbers[hundreds] + " Hundred"
        else:
            return (
                start_numbers[hundreds]
                + " Hundred "
                + convert_less_than_hundred(remainder)
            )

    whole_part = int(value)
    decimal_part = round((value - whole_part) * 100)
    if whole_part == 0 and decimal_part == 0:
        return "Zero"
    result = []
    if whole_part > 0:
        if whole_part >= 1000:
            thousands = whole_part // 1000
            remaining = whole_part % 1000
            if remaining == 0:
                result.append(convert_less_than_thousand(thousands) + "Thousand")
            else:
                result.append(
                    convert_less_than_thousand(thousands)
                    + " Thousand "
                    + convert_less_than_thousand(remaining)
                )
        else:
            result.append(convert_less_than_thousand(whole_part))
    if decimal_part > 0:
        if result:
            result.append("and")
        result.append(f"{decimal_part:02d}/100")
    return " ".join(result)
