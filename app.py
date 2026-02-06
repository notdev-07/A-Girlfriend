from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app= Flask(__name__)

# route to the index page
@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)