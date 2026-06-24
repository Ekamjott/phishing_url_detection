from flask import Flask, render_template, request
app = Flask(__name__)
def check_url(url):
    suspicious_keywords = ['login', 'secure', 'account', 'update', 'verify', 'bank']

    if '@' in url:
        return "suspicious"
    if len(url) > 75:
        return "suspicious"
    if url.startswith('http://'):
        return "suspicious"
    for word in suspicious_keywords:
        if word in url.lower():
            return "suspicious"
        return "safe"
@app.route('/', methods=['GET', 'POST'])
def home():
    result =""
    if request.method == 'POST':
        url = request.form['url']
        result = check_url(url)
    return render_template('index.html', result=result)
if __name__ == '__main__':
    app.run(debug=True)
    