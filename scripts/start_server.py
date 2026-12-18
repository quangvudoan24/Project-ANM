"""
Project ANM - Server Startup Script
Responsible: Quang Vu
"""

from config.settings import SERVER_HOST, SERVER_PORT, DEBUG
from src.server.app import create_app


def main():
    """Start the Project ANM Flask server."""

    app = create_app()

    print("=" * 50)
    print("Project ANM - Flask Server")
    print(f"Address: http://127.0.0.1:{SERVER_PORT}")
    print(f"Health:  http://127.0.0.1:{SERVER_PORT}/health")
    print(f"API:     http://127.0.0.1:{SERVER_PORT}/api/health")
    print("=" * 50)

    app.run(
        host=SERVER_HOST,
        port=SERVER_PORT,
        debug=DEBUG,
    )


if __name__ == "__main__":
    main()
