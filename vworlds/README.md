# Virtual Worlds (VWorlds) System

## Overview
The Virtual Worlds system provides isolated, persistent problem domains for managing different aspects of the TruthKit ecosystem. Each virtual world has its own CCM management, algorithm chains, and persistent state, enabling parallel, independent operation of multiple problem domains.

## Architecture

```
vworlds/
├── jon_vworld.py              # Personal development world
├── daily_vworld.py            # Daily operations world
├── jon_admins_tk_vworld.py    # Administrative TruthKit world
├── TK_SYSTEM_VWORLD.py        # Core TruthKit system world
├── TKMACHINE_vworld.py        # Machine-level operations world
├── TKOS_VWORLD_ALGS.py        # TKOS algorithms
├── vworld_lists.py            # Virtual world registry
├── LOCAL_CAPABILITIES/         # Local capability definitions
│   ├── codebase_caps.py
│   └── __init__.py
└── SAAS/                      # Software-as-a-Service world
    ├── saas_base.py
    ├── saas_bot.py
    └── domain_product/
        └── base_domain.py
```

## Core Concepts

### What is a Virtual World?

A **Virtual World (VWorld)** is an isolated environment that encapsulates:
- **CCM Management**: Collection of Capability Content Management objects
- **State Persistence**: Complete world state stored in SQLite
- **Independent Algorithms**: World-specific algorithm chains
- **Resource Isolation**: Separate resources and configurations
- **Problem Domain Focus**: Dedicated to a specific problem area

### VWorld Lifecycle

```
[Create VWorld]
      │
      ▼
[Auto-init from DB] ──► [Restore CCMs]
      │                        │
      │                        ▼
      ▼                  [Load State]
[Initialize New]              │
      │                        │
      └────────┬───────────────┘
               ▼
         [Active VWorld]
               │
               ├──► [Add/Query CCMs]
               ├──► [Execute Algorithms]
               ├──► [Modify State]
               │
               ▼
         [Save to DB]
               │
               ▼
         [Persistent Storage]
```

## Base Classes

### A_VWORLD

**Location**: `../VWORLD.py`

**Purpose**: Base class for all virtual worlds

**Key Features**:
```python
class A_VWORLD(A_CCM):
    def __init__(self, name='', id='', dd={}, auto_db_init=True):
        self.ccms = {}  # Dictionary of managed CCMs
        if auto_db_init:
            self.auto_init()  # Load from database

    def add_ccm(self, ccm):
        """Add CCM to this world"""

    def query_ccm(self, ccm_id):
        """Query CCM by ID"""

    def dump(self):
        """Serialize world to dictionary"""

    def auto_init(self):
        """Load world state from database"""
```

**Inheritance**:
- Inherits from `A_CCM` for unified capability management
- All VWorlds can be treated as CCMs themselves
- Enables nested world structures

### VWORLD_ADMIN

**Location**: `../VWORLD.py`

**Purpose**: Administrative interface for VWorld management

**Key Methods**:
```python
class VWORLD_ADMIN(object):
    def query_world(self, name):
        """Get existing or create new VWorld"""

    def save_VWORLD(self, vworld):
        """Persist VWorld to database"""

    def get_VWORLD(self, vworld_id):
        """Load VWorld by ID"""

    def iter_vworlds(self):
        """Iterate all registered VWorlds"""
```

## Specialized Virtual Worlds

### 1. Jon VWorld (`jon_vworld.py`)

**Purpose**: Personal development environment and project management

**Features**:
- Project tracking and management
- Development task coordination
- Personal workflow automation
- Codebase capabilities integration

**Use Cases**:
- Managing personal projects
- Tracking development tasks
- Coordinating code changes
- Personal knowledge management

### 2. Daily VWorld (`daily_vworld.py`)

**Purpose**: Daily operations and routine management

**Features**:
- Daily task scheduling
- Routine automation
- Activity tracking
- Habit management

**Use Cases**:
- Daily standup tracking
- Routine task execution
- Time management
- Activity logging

