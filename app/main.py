
from app.logger import setup_logger

logger = setup_logger()
import asyncio
import argparse

from app.client import fetch_multiple_posts
from app.exporter import export_to_csv, export_to_json


def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Asynchronous API Data Fetcher"
    )

    parser.add_argument(
        "--ids",
        nargs="+",
        type=int,
        required=True,
        help="Post IDs to fetch"
    )

    parser.add_argument(
        "--format",
        choices=["csv", "json"],
        default="json",
        help="Output file format"
    )

    return parser.parse_args()


async def main():

    args = parse_arguments()

    posts = await fetch_multiple_posts(args.ids)

    logger.info(f"Fetched {len(posts)} posts successfully.")

    if args.format == "csv":

        export_to_csv(posts, "output/posts.csv")

    else:

        export_to_json(posts, "output/posts.json")


if __name__ == "__main__":
    asyncio.run(main())

