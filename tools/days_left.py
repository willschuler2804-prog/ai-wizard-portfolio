"""Print how many days are left until the end of the learning path."""

from datetime import date

TARGET = date(2027, 8, 8)


def days_left_message(today):
    target_text = f"{TARGET:%B} {TARGET.day}, {TARGET.year}"
    days = (TARGET - today).days
    unit = "day" if abs(days) == 1 else "days"

    if days > 0:
        return f"{days} {unit} left until {target_text}"
    if days == 0:
        return f"Today is {target_text}!"
    return f"{target_text} was {-days} {unit} ago"


if __name__ == "__main__":
    print(days_left_message(date.today()))
