import os, sys
from pathlib import Path
import pytest
from moccasin.boa_tools import VyperContract

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from script import deploy_favorites

@pytest.fixture(scope='function')
# @pytest.fixture(scope='session')
def favorites_contract() -> VyperContract:
    return deploy_favorites()