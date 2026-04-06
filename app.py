from flask import Flask, request, jsonify
from flask_cors import CORS
from astar import astar
import random

app = Flask(__name__)
CORS(app)


@app.route('/find-path', methods=['POST'])
def find_path():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON data provided"}), 400

    grid = data.get('grid')
    start = data.get('start')
    end = data.get('end')

    if not grid or not start or not end:
        return jsonify({"error": "Missing required fields: grid, start, end"}), 400

    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    if not (0 <= start[0] < rows and 0 <= start[1] < cols):
        return jsonify({"error": "Start position out of bounds"}), 400

    if not (0 <= end[0] < rows and 0 <= end[1] < cols):
        return jsonify({"error": "End position out of bounds"}), 400

    if grid[start[0]][start[1]] == 1 or grid[end[0]][end[1]] == 1:
        return jsonify({"error": "Start or end position is blocked"}), 400

    result = astar(grid, start, end)
    return jsonify(result)


@app.route('/generate-maze', methods=['POST'])
def generate_maze():
    data = request.get_json()
    rows = data.get('rows', 20)
    cols = data.get('cols', 20)
    density = data.get('density', 0.3)

    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            if random.random() < density:
                grid[r][c] = 1

    grid[0][0] = 0
    grid[rows - 1][cols - 1] = 0

    return jsonify({"grid": grid})


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
