# Core1 - Core System Services

## Overview
Core1 provides essential system services for the TruthKit ecosystem, including service orchestration, activity monitoring, echo services, and bootstrap management. These services ensure continuous system operation and health.

## Architecture

```
core1/
├── SLA_AUTOSPAWN.py        # Service Level Agreement & Auto-spawn
├── activity_listener.py     # Flask-based activity monitoring (Port 5025)
├── tk_echoer.py            # TruthKit echo service
├── plinka_boot.py          # Entry point bootstrapping
├── attention_obj.py        # Attention management
├── core_ccm.py             # Core CCM initialization
├── requirements.txt        # Core-specific dependencies
└── __init__.py
```

## Core Services

### 1. SLA Auto-Spawn (`SLA_AUTOSPAWN.py`)

**Purpose**: Service Level Agreement enforcement and automatic service spawning

**Key Features**:
- Continuous service health monitoring
- Automatic restart of failed services
- Process lifecycle management
- Service status logging
- Configurable check intervals

**Architecture**:
```python
def run_sla_core1(check_interval=30):
    """
    Monitor and auto-spawn critical services
    """
    services = [
        'tk_echoer.py',
        'plinka_boot.py',
        'activity_listener.py'
    ]

    while True:
        for service in services:
            if not is_service_running(service):
                spawn_service(service)
                log(f'Spawned {service}')
        time.sleep(check_interval)
```

**Monitored Services**:
1. **TK Echoer** - Core echo service
2. **Plinka Boot** - Entry point management
3. **Activity Listener** - Activity monitoring API

**Usage**:
```bash
# Run SLA manager
python core1/SLA_AUTOSPAWN.py

# The service will continuously monitor and restart failed services
```

**Configuration**:
```python
# Configure in SLA_AUTOSPAWN.py
CHECK_INTERVAL = 30  # seconds between checks
LOG_DIR = './logs/sla'
AUTO_RESTART = True
MAX_RESTART_ATTEMPTS = 3
```

### 2. Activity Listener (`activity_listener.py`)

**Purpose**: Universal HTTP request monitoring and logging

**Key Features**:
- Flask-based REST API (Port 5025)
- Universal request logging
- HTTP metadata capture
- Persistent activity logs
- Waitress WSGI server for production
- Request serialization

**API Endpoints**:

#### GET /
```bash
curl http://localhost:5025/
# Returns: "Activity Listener is running"
```

#### POST /activity
```bash
curl -X POST http://localhost:5025/activity \
  -H "Content-Type: application/json" \
  -d '{
    "endpoint": "/api/execute",
    "method": "POST",
    "params": {"algorithm": "my_alg"},
    "timestamp": "2025-11-17T12:00:00Z"
  }'
```

**Architecture**:
```python
from flask import Flask, request
from waitress import serve
from paste.translogger import TransLogger

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return "Activity Listener is running"

@app.route('/activity', methods=['POST'])
def log_activity():
    data = request.get_json()
    # Log to database
    storage.db_put(
        id=generate_id(),
        table='activity',
        data=data,
        name='activity'
    )
    return {'status': 'logged'}

if __name__ == '__main__':
    # Production server with request logging
    serve(TransLogger(app), host='0.0.0.0', port=5025)
```

**Storage Structure**:
```python
{
    'id': 'activity-uuid',
    'endpoint': '/api/execute',
    'method': 'POST',
    'params': {...},
    'timestamp': '2025-11-17T12:00:00Z',
    'source_ip': '192.168.1.100',
    'user_agent': 'Mozilla/5.0...',
    'response_code': 200,
}
```

**Usage**:
```bash
# Run activity listener
python core1/activity_listener.py

# Service listens on port 5025
# All activity logged to database
```

### 3. TK Echoer (`tk_echoer.py`)

**Purpose**: TruthKit echo service for system health checks

**Key Features**:
- Simple echo endpoint
- Health check interface
- Uptime monitoring
- Response time tracking

**Usage**:
```bash
# Run echo service
python core1/tk_echoer.py

# Test echo
curl http://localhost:5026/echo
# Returns: {"status": "ok", "message": "echo"}
```

