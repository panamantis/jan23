# Algorithm Chain System

## Overview
The Algorithm Chain System is a sophisticated orchestration framework for composing, executing, and managing algorithm pipelines. It provides sandboxed execution, intelligent caching, API integration, and seamless integration with the OpenAI GPT engine.

## Architecture

```
algchain/
├── THE_ALGCHAIN.py           # Main orchestrator
├── AN_ALG.py                 # Algorithm helper and base algorithms
├── EXECUTOR_ABSTRACT.py      # Abstract execution framework
├── EXE_SANDBOX.py            # Sandboxed algorithm execution
├── algchain_api.py           # RESTful API interface
├── algchain_api_flask.py     # Flask-based web API (Port 5005)
├── alg_tools_list.py         # Algorithm tools registry
├── micro_algs/               # Micro-algorithms framework
│   ├── base_micro_api.py     # Base API classes
│   └── raw_gpt_engine/       # OpenAI integration
│       ├── openai_api.py     # OpenAI API wrapper
│       └── gpt_algs.py       # GPT-powered algorithms
└── storage_dbs/              # Algorithm storage
```

## Core Components

### 1. THE_ALGCHAIN
**Purpose**: Main algorithm chain orchestrator

**Key Responsibilities**:
- Algorithm registration and discovery
- Chain construction and management
- Pipeline execution coordination
- Result caching and retrieval

**Usage**:
```python
from algchain.THE_ALGCHAIN import THE_ALGCHAIN

algchain = THE_ALGCHAIN()
algchain.register_algorithm('my_alg', my_algorithm_func)
result = algchain.execute_chain([
    ('alg1', params1),
    ('alg2', params2),
])
```

### 2. EXECUTOR_ABSTRACT
**Purpose**: Abstract execution framework

**Key Features**:
- Command execution abstraction
- Process lifecycle management
- Background execution support
- Error handling and logging

**Design Pattern**: Template Method Pattern

### 3. EXE_SANDBOX
**Purpose**: Isolated algorithm execution environment

**Key Features**:
- Safe algorithm execution
- Resource isolation
- Error containment
- Performance monitoring

**Security**: Prevents algorithm code from affecting system stability

### 4. Flask API (Port 5005)
**Purpose**: RESTful interface for algorithm execution

**Endpoints**:
- `/api/execute` - Execute algorithm chain
- `/api/algorithms` - List available algorithms
- `/api/suggest` - Get algorithm suggestions via CAPEX

**Configuration**:
- CORS enabled for cross-origin requests
- JSON request/response format
- Error handling with proper HTTP status codes

## Micro-Algorithms Framework

### Base API (`micro_algs/base_micro_api.py`)

**Base Classes**:

#### BaseMicroAPI
```python
class BaseMicroAPI(object):
    """Base class for all micro-algorithms"""
    def execute(self, params):
        raise NotImplementedError
```

#### LLMicroAPI
```python
class LLMicroAPI(BaseMicroAPI):
    """Language model micro-API"""
    def __init__(self):
        self.openai_engine = OPENAI_Engine()

    def execute(self, params):
        return self.openai_engine.ask_chatgpt(params['question'])
```

#### NLPMicroAPI
```python
class NLPMicroAPI(BaseMicroAPI):
    """NLP processing micro-API"""
    def execute(self, params):
        return self.process_text(params['text'])
```

### OpenAI Integration (`micro_algs/raw_gpt_engine/`)

#### OPENAI_Engine (`openai_api.py`)

**Key Features**:
- OpenAI ChatGPT API integration
- Intelligent response caching
- Message history logging
- Performance tracking
- Configuration management via `config.ini`

**Configuration** (`config.ini`):
```ini
[openai]
api_key = sk-your-api-key-here
model = gpt-3.5-turbo
```

**Caching Strategy**:
1. Generate question hash as ID
2. Check cache database first
3. Call OpenAI API if not cached
4. Store response in cache
5. Log message history
6. Return response

**Usage**:
```python
from algchain.micro_algs.raw_gpt_engine.openai_api import OPENAI_Engine

engine = OPENAI_Engine()
response = engine.ask_chatgpt("What is the meaning of life?", cache=True)
```

**Databases**:
- `openai_qa` - Question/answer cache
- `openai_messages` - Complete message history

#### GPT Algorithms (`gpt_algs.py`)

**Purpose**: AI-powered algorithm implementations

**Features**:
- Algorithm enhancement via AI
- Natural language processing
- Context-aware responses
- Algorithm optimization suggestions

## Algorithm Helper (`AN_ALG.py`)

**Purpose**: Utility functions for algorithm management

**Key Features**:
- Algorithm discovery
- Algorithm execution helpers
- Parameter validation
- Result formatting

**Example Algorithms**:
```python
def alg_add_name_attribute_to_ccm(ccm):
    """Auto-complete CCM name attribute"""
    if not ccm.name:
        ccm.name = f"CCM_{ccm.id[:8]}"
    return ccm
```

## API Usage Examples

