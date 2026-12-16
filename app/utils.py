def format_greeting(name:str,greeting:str = "Hello") -> str:
    """Return a clean greeting msg"""
    return f"{greeting}, {name.strip().title()}!"

def clamp(value:int, minimum:int, maximum:int):
    """Keep a number between minimum and maximum"""
    if value < minimum:
        return minimum
    if value > maximum:
        return maximum
    return value