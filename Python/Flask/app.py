from flask import Flask, jsonify
from flask_cors import CORS
from Robinhood.myAccount import get_stocks_in_portfolio  # <-- IMPORT THE LOGIC

app = Flask(__name__)
# IMPORTANT: This line allows your React Native app (running on a different port/device) 
# to make requests to this server.
CORS(app)
# ------------------------------------------------------------------------
# @app.route is a Python decorator that maps the URL path ('/api/data') 
# to the function ('get_data') immediately following it.
# 
# methods=['GET'] specifies that this function should only be executed 
# when a client (like your React Native app) sends an HTTP GET request to 
# this specific endpoint. This turns your Python function into a web API endpoint.
# ------------------------------------------------------------------------


@app.route('/api/data', methods=['GET'])
def get_data():
    # 1. Call the separated function to get the clean Python data
    data_from_service = get_stocks_in_portfolio()
    
    # 2. Convert the Python dictionary to a JSON HTTP response
    return jsonify(data_from_service)

if __name__ == '__main__':
    # ... run server code ...
    app.run(host='0.0.0.0', port=5001, debug=True)
    # 192.168.0.13

# -----------------------------------------------------------
# To run: cd /path/to/Python && python -m Flask.app
# Press CTRL+C to quit
# ----------------------------------------------------------