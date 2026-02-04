# NFA Library - Nondeterministic Finite Automaton

A comprehensive Python library for working with **Nondeterministic Finite Automata (NFA)** and **Deterministic Finite Automata (DFA)**.

## Overview

This project implements a complete NFA/DFA library with support for:

- **ε-transitions (epsilon transitions)** - Empty string transitions
- **Non-deterministic transitions** - Multiple target states for a single symbol
- **String acceptance** - Check if a string is accepted by the automaton
- **Path tracking** - Find all possible paths through the automaton
- **NFA to DFA conversion** - Using subset construction algorithm
- **Comprehensive testing** - Full test coverage with pytest

## Connection to BAP-578

This NFA library is designed to complement **BAP-578 (Non-Fungible Agents)** from BNB Chain by providing a theoretical foundation for modeling AI agent behavior and decision-making processes. While BAP-578 focuses on creating tradeable AI agents on the blockchain, this NFA library provides the computational framework for representing agent state transitions and decision logic.

### Use Cases in AI Agents Context

1. **State Management** - Model agent states and transitions
2. **Decision Making** - Represent agent decision processes
3. **Protocol Verification** - Verify agent communication protocols
4. **Behavior Modeling** - Simulate agent behavior patterns
5. **Pattern Matching** - Detect specific sequences in agent actions

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

```bash
# Clone or download the project
cd nfa-project

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from src.nfa import NFA

# Create an NFA
nfa = NFA(alphabet={'a', 'b'})

# Add states
nfa.add_state("q0")
nfa.add_state("q1")
nfa.add_state("q2", is_accepting=True)

# Set start state
nfa.set_start_state("q0")

# Add transitions
nfa.add_transition("q0", "a", "q1")
nfa.add_transition("q1", "b", "q2")

# Test string acceptance
print(nfa.accepts("ab"))   # True
print(nfa.accepts("a"))    # False
```

### With Epsilon Transitions

```python
# Create NFA with epsilon transitions
nfa = NFA(alphabet={'a', 'b'})
nfa.add_state("q0")
nfa.add_state("q1")
nfa.add_state("q2", is_accepting=True)
nfa.set_start_state("q0")

# Add epsilon transition (empty string)
nfa.add_transition("q0", "", "q1")
nfa.add_transition("q1", "a", "q2")

# Now "a" is accepted (via epsilon transition)
print(nfa.accepts("a"))    # True
```

### Non-Deterministic Transitions

```python
# Create NFA with multiple transitions on same symbol
nfa = NFA(alphabet={'a'})
nfa.add_state("q0")
nfa.add_state("q1", is_accepting=True)
nfa.add_state("q2", is_accepting=True)
nfa.set_start_state("q0")

# Both transitions are possible
nfa.add_transition("q0", "a", "q1")
nfa.add_transition("q0", "a", "q2")

print(nfa.accepts("a"))    # True (reaches either q1 or q2)
```

### Convert NFA to DFA

```python
# Convert NFA to equivalent DFA
dfa = nfa.to_dfa()

# DFA accepts the same strings as NFA
print(dfa.accepts("a"))    # True
```

## Project Structure

```
nfa-project/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── state.py              # State class implementation
│   ├── nfa.py                # NFA class implementation
│   └── dfa.py                # DFA class implementation
├── tests/
│   ├── __init__.py
│   └── test_nfa.py           # Comprehensive test suite
├── examples/
│   ├── simple_nfa.py         # Basic NFA examples
│   └── agent_decision.py     # AI agent decision-making examples
├── docs/
│   └── (documentation files)
├── README.md                 # This file
├── requirements.txt          # Project dependencies
└── .gitignore               # Git ignore file
```

## Core Classes

### State

Represents a single state in the automaton.

```python
class State:
    def __init__(self, state_id: str, is_accepting: bool = False)
    def add_transition(self, symbol: str, target_state: 'State')
    def get_transitions(self, symbol: str) -> Set['State']
    def has_transition(self, symbol: str) -> bool
```

### NFA

Represents a Nondeterministic Finite Automaton.

```python
class NFA:
    def __init__(self, alphabet: Set[str] = None)
    def add_state(self, state_id: str, is_accepting: bool = False) -> State
    def set_start_state(self, state_id: str)
    def add_transition(self, from_state_id: str, symbol: str, to_state_id: str)
    def accepts(self, string: str) -> bool
    def get_all_paths(self, string: str) -> List[List[str]]
    def epsilon_closure(self, states: Set[State]) -> Set[State]
    def to_dfa(self) -> 'DFA'
```

### DFA

Represents a Deterministic Finite Automaton.

```python
class DFA:
    def __init__(self, alphabet: Set[str] = None)
    def add_state(self, state_id: str, is_accepting: bool = False) -> State
    def set_start_state(self, state_id: str)
    def add_transition(self, from_state_id: str, symbol: str, to_state_id: str)
    def accepts(self, string: str) -> bool
```

## Examples

### Example 1: Binary Strings Ending with "01"

