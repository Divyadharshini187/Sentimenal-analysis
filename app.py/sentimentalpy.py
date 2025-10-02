from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)
CORS(app)
model = joblib.load('exam_score.pkl')
vectorizer = joblib.load('exam_vectoriner.pkl')

reverse_map = {2: "Very Positive", 1: "Positive", 0: "Neutral", -1: "Negative", -2: "Very Negative"}

def score_to_comment(score):
    if score > 80:
        return "Wow, I'm getting better"
    elif 60 < score <= 80:
        return "Okay, I can do better"
    elif 40 < score <= 60:
        return "I need to work harder"
    elif 20 < score <= 40:
        return "It can't be. How could I score such low marks?"
    else:
        return "I give up. I can't do this anymore"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        score = int(request.json['score'])
        comment = score_to_comment(score)
        vector = vectorizer.transform([comment])
        prediction = model.predict(vector)[0]
        sentiment = reverse_map[prediction]
        return jsonify({'sentiment': sentiment, 'comment': comment})
    except Exception as e:
        print("❌ Error:", e)
        return jsonify({'error': str(e)})
@app.route('/')
def home():
    return render_template('sentimental.html')
if __name__ == '__main__':
    app.run(debug=True)