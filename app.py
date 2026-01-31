from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/login')
def login():
    return render_template("login.html")

@app.route('/register')
def register ():
    return render_template('Create.html')
@app.route('/about')
def about():
    return render_template('aboutpage.html')


if __name__=="__main__":
    print("server is running 🥳🎉")
    app.run(debug=True)


