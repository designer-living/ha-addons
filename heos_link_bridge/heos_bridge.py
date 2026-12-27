import asyncio
import json
import logging
from py_ha_ws_client.client import HomeAssistantWsClient

from heos_link_control_proxy.heos_protocol import HeosProtocol
from heos_link_control_proxy.home_assistant_handler import HomeAssistantHandler

OPTIONS_PATH = '/data/options.json'

def convert_config(config = {}):
    converted_config = {}
    heos_links = config.get('heos_links', [])
    for heos_link in heos_links:
        ip = heos_link.get("heos_link_ip")

        converted_heos = {}

        ha_media_player_entity_id = heos_link.get("ha_media_player_entity_id", None)
        if  ha_media_player_entity_id:
            converted_heos["entity_id"] = ha_media_player_entity_id

        ha_media_player_heos_source = heos_link.get("ha_media_player_heos_source", None)
        if ha_media_player_heos_source:
            converted_heos["ha_source"] = ha_media_player_heos_source

        ha_media_player_non_heos_source = heos_link.get("ha_media_player_non_heos_source", None)
        if ha_media_player_non_heos_source:
            converted_heos["non_ha_source"] = ha_media_player_non_heos_source

        heos_source = heos_link.get("heos_source", None)
        if heos_source:
            converted_heos["heos_source"] = heos_source
        
        non_heos_source = heos_link.get("non_heos_source", None)
        if non_heos_source:
            converted_heos["non_heos_source"] = non_heos_source

        converted_config[ip] = converted_heos

    return converted_config

class HeosBridgeProxy():

    def __init__(self, config, bridge_host='0.0.0.0', bridge_port=23):
        self.bridge_host = bridge_host
        self.bridge_port = bridge_port
        logging.debug(f"Config: {config}")
        self.config = config
        self.client = HomeAssistantHandler(HomeAssistantWsClient.in_ha_addon())

    async def main(self):
        logging.info("Connecting to Home Assistant")
        await self.client.connect()
        logging.info("Connected to Home Assistant")

        loop = asyncio.get_running_loop()
        server = await loop.create_server(
            lambda: HeosProtocol(self.client, self.config),
            self.bridge_host, self.bridge_port)

        async with server:
            logging.info(f"Server Started on {self.bridge_host}:{self.bridge_port}")
            await server.serve_forever()


if __name__ == '__main__':

    config = {}
    with open(OPTIONS_PATH) as f:
        config = json.load(f)
        log_level = config.get("log_level", "INFO")
        level = logging.getLevelName(log_level.upper())
        logging.basicConfig(level=level)
        logging.info(f"Home assistant addon config: {config}")
    heos_bridge_config = convert_config(config)
    server = HeosBridgeProxy(heos_bridge_config)
    asyncio.run(server.main())
