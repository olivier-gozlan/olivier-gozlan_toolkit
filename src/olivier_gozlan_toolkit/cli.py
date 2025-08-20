# import logging
import click
from loguru import logger

# Configure logging classique
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)


@click.command()
@click.option(
    "--name",
    help="The person to greet.",
)
def hello(name: str) -> None:
    """
    Say hello to  NAME.

    Args:
        name:str that contain person's name

    Returns:
        None
    """
    click.echo(f"Hello {name}!")
    # logger.log(logging.INFO, "✅ Hello executed.")
    logger.info("✅ Hello executed.")


if __name__ == "__main__":
    hello()
