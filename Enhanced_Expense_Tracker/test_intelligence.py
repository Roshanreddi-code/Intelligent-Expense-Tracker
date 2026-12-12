import pandas as pd
import pytest
from intelligence import classify, forecast, anomalies, budget_status, monthly_series
import database

def test_category(): assert classify('grocery supermarket')[0]=='Food'
def test_unknown(): assert classify('xyzzy')[0]=='Other'
def test_empty():
    with pytest.raises(ValueError): classify('')
def test_forecast():
    result=forecast([100,200,300,400,500,600,700,800])
    assert result['prediction']==pytest.approx(900)
    assert result['mae'] < result['baseline_mae']
def test_insufficient():
    with pytest.raises(ValueError): forecast([1,2])
def test_budget(): assert budget_status(120,100)=='Over budget'
def test_anomaly():
    rows=[(10,'Food','2025-01-01','meal')]*19+[(10000,'Food','2025-01-01','meal')]
    assert 10000 in anomalies(rows).amount.values
def test_database_integration(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path)
    database.create_database()
    database.add_expense(100,'Food','2025-01-01','meal')
    assert monthly_series(database.get_expenses(), '2025-02-01').iloc[0]==100
    database.delete_expense(100,'Food','2025-01-01','meal')
    assert database.get_expenses()==[]
