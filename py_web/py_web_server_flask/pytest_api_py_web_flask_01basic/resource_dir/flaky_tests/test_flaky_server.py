import logging
import random
import time

import pytest
import requests

from resource_dir import resourse_data

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger(__name__)


@pytest.mark.flaky(reruns=5)
def test_server_is_ready_flaky():
    # Simulate an intermittent failure (30% probability)
    if random.random() < 0.3:
        pytest.fail("Simulated intermittent server failure")

    time.sleep(0.1)

    response = requests.get(resourse_data.BASE_URL + "/api/health", timeout=1)
    logger.info(response.status_code)
    logger.info(response.text)

    assert response.status_code == 200
