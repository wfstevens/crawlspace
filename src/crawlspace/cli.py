"""Command-line interface for Crawlspace."""

from typing import Annotated

from cyclopts import App, Parameter

app = App(
    name="crawlspace",
    help="Track rental prices across listing platforms",
    version="0.1.0",
)


def main() -> None:
    """Entry point for the CLI application."""
    app()


@app.command
def scrape(
    url: str,
    max_pages: Annotated[int, Parameter(help="Maximum pages to scrape")] = 10,
    output: Annotated[str, Parameter(help="Output file path")] = "data.json",
) -> None:
    """
    Scrape rental listings from a URL.

    Parameters
    ----------
    url : str
        The URL to scrape
    max_pages : int
        Maximum number of pages to scrape (default: 10)
    output : str
        Output file path for results (default: data.json)
    """
    print(f"Scraping {url} (max {max_pages} pages) -> {output}")
    # TODO: Implement scraping logic


@app.command
def analyze(
    input_file: str,
    trend: bool = False,
) -> None:
    """
    Analyze rental price data.

    Parameters
    ----------
    input_file : str
        Path to data file
    trend : bool
        Show price trends over time
    """
    print(f"Analyzing {input_file}")
    if trend:
        print("Showing trends...")
    # TODO: Implement analysis logic


@app.command
def watch(
    url: str,
    interval: Annotated[int, Parameter(help="Check interval in minutes")] = 60,
) -> None:
    """
    Watch a listing URL for price changes.

    Parameters
    ----------
    url : str
        URL to monitor
    interval : int
        How often to check (minutes)
    """
    print(f"Watching {url} every {interval} minutes")
    # TODO: Implement monitoring logic


if __name__ == "__main__":
    app()
