from flask import Flask, jsonify, request, send_from_directory
import random
import string

app = Flask(__name__, static_folder="public")

WORDS = ['BRIDE', 'BRIDESMAID', 'GROOM', 'CAKE', 'RING', 'GROOMSMEN']

SIZE = 11


# -----------------------------
# CREATE EMPTY GRID
# -----------------------------
def randomWords(size):
    return [['?' for _ in range(size)] for _ in range(size)]


# -----------------------------
# FILL EMPTY SPACES
# -----------------------------
def addRandomAlphabets(size, grid):
    alphabets = string.ascii_uppercase

    for i in range(size):
        for j in range(size):
            if grid[i][j] == '?':
                grid[i][j] = random.choice(alphabets)


# -----------------------------
# PLACE WORDS
# -----------------------------
def addWords(size, words):

    grid = randomWords(size)

    directions = [
        [0,1], [0,-1],
        [1,0], [-1,0],
        [1,1], [-1,-1],
        [1,-1], [-1,1]
    ]

    placed_words = []

    for word in words:

        placed = False

        while not placed:

            direction = random.choice(directions)

            start_x = random.randrange(size)
            start_y = random.randrange(size)

            dx = direction[0]
            dy = direction[1]

            end_x = start_x + (len(word)-1) * dx
            end_y = start_y + (len(word)-1) * dy

            if end_x < 0 or end_x >= size:
                continue

            if end_y < 0 or end_y >= size:
                continue

            failed = False

            for i in range(len(word)):

                current_x = start_x + i * dx
                current_y = start_y + i * dy

                current_char = grid[current_x][current_y]

                if current_char != '?' and current_char != word[i]:
                    failed = True
                    break

            if failed:
                continue

            for i in range(len(word)):

                current_x = start_x + i * dx
                current_y = start_y + i * dy

                grid[current_x][current_y] = word[i]

            placed_words.append({
                "word": word,
                "start": [start_x, start_y],
                "direction": [dx, dy]
            })

            placed = True

    addRandomAlphabets(size, grid)

    return grid, placed_words


# -----------------------------
# GENERATE PUZZLE
# -----------------------------
PUZZLE_GRID, PLACED_WORDS = addWords(SIZE, WORDS)


# -----------------------------
# ROUTES
# -----------------------------
@app.route("/")
def home():
    return send_from_directory("public", "index.html")


@app.route("/api/puzzle")
def puzzle():

    return jsonify({
        "size": SIZE,
        "grid": PUZZLE_GRID,
        "words": WORDS
    })


# -----------------------------
# CHECK USER SELECTION
# -----------------------------
@app.route("/api/check-word", methods=["POST"])
def check_word():

    data = request.json

    selected_word = data["word"]

    if selected_word in WORDS:

        return jsonify({
            "correct": True,
            "word": selected_word
        })

    return jsonify({
        "correct": False
    })


if __name__ == "__main__":
    app.run(debug=True)
