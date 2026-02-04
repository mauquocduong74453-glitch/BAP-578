"""
NFA (Nondeterministic Finite Automaton) implementation
"""

from typing import Set, Dict, List, Tuple, Optional
from collections import deque
from .state import State


class NFA:
    """
    Nondeterministic Finite Automaton implementation.
    
    An NFA is a finite state machine that can have multiple transitions
    on the same input symbol and supports epsilon transitions.
    """
    
    def __init__(self, alphabet: Set[str] = None):
        """
        Initialize an NFA.
        
        Args:
            alphabet: Set of input symbols (default: None, will be inferred)
        """
        self.states: Set[State] = set()
        self.alphabet = alphabet if alphabet is not None else set()
        self.start_state: Optional[State] = None
        self.accepting_states: Set[State] = set()
    
    def add_state(self, state_id: str, is_accepting: bool = False) -> State:
        """
        Add a new state to the NFA.
        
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
        Set the start state of the NFA.
        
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
            symbol: Input symbol (can be '' for epsilon transition)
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
        
        # Add symbol to alphabet if not epsilon
        if symbol != '':
            self.alphabet.add(symbol)
    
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
    
    def epsilon_closure(self, states: Set[State]) -> Set[State]:
        """
        Compute the epsilon closure of a set of states.
        
        Args:
            states: Set of states
            
        Returns:
            Set of all states reachable via epsilon transitions
        """
        closure = set(states)
        stack = list(states)
        
        while stack:
            state = stack.pop()
            epsilon_transitions = state.get_transitions('')
            
            for next_state in epsilon_transitions:
                if next_state not in closure:
                    closure.add(next_state)
                    stack.append(next_state)
        
        return closure
    
    def accepts(self, string: str) -> bool:
        """
        Check if the NFA accepts a given string.
        
        Args:
            string: Input string to check
            
        Returns:
            True if the string is accepted, False otherwise
        """
        if self.start_state is None:
            return False
        
        # Start with epsilon closure of start state
        current_states = self.epsilon_closure({self.start_state})
        
        # Process each symbol
        for symbol in string:
            next_states = set()
            
            for state in current_states:
                target_states = state.get_transitions(symbol)
                next_states.update(target_states)
            
            # Compute epsilon closure of new states
            current_states = self.epsilon_closure(next_states)
            
            # If no states remain, string is rejected
            if not current_states:
                return False
        
        # Check if any current state is accepting
        return any(state.is_accepting for state in current_states)
    
    def get_all_paths(self, string: str) -> List[List[str]]:
        """
        Get all possible paths through the NFA for a given string.
        
        Args:
            string: Input string
            
        Returns:
            List of all paths (each path is a list of state IDs)
        """
        if self.start_state is None:
            return []
        
        paths = []
        
        def dfs(current_states: Set[State], index: int, path: List[str]) -> None:
            if index == len(string):
                # Check if we can reach an accepting state via epsilon transitions
                final_states = self.epsilon_closure(current_states)
                if any(state.is_accepting for state in final_states):
                    paths.append(path + [state.state_id for state in final_states if state.is_accepting])
                return
            
            symbol = string[index]
            next_states = set()
            
            for state in current_states:
                target_states = state.get_transitions(symbol)
                next_states.update(target_states)
            
            if next_states:
                final_states = self.epsilon_closure(next_states)
                dfs(final_states, index + 1, path + [symbol])
        
        # Start DFS from epsilon closure of start state
        start_closure = self.epsilon_closure({self.start_state})
        dfs(start_closure, 0, [self.start_state.state_id])
        
        return paths
    
    def to_dfa(self) -> 'DFA':
        """
        Convert this NFA to a DFA using subset construction.
        
        Returns:
            A DFA equivalent to this NFA
        """
        from .dfa import DFA
        
        if self.start_state is None:
            raise ValueError("NFA must have a start state")
        
        dfa = DFA(self.alphabet)
        
        # Map from frozenset of NFA states to DFA state ID
        state_map: Dict[frozenset, str] = {}
        queue = deque()
        
        # Start with epsilon closure of NFA start state
        start_closure = frozenset(self.epsilon_closure({self.start_state}))
        start_dfa_id = f"q{len(state_map)}"
        state_map[start_closure] = start_dfa_id
        queue.append(start_closure)
        
        is_accepting = any(state.is_accepting for state in start_closure)
        dfa.add_state(start_dfa_id, is_accepting)
        dfa.set_start_state(start_dfa_id)
        
        # BFS to construct DFA states
        while queue:
            nfa_states = queue.popleft()
            dfa_state_id = state_map[nfa_states]
            
            for symbol in self.alphabet:
                # Compute transitions for all NFA states on this symbol
                next_nfa_states = set()
                for nfa_state in nfa_states:
                    next_nfa_states.update(nfa_state.get_transitions(symbol))
                
                # Compute epsilon closure
                next_nfa_closure = frozenset(self.epsilon_closure(next_nfa_states))
                
                if next_nfa_closure:
                    if next_nfa_closure not in state_map:
                        new_dfa_id = f"q{len(state_map)}"
                        state_map[next_nfa_closure] = new_dfa_id
                        queue.append(next_nfa_closure)
                        
                        is_accepting = any(state.is_accepting for state in next_nfa_closure)
                        dfa.add_state(new_dfa_id, is_accepting)
                    
                    next_dfa_id = state_map[next_nfa_closure]
                    dfa.add_transition(dfa_state_id, symbol, next_dfa_id)
        
        return dfa
    
    def __repr__(self) -> str:
        """String representation of the NFA."""
        return (f"NFA(states={len(self.states)}, alphabet={self.alphabet}, "
                f"start={self.start_state.state_id if self.start_state else None}, "
                f"accepting={len(self.accepting_states)})")
