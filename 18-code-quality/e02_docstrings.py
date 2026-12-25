def gross(net):
    """Return gross using the exercise VAT rate of 23%."""
    # Assumed VAT rate for this exercise is 23%.
    return net * 1.23


print(gross(100))