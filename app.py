from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def solve_disk(algo, head, tracks_str):
    tracks = [int(x.strip()) for x in tracks_str.split(',')]
    head = int(head)
    size = 200  # Standard disk size
    sequence = [head]
    distance = 0

    if algo == "FCFS":
        sequence += tracks
    
    elif algo == "SSTF":
        temp = tracks.copy()
        current = head
        while temp:
            closest = min(temp, key=lambda x: abs(x - current))
            sequence.append(closest)
            temp.remove(closest)
            current = closest

    elif algo == "SCAN":
        tracks.sort()
        # Move towards 0 first (Elevator)
        left = [x for x in tracks if x < head][::-1]
        right = [x for x in tracks if x >= head]
        sequence += left + [0] + right
    
    elif algo == "CSCAN":
        tracks.sort()
        # Move towards max, then wrap to 0
        right = [x for x in tracks if x >= head]
        left = [x for x in tracks if x < head]
        sequence += right + [size - 1, 0] + left

    # Calculate Total Head Movement
    for i in range(len(sequence)-1):
        distance += abs(sequence[i] - sequence[i+1])
        
    return sequence, distance

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/simulate', methods=['POST'])
def simulate():
    data = request.json
    seq, dist = solve_disk(data['algo'], data['head'], data['tracks'])
    return jsonify({'sequence': seq, 'distance': dist})

@app.route('/developers')
def developers():
    return render_template('inf.html') # Ensure the file is inside the /templates folder
@app.route('/solutions')

def solutions():
    
    return render_template('solutions.html')
if __name__ == '__main__':
    app.run(debug=True)