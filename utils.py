import logging
import yaml
import os

logging.basicConfig(level=logging.INFO, format="%(levelname)s, %(lineno)s, %(message)s")
logger = logging.getLogger(__name__)


def read_yaml(config_file, config_file_name):
    """read yaml file from %PATH "CONFIG_FILES and provide inputs"""
    params = {}
    if config_file is None:
        logger.info("CONFIG_FILES is not set")
    else:
        file_path = os.path.join(config_file, config_file_name)
        logger.info("File_path is: %s", file_path)
        if os.path.isfile(file_path):
            with open(file_path, "r", encoding="utf-8") as file:
                data = yaml.safe_load(file)
            for key in data:
                params[key] = data[key]

    return params