**Purpose in System**:
- SLA monitors this service
- Health check for system status
- Simple service to verify system is responsive

### 4. Plinka Boot (`plinka_boot.py`)

**Purpose**: Entry point bootstrapping and pathway initialization

**Key Features**:
- Entry point registration
- Pathway initialization
- Bootstrap sequence management
- Startup coordination

**Bootstrap Sequence**:
```python
def plinka_boot():
    """
    1. Initialize core systems
    2. Register entry points
    3. Load pathways
    4. Activate monitoring
    """
    init_core_systems()
    register_entry_points()
    load_pathways()
    activate_monitoring()
```

**Usage**:
```bash
# Run plinka boot
python core1/plinka_boot.py

# Initializes all entry points and pathways
```

### 5. Attention Object (`attention_obj.py`)

**Purpose**: Attention management and focus coordination

**Key Features**:
- Attention tracking
- Focus management
- Priority coordination
- Resource allocation

**Usage**:
```python
from core1.attention_obj import Attention

attention = Attention()
attention.focus_on('task_id', priority=10)
attention.get_current_focus()
```

### 6. Core CCM (`core_ccm.py`)

**Purpose**: Core CCM initialization and management

**Key Features**:
- Core CCM setup
- Initial capability registration
- System CCM management

**Usage**:
```python
from core1.core_ccm import init_core_ccms

# Initialize core CCMs at startup
core_ccms = init_core_ccms()
```

## Service Orchestration

### SLA Auto-Spawn Flow

```
[SLA_AUTOSPAWN starts]
        │
        ▼
   [Check services]
        │
        ├─► [tk_echoer running?] ──NO──► [Spawn tk_echoer]
        │                          └─────► [Log event]
        │
        ├─► [plinka_boot running?] ──NO──► [Spawn plinka_boot]
        │                           └─────► [Log event]
        │
        └─► [activity_listener running?] ──NO──► [Spawn activity_listener]
                                           └─────► [Log event]
        │
        ▼
   [Sleep 30s]
        │
        └──► [Repeat]
```

### Activity Logging Flow

```
[External Request]
        │
        ▼
[Application Endpoint]
        │
        ▼
[Extract Metadata]
        │
        ├─► endpoint
        ├─► method
        ├─► params
        ├─► timestamp
        ├─► source_ip
        └─► user_agent
        │
        ▼
[POST to Activity Listener]
        │
        ▼
[Activity Listener receives]
        │
        ▼
[Store in database]
        │
        ▼
[Return success]
```

## Integration Examples

### Integrating Activity Logging in Your API

```python
from flask import Flask, request
import requests

app = Flask(__name__)
ACTIVITY_LISTENER_URL = 'http://localhost:5025/activity'

def log_activity(endpoint, method, params):
    """Log activity to Activity Listener"""
    try:
        requests.post(ACTIVITY_LISTENER_URL, json={
            'endpoint': endpoint,
            'method': method,
            'params': params,
            'timestamp': datetime.utcnow().isoformat(),
        })
    except Exception as e:
        print(f"Failed to log activity: {e}")

@app.route('/api/execute', methods=['POST'])
def execute_algorithm():
    params = request.get_json()

    # Log this activity
    log_activity('/api/execute', 'POST', params)

    # Process request
    result = process_algorithm(params)

    return result
```

### Monitoring Service Health

```python
import requests

def check_service_health():
    """Check health of core services"""
    services = {
        'activity_listener': 'http://localhost:5025/',
        'tk_echoer': 'http://localhost:5026/echo',
    }

    health = {}
    for name, url in services.items():
        try:
            response = requests.get(url, timeout=5)
            health[name] = response.status_code == 200
        except:
            health[name] = False

    return health

# Usage
health = check_service_health()
if not all(health.values()):
    print("⚠️  Some services are down!")
```

## Configuration

### Environment Variables

