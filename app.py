from flask import Flask, request, jsonify

app = Flask(__name__)

def add_numbers(a, b):
    return a + b

@app.route('/add', methods=['GET'])
def add():
    a = float(request.args.get('a'))
    b = float(request.args.get('b'))
    result = add_numbers(a, b)
    return jsonify({'sum': result})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
