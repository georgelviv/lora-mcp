from lora_mcp import LoraMCP
import asyncio

def main():
  server = LoraMCP()
  asyncio.run(server.setup())
  server.run(port=8000)

if __name__ == "__main__":
  main()