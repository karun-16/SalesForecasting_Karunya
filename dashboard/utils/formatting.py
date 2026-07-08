def format_currency(value):
    if value >= 10_000_000:
        return f"₹{value/10_000_000:.2f} Cr"
    elif value >= 100_000:
        return f"₹{value/100_000:.2f} Lakh"
    elif value >= 1_000:
        return f"₹{value/1_000:.2f} K"
    return f"₹{value:.2f}"

def format_number(value):
    if value >= 10_000_000:
        return f"{value/10_000_000:.2f} Cr"
    elif value >= 100_000:
        return f"{value/100_000:.2f} L"
    elif value >= 1_000:
        return f"{value/1_000:.2f} K"
    return f"{value:.2f}"
    
def format_percent(value):
    return f"{value:.2f}%"
