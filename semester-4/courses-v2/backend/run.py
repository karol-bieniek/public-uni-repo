import os
from pathlib import Path

try:
    from dotenv import load_dotenv, find_dotenv
    env_file = find_dotenv(usecwd=True) or find_dotenv()
    if env_file:
        load_dotenv(env_file)
    else:
        root_env = Path(__file__).resolve().parent.parent / '.env'
        if root_env.exists():
            load_dotenv(root_env)
except ImportError:
    pass

from app import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "True").lower() in ("true", "1", "yes")
    app.run(debug=debug, port=port)
