"""
Agent Decision Making using NFA

This example demonstrates how NFA can be used to model AI agent decision-making
processes, particularly in the context of BAP-578 Non-Fungible Agents.
"""

import sys
sys.path.insert(0, '/home/ubuntu/nfa-project')

from src.nfa import NFA


def example_agent_trading_decision():
    """
    Example: AI Agent Trading Decision Process
    
    An NFA that models an AI trading agent's decision-making process:
    - States represent different market conditions
    - Symbols represent market signals
    - Accepting states represent profitable trading actions
    """
    print("=" * 70)
    print("Example: AI Agent Trading Decision Process")
    print("=" * 70)
    
    # Create NFA for trading agent
    nfa = NFA(alphabet={'up', 'down', 'stable'})
    
    # States
    nfa.add_state("initial")           # Initial state
    nfa.add_state("bullish")           # Uptrend detected
    nfa.add_state("bearish")           # Downtrend detected
    nfa.add_state("consolidating")     # Stable market
    nfa.add_state("buy_signal", is_accepting=True)      # Buy signal
    nfa.add_state("sell_signal", is_accepting=True)     # Sell signal
    nfa.add_state("hold_signal", is_accepting=True)     # Hold signal
    
    nfa.set_start_state("initial")
    
    # Transitions from initial state
    nfa.add_transition("initial", "up", "bullish")
    nfa.add_transition("initial", "down", "bearish")
    nfa.add_transition("initial", "stable", "consolidating")
    
    # From bullish state
    nfa.add_transition("bullish", "up", "bullish")
    nfa.add_transition("bullish", "stable", "buy_signal")
    nfa.add_transition("bullish", "down", "consolidating")
    
    # From bearish state
    nfa.add_transition("bearish", "down", "bearish")
    nfa.add_transition("bearish", "stable", "sell_signal")
    nfa.add_transition("bearish", "up", "consolidating")
    
    # From consolidating state
    nfa.add_transition("consolidating", "up", "bullish")
    nfa.add_transition("consolidating", "down", "bearish")
    nfa.add_transition("consolidating", "stable", "hold_signal")
    
    # Test market scenarios
    scenarios = [
        ("up", "Market goes up -> Buy signal"),
        ("up up stable", "Uptrend continues then stabilizes -> Buy signal"),
        ("down", "Market goes down -> Sell signal"),
        ("down down stable", "Downtrend continues then stabilizes -> Sell signal"),
        ("stable", "Market stable -> Hold signal"),
        ("up down", "Up then down -> Consolidating (no signal)"),
        ("up stable", "Up then stable -> Buy signal"),
    ]
    
    print("\nTrading Agent Decision Making:")
    print("-" * 70)
    
    for scenario, description in scenarios:
        signals = scenario.split()
        result = nfa.accepts(scenario)
        print(f"\nScenario: {description}")
        print(f"Signals: {' -> '.join(signals)}")
        print(f"Action: {'EXECUTE' if result else 'WAIT'}")


def example_agent_authentication():
    """
    Example: AI Agent Authentication Process
    
    An NFA that models a multi-step authentication process for AI agents.
    """
    print("\n" + "=" * 70)
    print("Example: AI Agent Authentication Process")
    print("=" * 70)
    
    nfa = NFA(alphabet={'verify_id', 'verify_key', 'verify_permission', 'fail'})
    
    # States
    nfa.add_state("start")
    nfa.add_state("id_verified")
    nfa.add_state("key_verified")
    nfa.add_state("permission_verified", is_accepting=True)
    nfa.add_state("failed")
    
    nfa.set_start_state("start")
    
    # Successful authentication path
    nfa.add_transition("start", "verify_id", "id_verified")
    nfa.add_transition("id_verified", "verify_key", "key_verified")
    nfa.add_transition("key_verified", "verify_permission", "permission_verified")
    
    # Failure paths
    nfa.add_transition("start", "fail", "failed")
    nfa.add_transition("id_verified", "fail", "failed")
    nfa.add_transition("key_verified", "fail", "failed")
    
    # Alternative paths (epsilon transitions could be used here)
    nfa.add_transition("id_verified", "verify_permission", "permission_verified")
    
    scenarios = [
        ("verify_id verify_key verify_permission", "Complete authentication"),
        ("verify_id verify_permission", "Skipped key verification"),
        ("verify_id fail", "Failed after ID verification"),
        ("fail", "Failed immediately"),
        ("verify_id verify_key", "Incomplete authentication"),
    ]
    
    print("\nAgent Authentication Scenarios:")
    print("-" * 70)
    
    for scenario, description in scenarios:
        steps = scenario.split()
        result = nfa.accepts(scenario)
        print(f"\nScenario: {description}")
        print(f"Steps: {' -> '.join(steps)}")
        print(f"Status: {'AUTHENTICATED' if result else 'NOT AUTHENTICATED'}")


