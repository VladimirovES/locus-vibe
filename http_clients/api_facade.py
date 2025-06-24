from typing import Optional

import requests as requests

from http_clients.our_fancy_api.facade import OurFancyApi


class ApiFacade:

    our_fancy_api: "OurFancyApi"

    def __init__(
        self,
        auth_token: Optional[str] = None,
        session: Optional[requests.Session] = None,
    ):
        self.auth_token = auth_token
        self.session = session
        self._instances = {}

    def __getattr__(self, name: str):
        if name not in self._instances:
            self._instances[name] = self._initialize_api(name)
        return self._instances[name]

    def _initialize_api(self, name: str):
        api_classes = {
            "our_fancy_api": OurFancyApi,
        }
        if name in api_classes:
            return api_classes[name](self.auth_token)
        else:
            raise AttributeError(f"No such API facade: {name}")
