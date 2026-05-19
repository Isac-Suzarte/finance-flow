import os

from app import create_app

app = create_app()

if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "0") in ("1", "true", "True")
    # Por segurança, o debugger interativo do Werkzeug não será ativado por padrão.
    # Para ativar em desenvolvimento, exporte FLASK_DEBUG=1 antes de rodar.
    app.run(debug=debug)
