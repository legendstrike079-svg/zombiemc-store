from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Zombie MC Store</title>
    </head>

    <body style="background:black;color:white;text-align:center;font-family:Arial;">
        <h1 style="color:lime;">Zombie MC Store</h1>

        <h2>Ranks</h2>
        <p>VIP - ₹99</p>
        <p>MVP - ₹149</p>
        <p>LEGEND - ₹299</p>

        <h2>Coins</h2>
        <p>100 Coins - ₹49</p>
        <p>500 Coins - ₹149</p>

        <h2>Server IP</h2>
        <p>play.zombiemc.fun</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
