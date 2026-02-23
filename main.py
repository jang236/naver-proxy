from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

NAVER_CLIENT_ID = "EU6h_rE1b4pu48Bsrfdk"
NAVER_CLIENT_SECRET = "nz0wgmUPUK"


@app.route('/naver-news')
def naver_news():
    query = request.args.get('query')
    display = request.args.get('display', 50)

    url = f"https://openapi.naver.com/v1/search/news?query={query}&display={display}"
    headers = {
        "X-Naver-Client-Id": NAVER_CLIENT_ID,
        "X-Naver-Client-Secret": NAVER_CLIENT_SECRET
    }

    res = requests.get(url, headers=headers)
    return jsonify(res.json())


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=3000)