### Execute Algorithm via REST API
```bash
curl -X POST http://localhost:5005/api/execute \
  -H "Content-Type: application/json" \
  -d '{
    "algorithm": "my_algorithm",
    "parameters": {
      "input": "test data"
    }
  }'
```

### Get Algorithm Suggestions
```bash
curl http://localhost:5005/api/suggest?need=text_processing
```

### List Available Algorithms
```bash
curl http://localhost:5005/api/algorithms
```

## Running the API Server

### Development Mode
```bash
cd /home/user/jan23
python algchain/algchain_api_flask.py
```

### Production Mode (with Waitress)
```python
from waitress import serve
from algchain.algchain_api_flask import app

serve(app, host='0.0.0.0', port=5005)
```

## Storage

### Algorithm Storage Location
- Path: `algchain/storage_dbs/`
- Database: `algchain_db.sqlite`
- Keys: Algorithm UUID
- Values: Algorithm state and results

### Cache Storage
- Results cached to minimize redundant computation
- TTL-based cache expiration (configurable)
- Per-algorithm cache configuration

## Integration with CAPEX

The Algorithm Chain System integrates with CAPEX (Capability Exchange) for intelligent algorithm selection:

1. User specifies need/capability
2. CAPEX matches need to available algorithms
3. Suggested algorithms returned
4. User selects algorithm
5. Algorithm chain executes via this system

## Error Handling

### Exception Types
- `AlgorithmNotFoundError` - Algorithm doesn't exist
- `ExecutionError` - Algorithm execution failed
- `SandboxError` - Sandbox security violation
- `APIError` - OpenAI API call failed

### Error Response Format
```json
{
  "error": true,
  "message": "Algorithm execution failed",
  "details": "Division by zero in algorithm step 3",
  "timestamp": "2025-11-17T12:00:00Z"
}
```

## Performance Considerations

### Optimization Strategies
1. **Caching**: Aggressive caching of algorithm results
2. **Lazy Loading**: Load algorithms only when needed
3. **Connection Pooling**: Reuse database connections
4. **Async Execution**: Non-blocking algorithm execution (planned)

### Current Limitations
- Synchronous execution only
- Single-process architecture
- SQLite write locks under high load
- No distributed execution

### Scaling Path
1. Implement message queue (Celery/RabbitMQ)
2. Worker pool for parallel execution
3. Distributed caching (Redis)
4. Load balancing across multiple instances

## Security

### Current Security Measures
- Sandbox execution isolation
- API key stored in gitignored config.ini
- Input parameter validation (basic)

### Security Recommendations
1. Add API authentication (JWT tokens)
2. Implement rate limiting
3. Enhanced input validation
4. Add HTTPS support
5. Algorithm code signing

## Testing

### Test Files
- `tests/test_algchain_api.py` - API endpoint tests

### Running Tests
```bash
cd /home/user/jan23
python -m pytest tests/test_algchain_api.py -v
```

### Test Coverage
⚠️ **Current**: Minimal coverage
🎯 **Target**: >80% coverage

## Dependencies

### Required Packages
- `flask` - Web framework
- `flask-cors` - CORS support
- `sqlitedict` - Database interface
- `openai` - OpenAI API client (if using GPT features)

### Installation
```bash
pip install -r requirements.txt
```

## Configuration

### Environment Variables
- `ALGCHAIN_PORT` - API server port (default: 5005)
- `ALGCHAIN_HOST` - API server host (default: 0.0.0.0)
- `ALGCHAIN_DEBUG` - Debug mode (default: False)

### Config Files
- `micro_algs/raw_gpt_engine/config.ini` - OpenAI configuration

## Future Enhancements

### Planned Features
- [ ] Async algorithm execution
- [ ] WebSocket support for real-time updates
- [ ] Algorithm marketplace
- [ ] Visual algorithm chain builder
- [ ] Advanced monitoring and metrics
- [ ] Multi-LLM support (Claude, Gemini, etc.)
- [ ] Algorithm versioning
- [ ] A/B testing framework

## Troubleshooting

### Common Issues

**Issue**: API server won't start
**Solution**: Check port 5005 is available: `lsof -i :5005`

**Issue**: OpenAI API calls failing
**Solution**: Verify `config.ini` exists and has valid API key

**Issue**: Algorithm execution timeout
**Solution**: Increase timeout in `EXE_SANDBOX.py` configuration

**Issue**: Cache not working
**Solution**: Check database permissions and disk space

## Contributing

When adding new algorithms:
1. Extend `BaseMicroAPI` for micro-algorithms
2. Register algorithm in `alg_tools_list.py`
3. Add tests in `tests/test_algchain_api.py`
4. Update documentation

## Related Documentation
- [Main README](../README.md) - Project overview
- [ARCHITECTURE.md](../ARCHITECTURE.md) - System architecture
- [VWORLD README](../vworlds/README.md) - Virtual world integration
- [Storage README](../ystorage/README.md) - Storage system

---

**Maintainer**: TruthKit Development Team
**Last Updated**: 2025-11-17
**API Version**: 1.0
**Status**: Beta
