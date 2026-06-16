from flask import Flask, request, render_template
import math

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def postfixCalculator():

    result = None

    if request.method == 'POST':
        postfix = request.form['expression']

        postfix_list = postfix.split()
        stack = []
        i = -1

        for ch in postfix_list:
            try:
                stack.append(float(ch))
                i += 1;
            except ValueError:
                if ch in ['+', '-', '*', '/', 'pow']:
                    if len(stack) < 2:
                        result = "Invalid Expression : Not enough Operands"
                        return render_template('index.html', result=result)

                    if ch == '+':
                        result = stack[i-1] + stack[i]
                    elif ch == '-':
                        result = stack[i-1] - stack[i]
                    elif ch == '*':
                        result = stack[i-1] * stack[i]
                    elif ch == '/':
                        if stack[i] == 0:
                            result = "Division by zero not allowed"
                            return render_template('index.html', result=result)
                        result = stack[i-1] / stack[i]
                    elif ch == 'pow':
                        result = math.pow(stack[i-1], stack[i])

                    stack.pop()
                    stack.pop()
                    i -= 1
                    stack.append(result)

                else:
                    result = f"Invalid Token : {ch}"
                    return render_template('index.html', result=result)

        if len(stack) == 0:
            result = "Invalid Expression : Empty"
        elif len(stack) == 1:
            result = stack[0]
        else:
            result = "Invalid Expression : Too many Operands"

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)