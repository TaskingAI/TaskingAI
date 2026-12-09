import json

from aiohttp import ClientSession


from bundle_dependency import *
from config import CONFIG


class ListApps(PluginHandler):
    async def execute(self, credentials: BundleCredentials, plugin_input: PluginInput) -> PluginOutput:
        floo_key: str = credentials.get("FLOO_KEY")

        url = "https://api.getfloo.com/v1/apps"

        headers = {
            "Authorization": f"Bearer {floo_key}",
            "Content-Type": "application/json",
        }

        async with ClientSession() as session:
            async with session.get(url=url, headers=headers, proxy=CONFIG.PROXY) as response:
                if response.status == 200:
                    data = await response.json()
                    return PluginOutput(data={"result": json.dumps(data)})
                else:
                    data = await response.json()
                    raise_provider_api_error(json.dumps(data))
