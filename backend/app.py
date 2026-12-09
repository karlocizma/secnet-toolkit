import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    # Bind to 0.0.0.0 for Docker container networking (accessed via nginx reverse proxy).
    # Not exposed directly to the internet in production.
    app.run(host='0.0.0.0', port=5000, debug=os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true"))  # nosec B104

