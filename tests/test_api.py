import pytest
from fastapi.testclient import TestClient
from src.app import app

client=TestClient(app)

def test_case_1():
    # Arrange
    data={'name':'proj1'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_2():
    # Arrange
    data={'name':'proj2'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_3():
    # Arrange
    data={'name':'proj3'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_4():
    # Arrange
    data={'name':'proj4'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_5():
    # Arrange
    data={'name':'proj5'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_6():
    # Arrange
    data={'name':'proj6'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_7():
    # Arrange
    data={'name':'proj7'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_8():
    # Arrange
    data={'name':'proj8'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_9():
    # Arrange
    data={'name':'proj9'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_10():
    # Arrange
    data={'name':'proj10'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_11():
    # Arrange
    data={'name':'proj11'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_12():
    # Arrange
    data={'name':'proj12'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_13():
    # Arrange
    data={'name':'proj13'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_14():
    # Arrange
    data={'name':'proj14'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

def test_case_15():
    # Arrange
    data={'name':'proj15'}
    # Act
    r=client.post('/projects',json=data)
    # Assert
    assert r.status_code==200

