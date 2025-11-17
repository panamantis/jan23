"""
pytest configuration and fixtures for Jany23 TruthKit tests
"""
import pytest
import os
import tempfile
import shutil
from pathlib import Path


@pytest.fixture(scope='session', autouse=True)
def setup_test_environment():
    """Setup test environment before any tests run"""
    # Set testing environment variables
    os.environ['TESTING'] = 'true'
    os.environ['TK_TEST_MODE'] = 'true'

    # Create temporary test database directory
    test_db_dir = tempfile.mkdtemp(prefix='tk_test_dbs_')
    os.environ['TK_TEST_DB_DIR'] = test_db_dir

    print(f"\n🧪 Test environment initialized")
    print(f"   Test DB dir: {test_db_dir}")

    yield

    # Teardown: Clean up test databases
    if os.path.exists(test_db_dir):
        shutil.rmtree(test_db_dir)
    print(f"\n🧹 Test environment cleaned up")


@pytest.fixture(autouse=True)
def reset_global_state():
    """Reset global state between tests"""
    # Clear any module-level caches or singletons
    yield
    # Cleanup after test


@pytest.fixture
def temp_dir():
    """Provide a temporary directory for test"""
    tmpdir = tempfile.mkdtemp(prefix='tk_test_')
    yield tmpdir
    # Cleanup
    if os.path.exists(tmpdir):
        shutil.rmtree(tmpdir)


@pytest.fixture
def test_storage_dir(temp_dir):
    """Provide a test storage directory"""
    storage_dir = os.path.join(temp_dir, 'storage_dbs')
    os.makedirs(storage_dir, exist_ok=True)
    return storage_dir


@pytest.fixture
def vworld_admin(test_storage_dir):
    """Provide a VWORLD_ADMIN instance with test storage"""
    from VWORLD import VWORLD_ADMIN

    # Temporarily override storage directory
    admin = VWORLD_ADMIN()
    original_storage_dir = admin.Storage.storage_dir
    admin.Storage.storage_dir = test_storage_dir

    yield admin

    # Restore original storage directory
    admin.Storage.storage_dir = original_storage_dir


@pytest.fixture
def test_vworld(vworld_admin):
    """Provide a test virtual world"""
    vworld = vworld_admin.query_world(name='test_world')
    yield vworld
    # Cleanup handled by test_storage_dir


@pytest.fixture
def test_ccm():
    """Provide a test CCM instance"""
    from CCM import A_CCM
    ccm = A_CCM(name='test_ccm', dd={'test_attr': 'test_value'})
    return ccm


@pytest.fixture
def multiple_test_ccms():
    """Provide multiple test CCM instances"""
    from CCM import A_CCM
    return [
        A_CCM(name=f'test_ccm_{i}', dd={'index': i})
        for i in range(5)
    ]


@pytest.fixture
def mock_storage():
    """Provide a mock storage for testing"""
    class MockStorage:
        def __init__(self):
            self.data = {}

        def db_put(self, id, table, data, name):
            key = f"{name}:{table}:{id}"
            self.data[key] = data

        def db_get(self, id, table, name):
            key = f"{name}:{table}:{id}"
            return self.data.get(key)

        def db_delete(self, id, table, name):
            key = f"{name}:{table}:{id}"
            if key in self.data:
                del self.data[key]

    return MockStorage()


@pytest.fixture
def algchain_instance():
    """Provide an algorithm chain instance"""
    from algchain.THE_ALGCHAIN import THE_ALGCHAIN
    return THE_ALGCHAIN()


@pytest.fixture
def test_algorithm():
    """Provide a simple test algorithm function"""
    def simple_add_algorithm(params):
        """Test algorithm that adds two numbers"""
        return params.get('a', 0) + params.get('b', 0)

    return simple_add_algorithm


@pytest.fixture
def test_algorithms():
    """Provide multiple test algorithm functions"""
    def add_algorithm(params):
        return params['a'] + params['b']

    def multiply_algorithm(params):
        return params['a'] * params['b']

    def concat_algorithm(params):
        return str(params['a']) + str(params['b'])

    return {
        'add': add_algorithm,
        'multiply': multiply_algorithm,
        'concat': concat_algorithm,
    }


@pytest.fixture
def api_client():
    """Provide a Flask test client for API testing"""
    try:
        from algchain.algchain_api_flask import app
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client
    except ImportError:
        pytest.skip("Flask app not available")


@pytest.fixture
def sample_vworld_data():
    """Provide sample VWorld data for testing"""
    return {
        'id': 'test-vworld-123',
        'name': 'test_world',
        'ccms': {
            'ccm-1': {'name': 'test_ccm_1', 'id': 'ccm-1'},
            'ccm-2': {'name': 'test_ccm_2', 'id': 'ccm-2'},
        },
        'created': '2025-11-17T12:00:00Z',
    }


@pytest.fixture
def sample_ccm_data():
    """Provide sample CCM data for testing"""
    return {
        'id': 'test-ccm-456',
        'name': 'test_ccm',
        'dd': {
            'capabilities': ['cap1', 'cap2'],
            'needs': ['need1'],
        },
    }


# Cleanup helpers
def cleanup_test_databases(directory):
    """Remove all test database files"""
    if os.path.exists(directory):
        for file in Path(directory).glob('*.sqlite'):
            try:
                file.unlink()
            except Exception as e:
                print(f"Warning: Could not delete {file}: {e}")


# Test helpers
@pytest.fixture
def create_test_vworld_func(vworld_admin):
    """Factory fixture for creating test VWorlds"""
    def _create_vworld(name='test_world', num_ccms=0):
        from CCM import A_CCM
        vworld = vworld_admin.query_world(name=name)

        for i in range(num_ccms):
            ccm = A_CCM(name=f'ccm_{i}')
            vworld.add_ccm(ccm)

        return vworld

    return _create_vworld


# Performance testing helpers
@pytest.fixture
def benchmark_timer():
    """Provide a simple benchmark timer"""
    import time

    class Timer:
        def __init__(self):
            self.start_time = None
            self.end_time = None

        def start(self):
            self.start_time = time.time()

        def stop(self):
            self.end_time = time.time()

        @property
        def elapsed(self):
            if self.start_time and self.end_time:
                return self.end_time - self.start_time
            return None

    return Timer()
