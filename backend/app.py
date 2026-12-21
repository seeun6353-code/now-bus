
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

API_KEY = os.environ.get("BUS_API_KEY")

API_URL = (
    "https://apis.data.go.kr/6410000/"
    "busstationservice/v2/getBusStationListv2"
)

@app.route("/")
def home():
    return "지금버스 백엔드 작동 중!"

@app.route("/api/stations")
def search_stations():
    keyword = request.args.get("keyword", "").strip()

    if not keyword:
        return jsonify({"error": "정류소 이름을 입력해 주세요."}), 400

    if not API_KEY:
        return jsonify({"error": "API 인증키가 설정되지 않았습니다."}), 500

    params = {
        "serviceKey": API_KEY,
        "keyword": keyword,
        "format": "json"
    }

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )
        response.raise_for_status()

        return jsonify(response.json())

    except requests.RequestException:
        return jsonify({"error": "정류소 API 연결에 실패했습니다."}), 502

    except ValueError:
        return jsonify({"error": "API 응답을 읽을 수 없습니다."}), 502
