from flask import Flask, request, jsonify, render_template, redirect, url_for
import bot_logic, storage, json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/demo/send", methods=["POST"])
def demo_send():
    payload = request.get_json()
    if not payload:
        return "Payload JSON required", 400
    from_number = payload.get("from_number")
    text = payload.get("text", "")
    resp_text = bot_logic.process_message(from_number, text)
    return jsonify({"reply": resp_text})

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(force=True)
    sender = data.get("from") or data.get("from_number") or data.get("sender")
    text = None
    if "text" in data:
        text = data.get("text")
    elif isinstance(data.get("message"), dict):
        text = data.get("message").get("text") or ""
    else:
        text = data.get("body") or ""
    if not sender or text is None:
        return "Invalid payload", 400
    reply = bot_logic.process_message(sender, text)
    return jsonify({"status": "ok", "reply": reply})

@app.route("/admin")
def admin():
    leads = storage.get_all_leads()
    return render_template("admin.html", leads=leads)

@app.route("/admin/clear", methods=["POST"])
def clear_leads():
    storage.clear_leads()
    return redirect(url_for("admin"))

if __name__ == "__main__":
    app.run(port=5000, debug=True)
