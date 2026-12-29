class ComputorError(Exception):
    """Basic error class"""


class LexerError(ComputorError):
    """Error while tokenizing the input"""


class ParserError(ComputorError):
    """Error while creating the AST"""


class MathError(ComputorError):
    """Mathematical error"""
