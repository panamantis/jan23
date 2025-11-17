# Test Suite

## Overview
Comprehensive test suite for the Jany23 TruthKit application framework. Tests cover virtual worlds, algorithm chains, APIs, storage, and integration scenarios.

## Test Structure

```
tests/
├── all_tests.py           # Test suite orchestrator
├── test_vworlds.py        # Virtual world tests
├── test_algchain_api.py   # Algorithm chain API tests
├── test_local.py          # Local system tests
└── __init__.py
```

## Running Tests

### Run All Tests
```bash
cd /home/user/jan23
python test_all.py
```

### Run Specific Test File
```bash
python -m pytest tests/test_vworlds.py -v
```

### Run With Coverage
```bash
pytest tests/ --cov=. --cov-report=html
```

## Test Files

### 1. all_tests.py

**Purpose**: Test orchestration and discovery

**Features**:
- Automatic test discovery
- Test suite aggregation
- Custom test runners
- Reporting

**Usage**:
```bash
python test_all.py
```

### 2. test_vworlds.py

**Purpose**: Virtual world functionality tests

**Test Cases**:
- VWorld creation and initialization
- CCM management within VWorlds
- VWorld persistence
- VWorld querying and iteration
- State management

**Example Tests**:
```python
import unittest
from VWORLD import VWORLD_ADMIN, A_VWORLD

class TestVWORLDS(unittest.TestCase):

    def test_vworld_creation(self):
        """Test creating a new virtual world"""
        admin = VWORLD_ADMIN()
        vworld = admin.query_world(name='test_world')
        self.assertIsNotNone(vworld)
        self.assertEqual(vworld.name, 'test_world')

    def test_vworld_iterator(self):
        """Test iterating all virtual worlds"""
        admin = VWORLD_ADMIN()
        count = 0
        for name, vworld in admin.iter_vworlds():
            count += 1
        self.assertGreater(count, 0)

    def test_ccm_management(self):
        """Test CCM addition and retrieval"""
        admin = VWORLD_ADMIN()
        vworld = admin.query_world(name='test_world')

        from CCM import A_CCM
        ccm = A_CCM(name='test_ccm')
        vworld.add_ccm(ccm)

        retrieved = vworld.query_ccm(ccm.id)
        self.assertEqual(retrieved.id, ccm.id)

    def test_vworld_persistence(self):
        """Test saving and loading VWorlds"""
        admin = VWORLD_ADMIN()
        vworld = admin.query_world(name='persist_test')

        from CCM import A_CCM
        ccm = A_CCM(name='persist_ccm')
        vworld.add_ccm(ccm)

        # Save
        admin.save_VWORLD(vworld)

        # Load
        loaded = admin.get_VWORLD(vworld.id)
        self.assertEqual(len(loaded.ccms), 1)
```

### 3. test_algchain_api.py

**Purpose**: Algorithm chain and API tests

**Test Cases**:
- Algorithm registration
- Chain execution
- API endpoints
- Caching behavior
- Error handling

**Example Tests**:
```python
import unittest
from algchain.THE_ALGCHAIN import THE_ALGCHAIN

class TestAlgchainAPI(unittest.TestCase):

    def test_algorithm_registration(self):
        """Test registering a new algorithm"""
        algchain = THE_ALGCHAIN()

        def test_alg(params):
            return params['input'] * 2

        algchain.register_algorithm('test_alg', test_alg)
        self.assertIn('test_alg', algchain.algorithms)

    def test_algchain_helper(self):
        """Test algorithm chain helper"""
        from algchain.algchain_api import ALGCHAIN_API_HELPER
        result = ALGCHAIN_API_HELPER.ping()
        self.assertTrue(result)

    def test_algorithm_execution(self):
        """Test executing an algorithm"""
        algchain = THE_ALGCHAIN()

        def add_alg(params):
            return params['a'] + params['b']

        algchain.register_algorithm('add', add_alg)
        result = algchain.execute('add', {'a': 5, 'b': 3})
        self.assertEqual(result, 8)

    def test_flask_api_health(self):
        """Test Flask API health check"""
        import requests
        try:
            response = requests.get('http://localhost:5005/')
            self.assertEqual(response.status_code, 200)
        except requests.exceptions.ConnectionError:
            self.skipTest("API server not running")
```

