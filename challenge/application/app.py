from flask import Flask, send_from_directory, render_template_string
import os
from datetime import datetime

app = Flask(__name__, static_folder='/app/static', static_url_path='/static')

# Server start time
SERVER_START_TIME = datetime.utcnow().isoformat() + 'Z'

@app.route('/')
def index():
    # Try to serve the React frontend, fall back to simple HTML if not available
    try:
        return send_from_directory('/app/static', 'index.html')
    except:
        # Fallback to simple HTML if React build not available
        return render_template_string('''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Time Travel Machine</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            background: #000;
            color: #0ff;
            font-family: 'Courier New', monospace;
            overflow: hidden;
        }
        .terminal {
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 100vh;
            position: relative;
        }
        .title {
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 1rem;
            text-shadow: 0 0 10px #0ff;
            animation: pulse 2s infinite;
        }
        .subtitle {
            font-size: 1rem;
            margin-bottom: 2rem;
            opacity: 0.8;
        }
        .status {
            font-size: 0.9rem;
            margin-top: 2rem;
            opacity: 0.6;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }
        .glitch {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(45deg, transparent 30%, rgba(0, 255, 255, 0.1) 50%, transparent 70%);
            animation: glitch 3s infinite;
            pointer-events: none;
        }
        @keyframes glitch {
            0%, 100% { transform: translateX(0); }
            20% { transform: translateX(-2px); }
            40% { transform: translateX(2px); }
            60% { transform: translateX(-1px); }
            80% { transform: translateX(1px); }
        }
    </style>
</head>
<body>
    <div class="terminal">
        <div class="glitch"></div>
        <div class="title">TIME CHAIN</div>
        <div class="subtitle">CRYPTO TIME TRAVEL MACHINE</div>
        <div class="status">[SYSTEM READY] ADMIN ACCESS: KhanaAdmin</div>
    </div>
</body>
</html>
        ''')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('/app/static', path)

@app.route('/server-info')
def server_info():
    return {
        'server_start_time': SERVER_START_TIME,
        'status': 'running'
    }

if __name__ == "__main__":
    from views import bp
    app.register_blueprint(bp)
    app.secret_key = os.urandom(16).hex()
    print(f"Server started at: {SERVER_START_TIME}", flush=True)
    app.run(host="0.0.0.0", port=1337, debug=False)