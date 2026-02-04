"""
NFA (Nondeterministic Finite Automaton) Library

A comprehensive Python library for working with NFAs and DFAs.
"""

from .state import State
from .nfa import NFA
from .dfa import DFA

__version__ = "1.0.0"
__all__ = ["State", "NFA", "DFA"]
