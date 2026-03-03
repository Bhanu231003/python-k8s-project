from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <body style="background-color:black; color:white; text-align:center; height:100vh; display:flex; flex-direction:column; justify-content:center;">
        <h1>Company Name: ITROOTIX</h1>
        <h2>Direction: Laxmi</h2>
        <h2>Founder: Sadanand</h2>
        <h2>Trainer: Yegneshwar Reddy</h2>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)