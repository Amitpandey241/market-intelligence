import os
from app.api import create_app
from app.scheduler import start_scheduler

app = create_app()

if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        start_scheduler()

    app.run(host="0.0.0.0", port=5000, debug=True)
