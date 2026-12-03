"""Shared PyTest fixtures for the CampusPay test suite.

Author / Owner: Student B (Cycle 2 Lead)
"""

import pytest
from campuspay.wallet import Wallet
from campuspay.repository import WalletRepository


@pytest.fixture
def empty_repo():
    repo = WalletRepository()
    yield repo
    repo.clear()

@pytest.fixture
def funded_repo(empty_repo):
    empty_repo.add_wallet(
        Wallet(student_id="alice.epita", balance_cents=5000, profile="boursier")
    )
    empty_repo.add_wallet(
        Wallet(student_id="bob.epita", balance_cents=2000, profile="standard")
    )
    return empty_repo