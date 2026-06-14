import os
from dotenv import load_dotenv
from flask import Flask
from flask_pymongo import PyMongo
from flask.json import jsonify

load_dotenv()

app = Flask(__name__)
app.config["MONGO_URI"] = os.environ.get("MONGO_URI")
mongo = PyMongo(app)

@app.route("/api/v1/<start_date>")
def banlist(start_date):
    if len(start_date)==6:
        m = start_date[-1]
        m = m.zfill(2)
        start_date = start_date[:-1]+m
    list = mongo.db.tcg.find_one({"startDate": {"$regex": f"^{start_date}"}})
    return jsonify(list)