def example_agent_task_execution():
    """
    Example: AI Agent Task Execution State Machine
    
    An NFA that models the lifecycle of an AI agent task.
    """
    print("\n" + "=" * 70)
    print("Example: AI Agent Task Execution State Machine")
    print("=" * 70)
    
    nfa = NFA(alphabet={'create', 'start', 'execute', 'pause', 'resume', 'complete', 'error'})
    
    # States
    nfa.add_state("idle")
    nfa.add_state("created")
    nfa.add_state("running")
    nfa.add_state("paused")
    nfa.add_state("completed", is_accepting=True)
    nfa.add_state("failed")
    
    nfa.set_start_state("idle")
    
    # Normal flow
    nfa.add_transition("idle", "create", "created")
    nfa.add_transition("created", "start", "running")
    nfa.add_transition("running", "execute", "running")
    nfa.add_transition("running", "complete", "completed")
    
    # Pause/Resume
    nfa.add_transition("running", "pause", "paused")
    nfa.add_transition("paused", "resume", "running")
    
    # Error handling
    nfa.add_transition("created", "error", "failed")
    nfa.add_transition("running", "error", "failed")
    nfa.add_transition("paused", "error", "failed")
    
    scenarios = [
        ("create start execute complete", "Normal task completion"),
        ("create start execute pause resume execute complete", "Task with pause/resume"),
        ("create start execute error", "Task with error"),
        ("create start execute", "Incomplete task"),
    ]
    
    print("\nTask Execution Scenarios:")
    print("-" * 70)
    
    for scenario, description in scenarios:
        steps = scenario.split()
        result = nfa.accepts(scenario)
        print(f"\nScenario: {description}")
        print(f"Steps: {' -> '.join(steps)}")
        print(f"Status: {'SUCCESS' if result else 'INCOMPLETE/FAILED'}")


def example_agent_resource_allocation():
    """
    Example: AI Agent Resource Allocation Decision
    
    An NFA that models how an AI agent decides on resource allocation.
    """
    print("\n" + "=" * 70)
    print("Example: AI Agent Resource Allocation Decision")
    print("=" * 70)
    
    nfa = NFA(alphabet={'analyze', 'request', 'approve', 'deny'})
    
    # States
    nfa.add_state("start")
    nfa.add_state("analyzed")
    nfa.add_state("requested")
    nfa.add_state("approved", is_accepting=True)
    nfa.add_state("denied")
    
    nfa.set_start_state("start")
    
    # Decision flow
    nfa.add_transition("start", "analyze", "analyzed")
    nfa.add_transition("analyzed", "request", "requested")
    nfa.add_transition("requested", "approve", "approved")
    nfa.add_transition("requested", "deny", "denied")
    
    # Alternative paths
    nfa.add_transition("start", "request", "requested")
    nfa.add_transition("analyzed", "approve", "approved")
    
    scenarios = [
        ("analyze request approve", "Full analysis and approval"),
        ("request approve", "Direct approval"),
        ("analyze request deny", "Analysis leads to denial"),
        ("analyze approve", "Analysis leads to direct approval"),
    ]
    
    print("\nResource Allocation Scenarios:")
    print("-" * 70)
    
    for scenario, description in scenarios:
        steps = scenario.split()
        result = nfa.accepts(scenario)
        print(f"\nScenario: {description}")
        print(f"Steps: {' -> '.join(steps)}")
        print(f"Result: {'APPROVED' if result else 'DENIED/PENDING'}")


if __name__ == "__main__":
    example_agent_trading_decision()
    example_agent_authentication()
    example_agent_task_execution()
    example_agent_resource_allocation()
    
    print("\n" + "=" * 70)
    print("All agent decision examples completed!")
    print("=" * 70)
    print("\nThese examples demonstrate how NFA can model AI agent behavior")
    print("in the context of BAP-578 Non-Fungible Agents (NFAs).")
