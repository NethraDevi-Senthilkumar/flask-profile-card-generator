from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    # If the user submits the form (POST request)
    if request.method == "POST":
        # Retrieve data using the 'name' attributes from the HTML form
        user_name = request.form.get("name")
        user_bio = request.form.get("bio")
        user_image = request.form.get("image_url")
        
        # Render the formatted profile card and pass the data to it
        return render_template("card.html", name=user_name, bio=user_bio, image_url=user_image)
    
    # If the user just visits the page (GET request), show the form
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)