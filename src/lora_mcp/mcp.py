from fastmcp import FastMCP
from lora_hardware_model import LoraHardwareModel, Action, State
from .utils import logger

class LoraMCP:

  def __init__(self):
    self.lora: LoraHardwareModel | None = None
    self.mcp: FastMCP | None = None

  async def setup(self):
    port_filter = "/dev/cu.usbserial-59680236201"
    self.lora = LoraHardwareModel(logger, port_filter=port_filter)

    self.mcp = FastMCP("LoraMCP")
    self._register_tools()

  def _register_tools(self):
      @self.mcp.tool()
      async def ping(id: int) -> State:
        await self.lora.start()
        return await self.lora.ping(id)

      @self.mcp.tool()
      async def config_get() -> Action:
        return await self.lora.config_get()

      @self.mcp.tool()
      async def config_sync(id: int, params: Action) -> bool:
        return await self.lora.config_sync(id, params)

  def run(self, port: int = 8000):
    self.mcp.run(transport="http", port=port)