```python
from src.nfa import NFA

nfa = NFA(alphabet={'0', '1'})
nfa.add_state("q0")
nfa.add_state("q1")
nfa.add_state("q2", is_accepting=True)
nfa.set_start_state("q0")

# Loop on any bit
nfa.add_transition("q0", "0", "q0")
nfa.add_transition("q0", "1", "q0")

# Transition to q1 on '0'
nfa.add_transition("q0", "0", "q1")

# Transition to q2 on '1' from q1
nfa.add_transition("q1", "1", "q2")

# Test
print(nfa.accepts("01"))    # True
print(nfa.accepts("001"))   # True
print(nfa.accepts("0101"))  # True
print(nfa.accepts("0"))     # False
```

### Example 2: AI Agent Trading Decision

```python
from src.nfa import NFA

# Create NFA for trading agent
nfa = NFA(alphabet={'up', 'down', 'stable'})

# States representing market conditions
nfa.add_state("initial")
nfa.add_state("bullish")
nfa.add_state("bearish")
nfa.add_state("consolidating")
nfa.add_state("buy_signal", is_accepting=True)
nfa.add_state("sell_signal", is_accepting=True)

nfa.set_start_state("initial")

# Add transitions...
nfa.add_transition("initial", "up", "bullish")
nfa.add_transition("bullish", "stable", "buy_signal")

# Test market scenario
print(nfa.accepts("up stable"))  # True - Buy signal
```

## Running Tests

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=src --cov-report=html
```

## Running Examples

```bash
# Run simple examples
python examples/simple_nfa.py

# Run agent decision examples
python examples/agent_decision.py
```

## Key Algorithms

### 1. String Acceptance

Uses breadth-first search (BFS) to explore all possible state transitions:

1. Start with epsilon closure of the start state
2. For each symbol in the input string:
   - Find all target states for current states on this symbol
   - Compute epsilon closure of new states
3. Check if any final state is accepting

### 2. NFA to DFA Conversion

Uses the subset construction algorithm:

1. Start with epsilon closure of NFA start state
2. For each state set and symbol:
   - Compute transitions for all NFA states
   - Create new DFA state for the resulting state set
3. Continue until no new states are created

### 3. Epsilon Closure

Recursively finds all states reachable via epsilon transitions using depth-first search.

## API Reference

### NFA Methods

| Method | Description |
|--------|-------------|
| `add_state(state_id, is_accepting)` | Add a new state |
| `set_start_state(state_id)` | Set the start state |
| `add_transition(from, symbol, to)` | Add a transition |
| `accepts(string)` | Check if string is accepted |
| `get_all_paths(string)` | Get all accepting paths |
| `epsilon_closure(states)` | Compute epsilon closure |
| `to_dfa()` | Convert to DFA |

### DFA Methods

| Method | Description |
|--------|-------------|
| `add_state(state_id, is_accepting)` | Add a new state |
| `set_start_state(state_id)` | Set the start state |
| `add_transition(from, symbol, to)` | Add a transition |
| `accepts(string)` | Check if string is accepted |

## Theory

### What is an NFA?

A Nondeterministic Finite Automaton is a theoretical computing model consisting of:

- **States (Q)** - A finite set of states
- **Alphabet (Σ)** - A finite set of input symbols
- **Transition Function (δ)** - Maps (state, symbol) to a set of states
- **Start State (q₀)** - The initial state
- **Accepting States (F)** - Set of final/accepting states

Key features:
- Multiple transitions on the same symbol
- Epsilon (ε) transitions (empty string)
- Non-determinism - multiple possible paths

### NFA vs DFA

| Feature | NFA | DFA |
|---------|-----|-----|
| Transitions | Multiple per symbol | Single per symbol |
| Epsilon transitions | Supported | Not supported |
| Determinism | Non-deterministic | Deterministic |
| Complexity | Simpler to design | More complex |
| Execution | Slower (explore all paths) | Faster (single path) |
| Equivalence | Can be converted to DFA | Can be converted to NFA |

## Performance Characteristics

- **String Acceptance**: O(n × |Q|²) where n is string length, |Q| is number of states
- **NFA to DFA Conversion**: O(2^|Q|) in worst case (exponential state explosion)
- **Epsilon Closure**: O(|Q| + |δ|) where |δ| is number of transitions

## Contributing

Contributions are welcome! Please feel free to:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## References

- Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). Introduction to Automata Theory, Languages, and Computation.
- Sipser, M. (2012). Introduction to the Theory of Computation.
- BAP-578: Non-Fungible Agents (NFA) Token Standard - https://github.com/ChatAndBuild/non-fungible-agents-BAP-578

## Related Projects

- **BAP-578** - Non-Fungible Agents on BNB Chain: https://github.com/ChatAndBuild/non-fungible-agents-BAP-578
- **ChatAndBuild** - AI Agent Platform: https://chatandbuild.com

## Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the maintainers.

---

**Note**: This library provides a theoretical foundation for understanding finite automata. For production use in blockchain applications, consider using audited smart contracts and established frameworks.
