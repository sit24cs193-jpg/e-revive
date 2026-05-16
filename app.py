from flask import Flask, render_template, request
import os
import random

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# create folder if not exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ---------------------------
# Dummy AI Logic
# ---------------------------
def classify():
    return random.choice(["Low", "Medium", "High"])

# ---------------------------
# Price Logic
# ---------------------------
def get_price(level):
    if level == "High":
        return random.randint(2000, 5000)
    elif level == "Medium":
        return random.randint(800, 2000)
    else:
        return random.randint(100, 800)

# ---------------------------
# Shops
# ---------------------------
def get_shops():
    return [
        "Green Tech Recycling",
        "Chennai E-Waste Center",
        "SmartFix Repair",
        "Eco Scrap Store"
    ]

# ---------------------------
# Main Route
# ---------------------------
@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        file = request.files["file"]

        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(filepath)

            level = classify()

            result = {
                "level": level,
                "price": get_price(level),
                "shops": get_shops(),
                "image": filepath
            }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
