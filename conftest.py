import re
import os
import logging
import pathlib
import pytest

from utils.helpers import get_driver
import base64


PROJECT_ROOT = pathlib.Path(__file__).resolve().parent
LOG_DIR = PROJECT_ROOT / "logs"
SCREENSHOT_DIR = PROJECT_ROOT / "reporte" / "screenshots"
LOG_DIR.mkdir(exist_ok=True)
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

# logger para la API
logging.basicConfig(
    filename=LOG_DIR / "historial.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%H:%M:%S",
)
logger_api = logging.getLogger("Logs-de-testeo-api")


def historial(mensaje):
    print(mensaje)
    logger_api.info(mensaje)


def configurar_logger(name="automation_ui"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        # add stream handler
        sh = logging.StreamHandler()
        sh.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
        logger.addHandler(sh)
    return logger


def tomar_screenshot(driver, name: str):
    path = SCREENSHOT_DIR / f"{name}_{int(__import__('time').time())}.png"
    driver.save_screenshot(str(path))
    return path


@pytest.fixture
def logger():
    return configurar_logger("automation_ui")


@pytest.fixture
def driver(request, logger):
    driver = get_driver()
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        logger = item.funcargs.get("logger")
        if driver is not None:
            safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)
            screenshot_path = tomar_screenshot(driver, safe_name)
            if logger is not None:
                logger.error("Fallo detectado. Captura guardada en %s", screenshot_path)
            # Si pytest-html está disponible, adjuntar la imagen al reporte
            html = item.config.pluginmanager.getplugin('html')
            if html is not None:
                extra = getattr(rep, 'extras', [])
                try:
                    with open(screenshot_path, "rb") as f:
                        img_b64 = base64.b64encode(f.read()).decode("ascii")
                    extra.append(html.extras.image(img_b64))
                except Exception as e:
                    logging.exception("No se pudo adjuntar la imagen en el reporte HTML: %s", e)
                    try:
                        extra.append(html.extras.image(str(screenshot_path)))
                    except Exception:
                        logging.exception("No se pudo adjuntar la imagen al reporte HTML con html.extras.image")
                        try:
                            extra.append(html.extras.url(str(screenshot_path)))
                        except Exception:
                            logging.exception("No se pudo adjuntar la URL de la captura al reporte HTML")
                rep.extras = extra


def pytest_html_results_table_html(report, data):
    if report.when == 'call' and report.failed:
        screenshot_links = getattr(report, 'extras', [])
        for extra_item in screenshot_links:
            if extra_item.get('format_type') == 'image':
                data.append(f'<div><img src="{extra_item.get("content")}" alt="screenshot" style="max-width:800px; display:block;"></div>')
