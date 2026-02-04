"""
State class for NFA (Nondeterministic Finite Automaton)
"""

from typing import Set, Dict, Optional


class State:
    """
    Represents a state in a Nondeterministic Finite Automaton.
    
    Attributes:
        state_id: Unique identifier for the state
        is_accepting: Whether this state is an accepting state
        transitions: Dictionary mapping symbols to sets of target states
    """
    
    def __init__(self, state_id: str, is_accepting: bool = False):
        """
        Initialize a State.
        
        Args:
            state_id: Unique identifier for the state
            is_accepting: Whether this is an accepting state (default: False)
        """
        self.state_id = state_id
        self.is_accepting = is_accepting
        self.transitions: Dict[str, Set['State']] = {}
    
    def add_transition(self, symbol: str, target_state: 'State') -> None:
        """
        Add a transition from this state to a target state on a given symbol.
        
        Args:
            symbol: Input symbol (can be any string, including epsilon '')
            target_state: Target state for this transition
        """
        if symbol not in self.transitions:
            self.transitions[symbol] = set()
        self.transitions[symbol].add(target_state)
    
    def get_transitions(self, symbol: str) -> Set['State']:
        """
        Get all target states for a given symbol.
        
        Args:
            symbol: Input symbol
            
        Returns:
            Set of target states, or empty set if no transitions exist
        """
        return self.transitions.get(symbol, set())
    
    def has_transition(self, symbol: str) -> bool:
        """
        Check if this state has any transitions on a given symbol.
        
        Args:
            symbol: Input symbol
            
        Returns:
            True if transitions exist for this symbol, False otherwise
        """
        return symbol in self.transitions
    
    def get_all_symbols(self) -> Set[str]:
        """
        Get all symbols that have transitions from this state.
        
        Returns:
            Set of all symbols with transitions
        """
        return set(self.transitions.keys())
    
    def __repr__(self) -> str:
        """String representation of the state."""
        accepting_str = " (accepting)" if self.is_accepting else ""
        return f"State({self.state_id}{accepting_str})"
    
    def __eq__(self, other) -> bool:
        """Check equality based on state_id."""
        if not isinstance(other, State):
            return False
        return self.state_id == other.state_id
    
    def __hash__(self) -> int:
        """Hash based on state_id."""
        return hash(self.state_id)
