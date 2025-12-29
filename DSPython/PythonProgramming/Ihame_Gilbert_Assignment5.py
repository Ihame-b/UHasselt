def number_to_text(value) -> str:
    ones_teens_numbers = [
        "", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
        "Seventeen", "Eighteen", "Nineteen"
    ]
    tens_text = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

    def convert_less_than_hundred(num):
        if num < 20:
            return ones_teens_numbers[num]
        tens = num // 10
        ones = num % 10
        return tens_text[tens] if ones == 0 else tens_text[tens] + " " + ones_teens_numbers[ones]

    def convert_less_than_thousand(num):
        if num < 100:
            return convert_less_than_hundred(num)
        hundreds = num // 100
        remainder = num % 100
        return (ones_teens_numbers[hundreds] + " Hundred" if remainder == 0
                else ones_teens_numbers[hundreds] + " Hundred " + convert_less_than_hundred(remainder))

    whole_part = int(value)
    decimal_numbers = round((value - whole_part) * 100)

    if whole_part == 0 and decimal_numbers == 0:
        return "Zero"

    result = []
    if whole_part > 0:
        if whole_part >= 1000:
            thousands = whole_part // 1000
            remaining = whole_part % 1000
            result.append(
                convert_less_than_thousand(thousands) + ("Thousand" if remaining == 0
                                                         else " Thousand " + convert_less_than_thousand(remaining))
            )
        else:
            result.append(convert_less_than_thousand(whole_part))

    if decimal_numbers > 0:
        if result:
            result.append("and")
        result.append(f"{decimal_numbers:02d}/100")

    return " ".join(result)
