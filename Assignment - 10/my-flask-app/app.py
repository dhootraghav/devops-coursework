from datetime import datetime, timezone
from pathlib import Path

from flask import Flask

app = Flask(__name__)
data_file = Path('/app/data/greeting_log.txt')


@app.route('/')
def home():
    data_file.parent.mkdir(parents=True, exist_ok=True)
    message = "Hello from Raghav's DevOps Lab!"
    timestamp = datetime.now(timezone.utc).isoformat()
    with data_file.open('a', encoding='utf-8') as log:
        log.write(f'{timestamp} {message}\n')
    return f'{message}<br><pre>{data_file.read_text(encoding="utf-8")}</pre>'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
