"""
Unit tests for NFA implementation
"""

import pytest
import sys
sys.path.insert(0, '/home/ubuntu/nfa-project')

from src.nfa import NFA
from src.state import State


class TestState:
    """Test cases for State class"""
    
    def test_state_creation(self):
        """Test creating a state"""
        state = State("q0", is_accepting=False)
        assert state.state_id == "q0"
        assert state.is_accepting is False
    
    def test_state_accepting(self):
        """Test creating an accepting state"""
        state = State("q1", is_accepting=True)
        assert state.is_accepting is True
    
    def test_add_transition(self):
        """Test adding transitions"""
        q0 = State("q0")
        q1 = State("q1")
        
        q0.add_transition("a", q1)
        assert q1 in q0.get_transitions("a")
    
    def test_multiple_transitions_same_symbol(self):
        """Test multiple transitions on same symbol"""
        q0 = State("q0")
        q1 = State("q1")
        q2 = State("q2")
        
        q0.add_transition("a", q1)
        q0.add_transition("a", q2)
        
        transitions = q0.get_transitions("a")
        assert q1 in transitions
        assert q2 in transitions
        assert len(transitions) == 2


class TestNFA:
    """Test cases for NFA class"""
    
    def test_nfa_creation(self):
        """Test creating an NFA"""
        nfa = NFA(alphabet={'a', 'b'})
        assert len(nfa.states) == 0
        assert nfa.alphabet == {'a', 'b'}
    
    def test_add_state(self):
        """Test adding states"""
        nfa = NFA()
        q0 = nfa.add_state("q0")
        q1 = nfa.add_state("q1", is_accepting=True)
        
        assert len(nfa.states) == 2
        assert q0 in nfa.states
        assert q1 in nfa.accepting_states
    
    def test_set_start_state(self):
        """Test setting start state"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.set_start_state("q0")
        
        assert nfa.start_state.state_id == "q0"
    
    def test_set_start_state_invalid(self):
        """Test setting invalid start state"""
        nfa = NFA()
        
        with pytest.raises(ValueError):
            nfa.set_start_state("q0")
    
    def test_add_transition(self):
        """Test adding transitions"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1")
        nfa.add_transition("q0", "a", "q1")
        
        q0 = nfa.get_state("q0")
        q1 = nfa.get_state("q1")
        
        assert q1 in q0.get_transitions("a")
        assert "a" in nfa.alphabet
    
    def test_simple_nfa_acceptance(self):
        """Test simple NFA acceptance"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1", is_accepting=True)
        nfa.set_start_state("q0")
        nfa.add_transition("q0", "a", "q1")
        
        assert nfa.accepts("a") is True
        assert nfa.accepts("b") is False
        assert nfa.accepts("aa") is False
    
    def test_nfa_with_multiple_paths(self):
        """Test NFA with multiple paths"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1")
        nfa.add_state("q2", is_accepting=True)
        nfa.set_start_state("q0")
        
        # Two paths from q0 on 'a'
        nfa.add_transition("q0", "a", "q1")
        nfa.add_transition("q0", "a", "q2")
        nfa.add_transition("q1", "b", "q2")
        
        assert nfa.accepts("a") is True  # Direct path to q2
        assert nfa.accepts("ab") is True  # Path through q1
        assert nfa.accepts("b") is False
    
    def test_epsilon_closure(self):
        """Test epsilon closure computation"""
        nfa = NFA()
        q0 = nfa.add_state("q0")
        q1 = nfa.add_state("q1")
        q2 = nfa.add_state("q2")
        
        nfa.add_transition("q0", "", "q1")
        nfa.add_transition("q1", "", "q2")
        
        closure = nfa.epsilon_closure({q0})
        assert q0 in closure
        assert q1 in closure
        assert q2 in closure
    
    def test_epsilon_transitions(self):
        """Test NFA with epsilon transitions"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1")
        nfa.add_state("q2", is_accepting=True)
        nfa.set_start_state("q0")
        
        nfa.add_transition("q0", "", "q1")  # Epsilon transition
        nfa.add_transition("q1", "a", "q2")
        
        assert nfa.accepts("a") is True
        assert nfa.accepts("") is False
    
    def test_get_all_paths(self):
        """Test getting all paths"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1")
        nfa.add_state("q2", is_accepting=True)
        nfa.set_start_state("q0")
        
        nfa.add_transition("q0", "a", "q1")
        nfa.add_transition("q1", "b", "q2")
        
        paths = nfa.get_all_paths("ab")
        assert len(paths) > 0
    
    def test_nfa_to_dfa_conversion(self):
        """Test NFA to DFA conversion"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1")
        nfa.add_state("q2", is_accepting=True)
        nfa.set_start_state("q0")
        
        nfa.add_transition("q0", "a", "q1")
        nfa.add_transition("q0", "a", "q2")
        nfa.add_transition("q1", "b", "q2")
        
        dfa = nfa.to_dfa()
        
        # DFA should accept the same strings as NFA
        assert dfa.accepts("a") is True
        assert dfa.accepts("ab") is True
        assert dfa.accepts("b") is False


class TestComplexNFA:
    """Test cases for complex NFA scenarios"""
    
    def test_binary_strings_ending_with_01(self):
        """Test NFA that accepts binary strings ending with '01'"""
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
        
        assert nfa.accepts("01") is True
        assert nfa.accepts("001") is True
        assert nfa.accepts("0101") is True
        assert nfa.accepts("0") is False
        assert nfa.accepts("1") is False
    
    def test_nfa_with_dead_states(self):
        """Test NFA with unreachable states"""
        nfa = NFA()
        nfa.add_state("q0")
        nfa.add_state("q1", is_accepting=True)
        nfa.add_state("q2")  # Dead state
        nfa.set_start_state("q0")
        
        nfa.add_transition("q0", "a", "q1")
        
        assert nfa.accepts("a") is True
        assert nfa.accepts("") is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
