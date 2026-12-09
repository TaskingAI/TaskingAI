from aiohttp import ClientSession

from bundle_dependency import *
from config import CONFIG


class Floo(BundleHandler):
    async def verify(self, credentials: BundleCredentials):
        floo_key: str = credentials.get("FLOO_KEY")

        url = "https://api.getfloo.com/v1/apps"

        headers = {
            "Authorization": f"Bearer {floo_key}",
            "Content-Type": "application/json",
        }

        async with ClientSession() as session:
            async with session.get(url=url, headers=headers, proxy=CONFIG.PROXY) as response:
                if response.status == 200:
                    pass
                else:
                    raise_credentials_validation_error()