### 3. TK System VWorld (`TK_SYSTEM_VWORLD.py`)

**Purpose**: Core TruthKit system management

**Features**:
- System configuration management
- Core capability registry
- System health monitoring
- Configuration state

**Use Cases**:
- System initialization
- Configuration management
- Core capability registration
- System state persistence

### 4. TK Machine VWorld (`TKMACHINE_vworld.py`)

**Purpose**: Machine-level operations and system integration

**Features**:
- Process management
- System resource monitoring
- Machine state tracking
- Low-level system operations

**Use Cases**:
- Process lifecycle management
- Resource utilization tracking
- System health monitoring
- Hardware integration

### 5. Jon Admins TK VWorld (`jon_admins_tk_vworld.py`)

**Purpose**: Administrative functions and system management

**Features**:
- User management
- Permission control
- System administration
- Configuration management

**Use Cases**:
- System administration tasks
- User and permission management
- Configuration updates
- Administrative workflows

## TKOS Algorithms (`TKOS_VWORLD_ALGS.py`)

**Purpose**: TKOS-specific algorithms for virtual world management

**Features**:
- World state algorithms
- CCM management algorithms
- World coordination algorithms
- Observational system integration

## Virtual World Registry (`vworld_lists.py`)

**Purpose**: Central registry of all available virtual worlds

**Structure**:
```python
VWORLD_REGISTRY = {
    'jon_vworld': JonVWorld,
    'daily_vworld': DailyVWorld,
    'tk_system_vworld': TKSystemVWorld,
    'tkmachine_vworld': TKMachineVWorld,
    'jon_admins_tk_vworld': JonAdminsTKVWorld,
}
```

## Local Capabilities (`LOCAL_CAPABILITIES/`)

**Purpose**: Define local capabilities available to virtual worlds

**Key Files**:
- `codebase_caps.py` - Codebase-specific capabilities

**Capability Definition**:
```python
class CodebaseCapability:
    def __init__(self):
        self.name = "codebase_analysis"
        self.description = "Analyze codebase structure"
        self.methods = ['analyze', 'search', 'modify']
```

## SAAS Virtual World (`SAAS/`)

**Purpose**: Software-as-a-Service virtual world for multi-tenant applications

**Components**:
- `saas_base.py` - Base SAAS implementation
- `saas_bot.py` - SAAS bot for automation
- `domain_product/base_domain.py` - Domain product base

**Use Cases**:
- Multi-tenant application management
- SAAS product deployment
- Customer domain isolation
- Product-specific workflows

## Usage Examples

### Creating a New Virtual World

```python
from VWORLD import VWORLD_ADMIN

admin = VWORLD_ADMIN()

# Create or get existing world
my_world = admin.query_world(name='my_custom_world')

# Add CCMs to the world
from CCM import A_CCM
ccm = A_CCM(name='example_ccm')
my_world.add_ccm(ccm)

# Save world state
admin.save_VWORLD(my_world)
```

### Querying CCMs in a Virtual World

```python
# Get a virtual world
vworld = admin.query_world(name='jon_vworld')

# Query CCM by ID
ccm = vworld.query_ccm(ccm_id='abc-123')

# Iterate all CCMs
for ccm_id, ccm in vworld.ccms.items():
    print(f"CCM: {ccm.name} - {ccm_id}")
```

### Iterating All Virtual Worlds

```python
from VWORLD import VWORLD_ADMIN

admin = VWORLD_ADMIN()

# Iterate all registered worlds
for vworld_name, vworld in admin.iter_vworlds():
    print(f"VWorld: {vworld_name}")
    print(f"  CCMs: {len(vworld.ccms)}")
    print(f"  ID: {vworld.id}")
```

### Persisting and Restoring State

```python
# Save current state
admin.save_VWORLD(my_world)

# Later, restore from database
restored_world = admin.get_VWORLD(my_world.id)

# Verify state preserved
assert restored_world.name == my_world.name
assert len(restored_world.ccms) == len(my_world.ccms)
```

