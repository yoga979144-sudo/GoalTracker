from flask import Flask, request, jsonify
import time

app = Flask(__name__)

goals = []

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Goal Tracker V1</title>
        <style>
            body { font-family: Arial; max-width: 600px; margin: 50px auto; background: #f0f4ff; padding: 20px; }
            h1 { color: #2563eb; }
            .badge { background: #2563eb; color: white; padding: 4px 12px; border-radius: 10px; font-size: 13px; }
            .roll { color: #888; font-size: 13px; margin-bottom: 20px; }
            input { padding: 10px; width: 300px; font-size: 15px; border: 2px solid #2563eb; border-radius: 5px; }
            button { padding: 10px 20px; background: #2563eb; color: white; border: none; border-radius: 5px; font-size: 15px; cursor: pointer; margin-left: 5px; }
            .goal-card { background: white; padding: 15px; margin: 8px 0; border-radius: 8px; border-left: 4px solid #2563eb; font-size: 15px; }
        </style>
    </head>
    <body>
        <h1>Goal Tracker <span class="badge">V1 - ADD</span></h1>
        <p class="roll">Roll No: 23MIS0383 | Feature: Create Goal</p>
        <input type="text" id="goalInput" placeholder="Type your goal here..."/>
        <button onclick="addGoal()">Add Goal</button>
        <div id="goalsList"></div>
        <script>
            async function addGoal() {
                const input = document.getElementById("goalInput");
                const title = input.value.trim();
                if (!title) { alert("Please type a goal first!"); return; }
                const res = await fetch("/goals", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({title: title})
                });
                if (res.ok) {
                    input.value = "";
                    loadGoals();
                }
            }
            async function loadGoals() {
                const res = await fetch("/goals");
                const data = await res.json();
                const div = document.getElementById("goalsList");
                if (data.length === 0) {
                    div.innerHTML = "<p>No goals yet! Add one above.</p>";
                    return;
                }
                div.innerHTML = "<h3>My Goals (" + data.length + "):</h3>" +
                    data.map(g => '<div class="goal-card">Goal: ' + g.title + '</div>').join("");
            }
            loadGoals();
        </script>
    </body>
    </html>
    '''

@app.route('/goals', methods=['GET'])
def get_goals():
    return jsonify(goals)

@app.route('/goals', methods=['POST'])
def add_goal():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    goal = {
        'id': int(time.time() * 1000),
        'title': data['title']
    }
    goals.append(goal)
    return jsonify(goal), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=False)
