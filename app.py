from flask import Flask, request, jsonify
import time

app = Flask(__name__)

goals = []

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Goal Tracker V3</title>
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
        <h1>Goal Tracker <span class="badge">V3 - ADD + UPDATE + PROGRESS </span></h1>
        <p class="roll">Roll No: 23MIS0383 | Feature: Create Goal + Modify Goal + Show Progress</p>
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
            async function addProgress(id, current) {
                const newProgress = Math.min(100, current + 20);
                await fetch("/goals/" + id, {
                    method: "PUT",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({progress: newProgress})
                });
                loadGoals();
            }
            async function editGoal(id, oldTitle) {
                const newTitle = prompt("Edit your goal:", oldTitle);
                if (!newTitle || newTitle === oldTitle) return;
                await fetch("/goals/" + id, {
                    method: "PUT",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({title: newTitle})
                });
                loadGoals();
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
                    data.map(g => {
                        const isDone = g.progress >= 100;
                        return '<div class="goal-card" style="border-left:4px solid ' + (isDone ? '#16a34a' : '#2563eb') + ';background:white;padding:15px;margin:8px 0;border-radius:8px;">' +
                            '<strong>Goal: ' + g.title + (isDone ? ' DONE!' : '') + '</strong>' +
                            '<div style="background:#e9d5ff;border-radius:10px;height:20px;margin:8px 0;overflow:hidden;">' +
                            '<div style="background:#9333ea;height:20px;width:' + g.progress + '%;border-radius:10px;text-align:center;color:white;font-size:12px;line-height:20px;">' + (g.progress > 10 ? g.progress + '%' : '') + '</div></div>' +
                            '<small>Progress: ' + g.progress + '%</small><br><br>' +
                            '<button onclick="editGoal(' + g.id + ',\'' + g.title + '\')" style="background:#f59e0b;color:white;border:none;padding:6px 12px;border-radius:5px;cursor:pointer;margin-right:5px;">Edit</button>' +
                            (!isDone ? '<button onclick="addProgress(' + g.id + ',' + g.progress + ')" style="background:#16a34a;color:white;border:none;padding:6px 12px;border-radius:5px;cursor:pointer;">+20%</button>' : '') +
                            '</div>';
                    }).join("");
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
        'title': data['title'],
        'progress': 0
    }
    goals.append(goal)
    return jsonify(goal), 201

@app.route('/goals/<int:goal_id>', methods=['PUT'])
def update_goal(goal_id):
    goal = next((g for g in goals if g['id'] == goal_id), None)
    if not goal:
        return jsonify({'error': 'Goal not found'}), 404
    data = request.get_json()
    if 'title' in data:
        goal['title'] = data['title']
    if 'progress' in data:
        goal['progress'] = data['progress']
    return jsonify(goal)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=False)
