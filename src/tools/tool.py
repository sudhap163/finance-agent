
class Tool:
    """
    Tool interface
    """

    def run(self, query: str) -> str:
        """
        Runs the tool
        """
        raise NotImplementedError
