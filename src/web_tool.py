from bs4 import BeautifulSoup
from fastmcp import FastMCP
import requests


class WebSeeker:
    def __init__(self, mcp_instance: FastMCP) -> None:
        """
        Web検索能力を提供するツールです。

        Parameters
        ----------
        mcp_instance : FastMCP
            FastMCPのインスタンス
        """
        self.mcp = mcp_instance
