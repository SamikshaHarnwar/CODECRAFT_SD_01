from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    data = request.json
    temp = float(data["temperature"])
    unit = data["unit"]

    if unit == "C":
        fahrenheit = (temp * 9/5) + 32
        kelvin = temp + 273.15
        return jsonify({
            "Fahrenheit": round(fahrenheit, 2),
            "Kelvin": round(kelvin, 2)
        })

    elif unit == "F":
        celsius = (temp - 32) * 5/9
        kelvin = celsius + 273.15
        return jsonify({
            "Celsius": round(celsius, 2),
            "Kelvin": round(kelvin, 2)
        })

    elif unit == "K":
        celsius = temp - 273.15
        fahrenheit = (celsius * 9/5) + 32
        return jsonify({
            "Celsius": round(celsius, 2),
            "Fahrenheit": round(fahrenheit, 2)
        })

if __name__ == "__main__":
    app.run(debug=True)
