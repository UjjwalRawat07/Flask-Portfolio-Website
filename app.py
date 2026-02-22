from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", name="Ujjwal Rawat")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        print("New Contact Form Submission")
        print(name, email, message)

        return redirect("/")
    
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)