### 4. test_local.py

**Purpose**: Local system and integration tests

**Test Cases**:
- File system operations
- Database connectivity
- Service health checks
- Configuration loading

## Test Categories

### Unit Tests
**Purpose**: Test individual components in isolation

**Examples**:
- CCM creation and methods
- Storage helper operations
- Algorithm helper functions
- Utility functions

### Integration Tests
**Purpose**: Test component interactions

**Examples**:
- VWorld with CCM management
- Algorithm chain with storage
- API with database
- Service orchestration

### API Tests
**Purpose**: Test REST API endpoints

**Examples**:
- Endpoint availability
- Request/response format
- Error handling
- Authentication (when implemented)

### End-to-End Tests
**Purpose**: Test complete workflows

**Examples**:
- Create VWorld → Add CCM → Execute Algorithm → Save State
- API Request → Algorithm Execution → Response
- Service Start → Health Check → Activity Log

## Test Utilities

### Test Fixtures

```python
# tests/fixtures.py
import pytest
from VWORLD import VWORLD_ADMIN

@pytest.fixture
def vworld_admin():
    """Provide VWORLD_ADMIN instance"""
    return VWORLD_ADMIN()

@pytest.fixture
def test_vworld(vworld_admin):
    """Provide test VWorld"""
    return vworld_admin.query_world(name='test_world')

@pytest.fixture
def test_ccm():
    """Provide test CCM"""
    from CCM import A_CCM
    return A_CCM(name='test_ccm')
```

### Mock Objects

```python
# tests/mocks.py
class MockStorage:
    """Mock storage for testing"""
    def __init__(self):
        self.data = {}

    def db_put(self, id, table, data, name):
        key = f"{table}:{id}"
        self.data[key] = data

    def db_get(self, id, table, name):
        key = f"{table}:{id}"
        return self.data.get(key)
```

### Test Helpers

```python
# tests/helpers.py
def create_test_vworld(name='test'):
    """Create a test virtual world"""
    from VWORLD import VWORLD_ADMIN
    admin = VWORLD_ADMIN()
    return admin.query_world(name=name)

def cleanup_test_data():
    """Clean up test databases"""
    import os
    test_dbs = ['test_vworlds_db.sqlite', 'test_ccms_db.sqlite']
    for db in test_dbs:
        if os.path.exists(db):
            os.remove(db)
```

## Test Configuration

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --strict-markers
    --tb=short
    --cov=.
    --cov-report=term-missing
    --cov-report=html

markers =
    unit: Unit tests
    integration: Integration tests
    api: API tests
    slow: Slow running tests
```

### conftest.py

```python
# tests/conftest.py
import pytest
import os

@pytest.fixture(scope='session', autouse=True)
def setup_test_environment():
    """Setup test environment"""
    os.environ['TESTING'] = 'true'
    os.environ['DB_PATH'] = './test_dbs'
    yield
    # Teardown
    cleanup_test_databases()

@pytest.fixture(autouse=True)
def reset_state():
    """Reset state between tests"""
    # Clear caches, reset globals, etc.
    yield
```

## Coverage Goals

### Current Coverage
⚠️ **Overall**: <5%
- Virtual Worlds: ~10%
- Algorithm Chain: ~5%
- Storage: ~0%
- APIs: ~0%

### Target Coverage
🎯 **Overall**: >80%
- Virtual Worlds: >90%
- Algorithm Chain: >85%
- Storage: >95%
- APIs: >80%
- Core Services: >75%

## Writing New Tests

### Test Template

```python
import unittest

class TestNewFeature(unittest.TestCase):
    """Test suite for new feature"""

    def setUp(self):
        """Setup run before each test"""
        self.resource = create_test_resource()

    def tearDown(self):
        """Cleanup run after each test"""
        cleanup_test_resource(self.resource)

    def test_feature_basic(self):
        """Test basic feature functionality"""
        result = self.resource.do_something()
        self.assertEqual(result, expected_value)

    def test_feature_error_handling(self):
        """Test error handling"""
        with self.assertRaises(ValueError):
            self.resource.invalid_operation()

    def test_feature_edge_case(self):
        """Test edge case"""
        result = self.resource.edge_case_operation()
        self.assertTrue(result)
