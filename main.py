from flask import Flask, render_template, request
import math

app = Flask(__name__)

def format_number(num):
    if num.is_integer():
        return int(num)
    return num

@app.route('/', methods=['POST'])
def index():
    result = ""
    equation = ""

    if request.method == 'POST':
        try:
            a = float(request.form.get('a'))
            b = float(request.form.get('b'))
            c = float(request.form.get('c'))

            equation = f"{format_number(a)}x²"

            if b >= 0:
                equation += f" + {format_number(b)}x"
            elif b < 0:
                equation += f" - {format_number(abs(b))}x"

            if c >= 0:
                equation += f" + {format_number(c)}"
            elif c < 0:
                equation += f" - {format_number(abs(c))}"

            equation += " = 0"

            if a == 0:
                result = "Коэффициент a не должен быть равен 0"
            elif b == 0:
                d = format_number(b ** 2 - 4 * a * c)
                x = 0

                result = f"""
                Дискриминант: {d}<br>
                x = {x}
                """
            else:
                d = format_number(b ** 2 - 4 * a * c)

                if d > 0:
                    x1 = (-b + math.sqrt(d)) / (2 * a)
                    x2 = (-b - math.sqrt(d)) / (2 * a)

                    result = f"""
                    Дискриминант: {d}<br>
                    x1 = {x1}<br>
                    x2 = {x2}
                    """

                elif d == 0:
                    x = -b / (2 * a)

                    result = f"""
                    Дискриминант: {d}<br>
                    x = {x}
                    """

                else:
                    result = f"""
                    Дискриминант: {d}<br>
                    Корней нет
                    """

        except:
            result = "Ошибка ввода данных"

    return render_template(
        'index.html',
        result=result,
        equation=equation
    )


if __name__ == '__main__':
    app.run()