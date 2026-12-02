
__all__ = ["parse_line", "grade", "passing"]

def __getattr__(name):
    if name == "parse_line":
        from .parsing import parse_line
        return parse_line

    if name in ("grade", "passing"):
        from .grading import grade, passing
        return {"grade": grade, "passing": passing}[name]

    raise AttributeError(f"module 'gradebook' has no attribute '{name}'")
