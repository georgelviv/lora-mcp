from fastmcp import FastMCP
from lora_hardware_model import LoraHardwareModel, Action, State
from .utils import logger

class LoraMCP:

  def __init__(self):
    self.lora: LoraHardwareModel | None = None
    self.mcp: FastMCP | None = None

  async def setup(self):
    port_filter = "/dev/cu.usbserial"
    self.lora = LoraHardwareModel(logger, port_filter=port_filter)

    self.mcp = FastMCP("LoraMCP")
    self._register_tools()
    

  def _register_tools(self):
      @self.mcp.tool()
      async def lora_start():
        await self.lora.stop()
        await self.lora.start()

      @self.mcp.tool()
      async def lora_ping(id: int) -> State:
        results = await self.lora.ping(id)
        return results

      @self.mcp.tool()
      async def lora_config_get() -> Action:
        return await self.lora.config_get()

      @self.mcp.tool()
      async def lora_config_sync(id: int, params: Action) -> bool:
        return await self.lora.config_sync(id, params)

  def run(self, port: int = 8000):
    self.mcp.run(transport="http", port=port)
