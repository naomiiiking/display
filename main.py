from dotenv import load_dotenv

load_dotenv()

from telemetry import setup_logging  # noqa: E402

setup_logging()

from app import App  # noqa: E402

app = App()
app.run()