```

### Test Naming Conventions

- **Test files**: `test_<module>.py`
- **Test classes**: `Test<Feature>`
- **Test methods**: `test_<specific_behavior>`

**Examples**:
- `test_vworld_creation`
- `test_ccm_persistence`
- `test_api_authentication`

### Assertion Best Practices

```python
# Good: Specific assertions
self.assertEqual(result, 42)
self.assertIsNotNone(vworld)
self.assertIn('key', dictionary)

# Bad: Generic assertions
self.assertTrue(result == 42)
self.assertTrue(vworld is not None)
self.assertTrue('key' in dictionary)
```

## Continuous Integration

### GitHub Actions

```yaml
# .github/workflows/test.yml
name: Run Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest tests/ --cov=. --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v2
```

## Debugging Tests

### Running Specific Test

```bash
# Run single test method
pytest tests/test_vworlds.py::TestVWORLDS::test_vworld_creation -v

# Run with pdb on failure
pytest tests/test_vworlds.py --pdb

# Run with print statements visible
pytest tests/test_vworlds.py -s
```

### Test Debugging Tools

```python
# Add breakpoint in test
def test_feature(self):
    result = function_under_test()
    import pdb; pdb.set_trace()  # Debugger will stop here
    self.assertEqual(result, expected)
```

## Performance Testing

### Load Tests

```python
import time
import unittest

class TestPerformance(unittest.TestCase):

    def test_vworld_creation_performance(self):
        """Test VWorld creation performance"""
        start = time.time()
        admin = VWORLD_ADMIN()
        for i in range(100):
            vworld = admin.query_world(name=f'perf_test_{i}')
        duration = time.time() - start

        # Should create 100 VWorlds in under 5 seconds
        self.assertLess(duration, 5.0)
```

## Test Data

### Test Database Setup

```python
# tests/test_data.py
TEST_VWORLD = {
    'id': 'test-vworld-123',
    'name': 'test_world',
    'ccms': {
        'ccm-1': {'name': 'test_ccm_1'},
        'ccm-2': {'name': 'test_ccm_2'},
    }
}

TEST_CCM = {
    'id': 'test-ccm-456',
    'name': 'test_ccm',
    'capabilities': ['cap1', 'cap2'],
}
```

## Future Test Enhancements

### Planned Improvements
- [ ] Increase coverage to >80%
- [ ] Add integration tests for all major workflows
- [ ] Implement performance benchmarks
- [ ] Add security vulnerability tests
- [ ] Create API contract tests
- [ ] Add load/stress testing
- [ ] Implement mutation testing
- [ ] Add visual regression testing (if UI added)

## Troubleshooting

### Common Test Issues

**Issue**: Tests fail with database locked
**Solution**: Use separate test database, close connections properly

**Issue**: Tests pass locally but fail in CI
**Solution**: Check environment variables, file paths, service availability

**Issue**: Flaky tests (intermittent failures)
**Solution**: Add proper setup/teardown, avoid timing dependencies, use mocks

## Best Practices

1. **Test Independence**: Each test should be independent
2. **Fast Tests**: Keep tests fast (<1s each when possible)
3. **Clear Assertions**: Use specific assertion methods
4. **Good Names**: Test names should describe what they test
5. **One Concept**: Test one concept per test method
6. **Arrange-Act-Assert**: Follow AAA pattern
7. **Don't Test Framework**: Test your code, not Flask/SQLite

## Related Documentation
- [Main README](../README.md) - Project overview
- [ARCHITECTURE.md](../ARCHITECTURE.md) - System architecture
- [Contributing Guide](../CONTRIBUTING.md) - Contribution guidelines

---

**Maintainer**: TruthKit Development Team
**Last Updated**: 2025-11-17
**Test Framework**: unittest + pytest
**Current Coverage**: <5% (Target: >80%)
**Status**: Needs significant expansion
