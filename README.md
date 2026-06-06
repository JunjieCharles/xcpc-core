# xcpc-core

Reusable Python package for XCPC standings data.

It provides:

- Shared standings models: `ProblemStatus`, `TeamStanding`, `ContestStandings`.
- Canonical ranking helper: `calculate_canonical_ranks`.
- Data sources and generators for XCPCIO, Rankland, PTA, Archive CSV, and registered PDF roster sources.
- Provider classes that combine fetch, cache, parse, and standardized JSON output.

Install locally from a sibling project:

```bash
python -m pip install -e ../xcpc-core
```

Example:

```python
from xcpc.providers import XCPCIOProvider

provider = XCPCIOProvider("icpc/50th/ecfinal", "ecfinal")
standings = provider.get_standings()
```

All cache/output paths keep the old `xcpc-standings` defaults, but provider and data source constructors accept custom directories for other projects.
