import requests
from flask import Flask, render_template,request,jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json(force=True)
    text =data.get("text","").strip()
    source = data.get("source")
    target =data.get("target")

    if not text:
        return jsonify(error="Please enter some text."),400

    if len(text.encode("utf-8"))>500:
        return jsonify(error="Text is too long. Keep it under 500 bytes."),400
    if source==target:
        print("same language:",text)
        return jsonify(translation=text)
    

    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q":text, "langpair": f"{source}|{target}"},
            timeout=10,
        )
        result=response.json()
    except requests.RequestException:
        return jsonify(error="Could not reach the translation service. Check your internet."),500
    if str (result.get("responseStatus"))!="200":
        return jsonify(error="The service could not translate the text.")
    translated=result["responseData"]["translatedText"]
    return jsonify(translation=translated)

if __name__ == "__main__":
    app.run(debug=True, port=8080)
