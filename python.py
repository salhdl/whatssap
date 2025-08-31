from flask import Flask, request
from pyngrok import ngrok

app = Flask(__name__)

# ✅ نفس القيمة اللي غادي تكتبها في "Verify Token" عند Facebook
VERIFY_TOKEN = "mon_token_secret"

# Route du webhook
@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        # Facebook envoie hub.verify_token et hub.challenge
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        if token == VERIFY_TOKEN:
            return challenge  # retourne le challenge si token est correct
        return "Invalid token", 403

    if request.method == "POST":
        # Quand Facebook envoie un event (message, status…)
        data = request.json
        print("🔔 Webhook event reçu :", data)
        return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    # Ouvre un tunnel vers localhost:5000
    public_url = ngrok.connect(5000)
    print("🌍 URL publique:", public_url + "/webhook")

    app.run(port=5000)
