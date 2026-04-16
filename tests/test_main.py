import pytest
from src.main import process_data, load_model, run_inference
import os


def test_process_data():
    os.environ["AZURE_STORAGE_ACCOUNT_NAME"] = "test_account"
    result = process_data("Test Data")
    assert "Processed data" in result
    assert "Test Data" in result
    assert "Azure" in result
    assert "test_account" in result


def test_load_model():
    result = load_model("Test Model")
    assert "ML model loaded" in result
    assert "Test Model" in result


def test_run_inference():
    result = run_inference("Test Model", {"feature1": 10})
    assert "Inference Result" in result
    assert "Test Model" in result
    assert "feature1" in result