## Database Storage

### Storage Location
- Database: `storage_dbs/vworlds_db.sqlite`
- Table: `vworlds`
- Key: VWorld UUID
- Value: Serialized VWorld dictionary

### Data Structure
```python
{
    'id': 'vworld-uuid',
    'name': 'my_world',
    'ccms': {
        'ccm-id-1': {...},
        'ccm-id-2': {...},
    },
    'created': '2025-11-17T12:00:00Z',
    'modified': '2025-11-17T14:30:00Z',
}
```

## Integration with Other Systems

### CCM Integration
```python
# VWorld inherits from A_CCM
vworld = A_VWORLD(name='example')
# VWorld can be treated as a CCM
capabilities = vworld.capabilities
```

### Algorithm Chain Integration
```python
# Execute algorithm in context of VWorld
from algchain.THE_ALGCHAIN import THE_ALGCHAIN

algchain = THE_ALGCHAIN()
result = algchain.execute_in_world(
    vworld=my_world,
    algorithm='process_ccms',
    params={}
)
```

### TKOS Integration
```python
# VWorld activity tracking
from TKOS import TKOS_SPACE

tkos = TKOS_SPACE()
tkos.track_activity(vworld=my_world, event='ccm_added')
```

## Best Practices

### 1. World Design
- **Single Responsibility**: Each world should focus on one problem domain
- **Clear Boundaries**: Define clear interfaces between worlds
- **State Management**: Keep world state minimal and well-defined
- **Persistence**: Save world state regularly

### 2. CCM Management
- **Unique IDs**: Ensure CCM IDs are unique within world
- **Naming Conventions**: Use consistent naming for CCMs
- **Cleanup**: Remove unused CCMs to prevent bloat
- **Validation**: Validate CCM state before adding to world

### 3. Performance
- **Lazy Loading**: Load worlds only when needed
- **Caching**: Cache frequently accessed worlds
- **Batch Operations**: Batch CCM operations when possible
- **Indexing**: Use proper indexing for CCM queries

### 4. Security
- **Isolation**: Maintain strict world isolation
- **Access Control**: Implement world-level access control
- **Validation**: Validate all world state modifications
- **Auditing**: Log all world state changes

## Testing

### Test Files
- `../tests/test_vworlds.py` - VWorld functionality tests

### Running Tests
```bash
cd /home/user/jan23
python -m pytest tests/test_vworlds.py -v
```

### Test Coverage
⚠️ **Current**: Minimal coverage
🎯 **Target**: >80% coverage

## Troubleshooting

### Common Issues

**Issue**: VWorld not loading from database
**Solution**: Check database file exists and is readable

**Issue**: CCM not found in world
**Solution**: Verify CCM was added and world was saved

**Issue**: State not persisting
**Solution**: Ensure `admin.save_VWORLD()` is called after modifications

**Issue**: World ID conflicts
**Solution**: Use UUIDs for world IDs, never manual assignment

## Future Enhancements

### Planned Features
- [ ] World templates for common patterns
- [ ] Inter-world communication protocol
- [ ] World versioning and migration
- [ ] World cloning and forking
- [ ] Advanced query language for CCMs
- [ ] World-level permissions and access control
- [ ] World analytics and monitoring
- [ ] Automatic world backup and restore

## Contributing

When creating new virtual worlds:
1. Extend `A_VWORLD` base class
2. Define world-specific capabilities
3. Register in `vworld_lists.py`
4. Add tests in `../tests/test_vworlds.py`
5. Document world purpose and usage

## Related Documentation
- [Main README](../README.md) - Project overview
- [ARCHITECTURE.md](../ARCHITECTURE.md) - System architecture
- [CCM Documentation](../CCM.py) - CCM base class
- [TKOS Documentation](../TKOS.py) - Observational system

---

**Maintainer**: TruthKit Development Team
**Last Updated**: 2025-11-17
**Virtual Worlds**: 5+ specialized worlds
**Status**: Production-ready core, beta extensions
