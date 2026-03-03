import asyncio
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

async def main():
    print(OPENAI_API_KEY)


if __name__ == "__main__":
    asyncio.run(main())