```bash
# SLA Configuration
export SLA_CHECK_INTERVAL=30
export SLA_MAX_RESTARTS=3
export SLA_LOG_DIR=./logs/sla

# Activity Listener Configuration
export ACTIVITY_LISTENER_PORT=5025
export ACTIVITY_LISTENER_HOST=0.0.0.0
export ACTIVITY_LOG_DB=./storage_dbs/activity_db.sqlite

# TK Echoer Configuration
export TK_ECHOER_PORT=5026
```

### Requirements (`requirements.txt`)

```
flask
waitress
paste  # For TransLogger
requests
```

### Installation

```bash
cd /home/user/jan23/core1
pip install -r requirements.txt
```

## Deployment

### Development Mode

```bash
# Terminal 1: Start SLA Auto-Spawn
python core1/SLA_AUTOSPAWN.py

# Terminal 2: Start Activity Listener manually (for debugging)
python core1/activity_listener.py

# Terminal 3: Start TK Echoer manually
python core1/tk_echoer.py
```

### Production Mode

```bash
# Start SLA Auto-Spawn (will manage all other services)
nohup python core1/SLA_AUTOSPAWN.py > logs/sla.log 2>&1 &

# SLA will automatically start and monitor:
# - activity_listener
# - tk_echoer
# - plinka_boot
```

### Systemd Service (Linux)

```ini
# /etc/systemd/system/truthkit-core1.service
[Unit]
Description=TruthKit Core1 Services
After=network.target

[Service]
Type=simple
User=truthkit
WorkingDirectory=/home/user/jan23
ExecStart=/usr/bin/python3 core1/SLA_AUTOSPAWN.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable truthkit-core1
sudo systemctl start truthkit-core1
sudo systemctl status truthkit-core1
```

## Monitoring and Logging

### Log Structure

```
logs/
├── sla/
│   ├── sla_2025-11-17.log
│   └── spawns.log
├── activity/
│   └── activity_2025-11-17.log
└── services/
    ├── tk_echoer.log
    └── plinka_boot.log
```

### Log Format

```
[2025-11-17 12:00:00] INFO: Service check started
[2025-11-17 12:00:01] INFO: tk_echoer is running
[2025-11-17 12:00:01] INFO: plinka_boot is running
[2025-11-17 12:00:01] WARNING: activity_listener not running
[2025-11-17 12:00:02] INFO: Spawning activity_listener
[2025-11-17 12:00:03] INFO: activity_listener spawned successfully
```

### Monitoring Dashboard

```python
def get_service_status():
    """Get real-time service status"""
    return {
        'sla_running': check_process('SLA_AUTOSPAWN.py'),
        'services': {
            'tk_echoer': check_service_health('http://localhost:5026'),
            'activity_listener': check_service_health('http://localhost:5025'),
            'plinka_boot': check_process('plinka_boot.py'),
        },
        'uptime': get_system_uptime(),
        'restarts_today': count_restarts_today(),
    }
```

## Troubleshooting

### Common Issues

**Issue**: Services not auto-spawning
**Solution**: Check SLA_AUTOSPAWN is running: `ps aux | grep SLA_AUTOSPAWN`

**Issue**: Port 5025 already in use
**Solution**: Kill existing process: `lsof -ti:5025 | xargs kill -9`

**Issue**: Activity logs not persisting
**Solution**: Check database permissions and disk space

**Issue**: Services respawning in loop
**Solution**: Check service logs for startup errors, increase restart delay

## Best Practices

### 1. Service Design
- Keep services lightweight
- Implement proper health checks
- Log all important events
- Handle errors gracefully

### 2. Monitoring
- Log service starts/stops
- Track restart counts
- Monitor response times
- Alert on repeated failures

### 3. Deployment
- Use systemd or supervisor for production
- Configure automatic restarts
- Set resource limits
- Implement log rotation

## Related Documentation
- [Main README](../README.md) - Project overview
- [ARCHITECTURE.md](../ARCHITECTURE.md) - System architecture
- [Algorithm Chain README](../algchain/README.md) - Algorithm chain services

---

**Maintainer**: TruthKit Development Team
**Last Updated**: 2025-11-17
**Services**: 3 core services + 1 orchestrator
**Status**: Production-ready
