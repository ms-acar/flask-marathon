from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return '<h1>Hello World!</h1>'

@app.route('/hello/<name>')
def HelloUser(name):
    return render_template('hello.html', username=name)


@app.route("/login", methods=['GET', 'POST'])
def Login():
    if request.method == 'POST':
        username = request.form['username']
        #password = request.form['password']
        return redirect(url_for('HelloUser', name=username))
    else:
        return render_template("login.html")

@app.route("/student")
def Student():
    return render_template("student.html")

@app.route("/result", methods=['POST'])
def Result():
    ContextData = {
        'name': request.form["name"],
        'physics': request.form["physics"],
        'chemistry': request.form["chemistry"],
        'mathematics': request.form["mathematics"],
    }
    return render_template("student_result.html", **ContextData)
