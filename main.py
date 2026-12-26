
from pyscript import document, when

display = document.querySelector("#display")

A = None
operator = None
new_number = True
error = False


def format_number(number):
    if number == int(number):
        return str(int(number))
    return str(round(number, 10))


def clear_all():
    global A, operator, new_number, error

    A = None
    operator = None
    new_number = True
    error = False
    display.innerText = "0"


def button_clicked(value):
    global A, operator, new_number, error

    if error and value != "AC":
        clear_all()

    current = display.innerText

    if value == "AC":
        clear_all()

    elif value == "+/-":
        if current != "0":
            display.innerText = format_number(-float(current))

    elif value == "%":
        display.innerText = format_number(float(current) / 100)

    elif value == "√":
        number = float(current)

        if number < 0:
            display.innerText = "Error"
            error = True
        else:
            display.innerText = format_number(number ** 0.5)

    elif value in ["+", "-", "×", "÷"]:
        A = float(current)
        operator = value
        new_number = True

    elif value == "=":
        if operator is not None and A is not None:
            B = float(current)

            try:
                if operator == "+":
                    result = A + B
                elif operator == "-":
                    result = A - B
                elif operator == "×":
                    result = A * B
                elif operator == "÷":
                    result = A / B

                display.innerText = format_number(result)

            except ZeroDivisionError:
                display.innerText = "Error"
                error = True

            A = None
            operator = None
            new_number = True

    elif value == ".":
        if new_number:
            display.innerText = "0."
            new_number = False
        elif "." not in current:
            display.innerText += "."

    elif value in "0123456789":
        if new_number or current == "0":
            display.innerText = value
            new_number = False
        else:
            display.innerText += value


@when("click", ".key")
def handle_button(event):
    value = event.target.innerText
    button_clicked(value)
