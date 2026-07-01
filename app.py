from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        user_message = request.form.get("message")

        message = f"Thank you {name}! Your message has been received."

        print("----- Contact Form -----")
        print("Name:", name)
        print("Email:", email)
        print("Message:", user_message)
        print("------------------------")

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)