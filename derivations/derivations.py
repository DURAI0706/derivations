def print_leftmost_derivation(tree):
    """
    Leftmost derivation (expand leftmost non-terminal at each step).
    """
    productions = tree.productions()
    current = [tree.label()]

    print("Leftmost Derivation:")
    print(" ".join(current))

    for prod in productions:
        for i, symbol in enumerate(current):
            if symbol == prod.lhs().symbol():
                current = current[:i] + [
                    sym.symbol() if hasattr(sym, "symbol") else str(sym)
                    for sym in prod.rhs()
                ] + current[i + 1:]
                print(" ".join(current))
                break


def print_rightmost_derivation(tree):
    """
    Rightmost derivation (expand rightmost non-terminal at each step).
    """
    productions = tree.productions()
    current = [tree.label()]

    print("Rightmost Derivation:")
    print(" ".join(current))

    for prod in productions:
        for i in range(len(current) - 1, -1, -1):  # scan from right
            if current[i] == prod.lhs().symbol():
                current = current[:i] + [
                    sym.symbol() if hasattr(sym, "symbol") else str(sym)
                    for sym in prod.rhs()
                ] + current[i + 1:]
                print(" ".join(current))
                break


def print_top_down_derivation(tree):
    """
    Top-down derivation = same as leftmost derivation,
    but described as root expansion downward.
    """
    print("Top-Down Derivation:")
    print_leftmost_derivation(tree)


def print_bottom_up_derivation(tree):
    """
    Bottom-up derivation (start from words → combine into start symbol).
    """
    productions = tree.productions()
    words = tree.leaves()
    current = words[:]

    print("Bottom-Up Derivation:")
    print(" ".join(current))

    for prod in reversed(productions):
        rhs = [str(sym) for sym in prod.rhs()]
        for i in range(len(current) - len(rhs) + 1):
            if current[i:i+len(rhs)] == rhs:
                current = current[:i] + [prod.lhs().symbol()] + current[i+len(rhs):]
                print(" ".join(current))
                break


def print_all_derivations(tree):
    print_leftmost_derivation(tree)
    print()
    print_rightmost_derivation(tree)
    print()
    print_top_down_derivation(tree)
    print()
    print_bottom_up_derivation(tree)
