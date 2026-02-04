"""
Simple NFA examples
"""

import sys
sys.path.insert(0, '/home/ubuntu/nfa-project')

from src.nfa import NFA


def example_1_simple_acceptance():
    """Example 1: Simple string acceptance"""
    print("=" * 60)
    print("Example 1: Simple String Acceptance")
    print("=" * 60)
    
    # Create NFA that accepts strings "a", "b", or "ab"
    nfa = NFA(alphabet={'a', 'b'})
    nfa.add_state("q0")
    nfa.add_state("q1", is_accepting=True)
    nfa.add_state("q2", is_accepting=True)
    nfa.set_start_state("q0")
    
    # From q0, 'a' can go to q1 or q2
    nfa.add_transition("q0", "a", "q1")
    nfa.add_transition("q0", "a", "q2")
    
    # From q0, 'b' goes to q2
    nfa.add_transition("q0", "b", "q2")
    
    # From q1, 'b' goes to q2
    nfa.add_transition("q1", "b", "q2")
    
    test_strings = ["a", "b", "ab", "aa", "ba", ""]
    
    print("\nNFA accepts strings: 'a', 'b', 'ab'")
    print("\nTest results:")
    for s in test_strings:
        result = nfa.accepts(s)
        print(f"  '{s}': {result}")


def example_2_binary_strings():
    """Example 2: Binary strings ending with '01'"""
    print("\n" + "=" * 60)
    print("Example 2: Binary Strings Ending with '01'")
    print("=" * 60)
    
    nfa = NFA(alphabet={'0', '1'})
    nfa.add_state("q0")
    nfa.add_state("q1")
    nfa.add_state("q2", is_accepting=True)
    nfa.set_start_state("q0")
    
    # Loop on any bit in q0
    nfa.add_transition("q0", "0", "q0")
    nfa.add_transition("q0", "1", "q0")
    
    # Transition to q1 on '0'
    nfa.add_transition("q0", "0", "q1")
    
    # Transition to q2 on '1' from q1
    nfa.add_transition("q1", "1", "q2")
    
    test_strings = ["01", "001", "101", "0101", "0", "1", "10", ""]
    
    print("\nNFA accepts binary strings ending with '01'")
    print("\nTest results:")
    for s in test_strings:
        result = nfa.accepts(s)
        print(f"  '{s}': {result}")


def example_3_epsilon_transitions():
    """Example 3: NFA with epsilon transitions"""
    print("\n" + "=" * 60)
    print("Example 3: NFA with Epsilon Transitions")
    print("=" * 60)
    
    nfa = NFA(alphabet={'a', 'b'})
    nfa.add_state("q0")
    nfa.add_state("q1")
    nfa.add_state("q2")
    nfa.add_state("q3", is_accepting=True)
    nfa.set_start_state("q0")
    
    # Epsilon transitions
    nfa.add_transition("q0", "", "q1")
    nfa.add_transition("q0", "", "q2")
    
    # Regular transitions
    nfa.add_transition("q1", "a", "q3")
    nfa.add_transition("q2", "b", "q3")
    
    test_strings = ["a", "b", "ab", "ba", ""]
    
    print("\nNFA with epsilon transitions")
    print("Accepts 'a' or 'b' (via different epsilon paths)")
    print("\nTest results:")
    for s in test_strings:
        result = nfa.accepts(s)
        print(f"  '{s}': {result}")


def example_4_nfa_to_dfa():
    """Example 4: Convert NFA to DFA"""
    print("\n" + "=" * 60)
    print("Example 4: NFA to DFA Conversion")
    print("=" * 60)
    
    # Create NFA
    nfa = NFA(alphabet={'a', 'b'})
    nfa.add_state("q0")
    nfa.add_state("q1")
    nfa.add_state("q2", is_accepting=True)
    nfa.set_start_state("q0")
    
    # Multiple transitions on 'a'
    nfa.add_transition("q0", "a", "q1")
    nfa.add_transition("q0", "a", "q2")
    nfa.add_transition("q1", "b", "q2")
    
    print("\nOriginal NFA:")
    print(f"  {nfa}")
    
    # Convert to DFA
    dfa = nfa.to_dfa()
    
    print("\nConverted DFA:")
    print(f"  {dfa}")
    
    # Test both
    test_strings = ["a", "ab", "b", "aa", ""]
    
    print("\nComparison of NFA and DFA acceptance:")
    print("String | NFA | DFA")
    print("-------|-----|-----")
    for s in test_strings:
        nfa_result = nfa.accepts(s)
        dfa_result = dfa.accepts(s)
        print(f"'{s:3}' | {str(nfa_result):5} | {str(dfa_result):5}")


def example_5_complex_pattern():
    """Example 5: Complex pattern matching"""
    print("\n" + "=" * 60)
    print("Example 5: Complex Pattern Matching")
    print("=" * 60)
    
    # NFA that accepts strings with 'ab' or 'ba' as substring
    nfa = NFA(alphabet={'a', 'b'})
    nfa.add_state("q0")
    nfa.add_state("q1")
    nfa.add_state("q2")
    nfa.add_state("q3", is_accepting=True)
    nfa.set_start_state("q0")
    
    # Loop in q0 (any character)
    nfa.add_transition("q0", "a", "q0")
    nfa.add_transition("q0", "b", "q0")
    
    # Path for 'ab'
    nfa.add_transition("q0", "a", "q1")
    nfa.add_transition("q1", "b", "q3")
    
    # Path for 'ba'
    nfa.add_transition("q0", "b", "q2")
    nfa.add_transition("q2", "a", "q3")
    
    # From accepting state, can continue
    nfa.add_transition("q3", "a", "q3")
    nfa.add_transition("q3", "b", "q3")
    
    test_strings = ["ab", "ba", "aab", "aba", "baa", "bab", "abba", "a", "b", ""]
    
    print("\nNFA accepts strings containing 'ab' or 'ba'")
    print("\nTest results:")
    for s in test_strings:
        result = nfa.accepts(s)
        print(f"  '{s:5}': {result}")


if __name__ == "__main__":
    example_1_simple_acceptance()
    example_2_binary_strings()
    example_3_epsilon_transitions()
    example_4_nfa_to_dfa()
    example_5_complex_pattern()
    
    print("\n" + "=" * 60)
    print("All examples completed!")
    print("=" * 60)
