# Software Re-Engineering Toolkit 🛠️

Tools and notes for **legacy system re-engineering and refactoring** — understanding old code, measuring its complexity, and modernizing it safely.

## Overview

Legacy systems often carry years of business logic with little documentation. Re-engineering starts with *reverse engineering*: recovering structure and intent before refactoring. This toolkit provides small, readable utilities that support that process, and doubles as teaching material for Software Engineering courses.

## Included Tool

### `refactor_analyzer.py`

An AST-based Python code complexity analyzer that reports, per function:

- 📏 Function length (lines)
- 🔀 Cyclomatic complexity estimate (branching nodes)
- 🪆 Maximum nesting depth
- ⚠️ Refactoring candidates (long / complex / deeply nested functions)

## Getting Started

```bash
# Analyze the built-in sample code
python refactor_analyzer.py

# Analyze your own file
python refactor_analyzer.py path/to/legacy_module.py
```

No external dependencies — Python 3 standard library only.

## Re-Engineering Workflow

1. **Inventory** — catalog modules, dependencies, and dead code
2. **Analyze** — measure complexity and identify hotspots
3. **Characterize** — add tests around current behavior
4. **Refactor** — small, behavior-preserving transformations
5. **Modernize** — migrate incrementally (e.g., strangler-fig pattern)

## Roadmap

- [ ] Coupling/cohesion metrics
- [ ] Duplicate-code detection
- [ ] HTML/CSV complexity reports
- [ ] Multi-language support

## Author

**Sania Qamar** — Lecturer in Software Engineering, University of Management and Technology (UMT), Lahore. Teaching: Software Engineering, OOP, Data Structures, Digital Logic Design.
