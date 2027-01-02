from flask import Flask, render_template_string, request

app = Flask(__name__)

template = """
<!doctype html>
<html>
<head>
    <title>Multiplication Table</title>
</head>
<body style="font-family: Arial, sans-serif; text-align: center; margin-top: 50px;">
    <h2>Multiplication Table Generator</h2>
    <form method="POST">
        <input type="number" name="number" placeholder="Enter a number" required>
        <button type="submit">Generate Table</button>
    </form>

    {% if table %}
        <h3>Table of {{ number }}</h3>
        <ul style="list-style: none; padding: 0;">
            {% for i in range(1, 11) %}
                <li>{{ number }} × {{ i }} = {{ number * i }}</li>
            {% endfor %}
        </ul>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        number = int(request.form['number'])
        return render_template_string(template, number=number, table=True)
    return render_template_string(template, number=None, table=False)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)