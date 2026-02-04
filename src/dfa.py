"""
DFA (Deterministic Finite Automaton) implementation
"""

from typing import Set, Dict, Optional
from .state import State


class DFA:
    """
    Deterministic Finite Automaton implementation.
    
    A DFA is a finite state machine where each state has exactly one transition
    for each input symbol.
    """
    
    def __init__(self, alphabet: Set[str] = None):
        """
        Initialize a DFA.
        
        Args:
            alphabet: Set of input symbols
        """
        self.states: Set[State] = set()
        self.alphabet = alphabet if alphabet is not None else set()
        self.start_state: Optional[State] = None
        self.accepting_states: Set[State] = set()
    
    def add_state(self, state_id: str, is_accepting: bool = False) -> State:
        """
        Add a new state to the DFA.
        
        Args:
            state_id: Unique identifier for the state
            is_accepting: Whether this is an accepting state
            
        Returns:
            The created State object
        """
        state = State(state_id, is_accepting)
        self.states.add(state)
        
        if is_accepting:
            self.accepting_states.add(state)
        
        return state
    
    def set_start_state(self, state_id: str) -> None:
        """
        Set the start state of the DFA.
        
        Args:
            state_id: ID of the state to set as start state
            
        Raises:
            ValueError: If the state doesn't exist
        """
        state = self.get_state(state_id)
        if state is None:
            raise ValueError(f"State {state_id} does not exist")
        self.start_state = state
    
    def add_transition(self, from_state_id: str, symbol: str, to_state_id: str) -> None:
        """
        Add a transition between two states.
        
        Args:
            from_state_id: ID of the source state
            symbol: Input symbol
            to_state_id: ID of the target state
            
        Raises:
            ValueError: If either state doesn't exist
        """
        from_state = self.get_state(from_state_id)
        to_state = self.get_state(to_state_id)
        
        if from_state is None:
            raise ValueError(f"State {from_state_id} does not exist")
        if to_state is None:
            raise ValueError(f"State {to_state_id} does not exist")
        
        from_state.add_transition(symbol, to_state)
    
    def get_state(self, state_id: str) -> Optional[State]:
        """
        Get a state by its ID.
        
        Args:
            state_id: ID of the state
            
        Returns:
            The State object or None if not found
        """
        for state in self.states:
            if state.state_id == state_id:
                return state
        return None
    
    def accepts(self, string: str) -> bool:
        """
        Check if the DFA accepts a given string.
        
        Args:
            string: Input string to check
            
        Returns:
            True if the string is accepted, False otherwise
        """
        if self.start_state is None:
            return False
        
        current_state = self.start_state
        
        # Process each symbol
        for symbol in string:
            next_states = current_state.get_transitions(symbol)
            
            if not next_states:
                return False
            
            # In DFA, there should be exactly one next state
            current_state = next(iter(next_states))
        
        # Check if final state is accepting
        return current_state.is_accepting
    
    def __repr__(self) -> str:
        """String representation of the DFA."""
        return (f"DFA(states={len(self.states)}, alphabet={self.alphabet}, "
                f"start={self.start_state.state_id if self.start_state else None}, "
                f"accepting={len(self.accepting_states)})")
