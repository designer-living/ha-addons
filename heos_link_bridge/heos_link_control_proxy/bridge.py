import asyncio
import logging
from py_ha_ws_client.client import HomeAssistantWsClient

from heos_link_control_proxy.heos_protocol import HeosProtocol
from heos_link_control_proxy.home_assistant_handler import HomeAssistantHandler

class HeosBridgeProxy():

    def __init__(self, config, ha_ws_client = None, bridge_host = '0.0.0.0', bridge_port = 23):
        self.bridge_host = bridge_host
        self.bridge_port = bridge_port
        logging.debug(f"Config: {config}")
        self.config = config
        if ha_ws_client:
            ha_ws_client = ha_ws_client
        else:
            ha_ws_client = HomeAssistantWsClient.in_ha_addon()
        self.client = HomeAssistantHandler(
            ha_ws_client
        )            



    async def main(self):

        logging.info("Connecting to Home Assistant")
        
        self.client.connect()
        logging.info("Connected  to Home Assistant")

        loop = asyncio.get_running_loop()

        logging.info("Starting Server")
        server = await loop.create_server(
            lambda: HeosProtocol(self.client, self.config),
            self.bridge_host, self.bridge_port)

        async with server:
            logging.info(f"Server Started on {self.bridge_host}:{self.bridge_port}")
            await server.serve_forever()        
