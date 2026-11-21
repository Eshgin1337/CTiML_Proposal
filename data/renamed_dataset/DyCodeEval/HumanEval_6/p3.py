from typing import List

def f(a: str) -> List[int]:
    """
    In a bank's transaction monitoring system, you need to analyze patterns of nested financial transactions to identify potential money laundering schemes. Each transaction pattern is represented as a string of nested parentheses, where pairs of parentheses indicate layers of transaction dependencies between accounts. A single pair of parentheses represents a direct transaction, while nested parentheses represent transactions routed through intermediary accounts. Given a string containing multiple transaction patterns separated by spaces, determine the maximum depth of transaction nesting for each pattern. The depth indicates how many intermediary accounts a transaction flows through, helping identify complex transaction chains that require additional scrutiny. For example, a pattern like "(()())" represents two sub-transactions within a main transaction with a depth of 2, while "((()))" represents a chain of transactions flowing through three intermediary accounts with a depth of 3.
    
    >>>f('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]
    """
    def parse_paren_group(s):
        depth = 0
        max_depth = 0
        for c in s:
            if c == '(':
                depth += 1
                max_depth = max(depth, max_depth)
            else:
                depth -= 1

        return max_depth

    return [parse_paren_group(x) for x in a.split(' ') if x]
