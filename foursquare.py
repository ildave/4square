from flask import Flask
from flask import render_template
from flask import Response

import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/test/")
def test():
    return render_template("test.html")

@app.route("/foursquare/")
def foursquare():
	# Load secrets from environment variables
	ACCESS_TOKEN = os.getenv('FOURSQUARE_ACCESS_TOKEN')
	
	if not ACCESS_TOKEN:
		return Response(
			json.dumps({'error': 'FOURSQUARE_ACCESS_TOKEN not configured'}),
			status=500,
			mimetype='application/json'
		)

	ENDPOINT = "https://api.foursquare.com/v2/users/self/venuehistory?oauth_token=%s&v=20170221"

	url = ENDPOINT % ACCESS_TOKEN

	r = requests.get(url)

	jsonData = r.json()


	venues = jsonData['response']

	output = []

	for v in venues['venues']['items']:
		ven = {}
		ven['name'] = v['venue']['name']
		ven['count'] = v['beenHere']
		ven['lat'] = v['venue']['location']['lat']
		ven['lon'] = v['venue']['location']['lng']
		if 'categories' in v['venue']:
			if len(v['venue']['categories']) > 0:
				ven['category'] = v['venue']['categories'][0]['shortName']
		output.append(ven)
	container = {}
	container['venues'] = output
	jsondata = json.dumps(container)
	return Response(jsondata, mimetype='application/json')

if __name__ == "__main__":
    app.run()

