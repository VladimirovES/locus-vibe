from typing import Optional

import requests as requests


from http_clients.our_fancy_api.endpoints.auth_client import Auth
from http_clients.our_fancy_api.endpoints.content_client import Content
from http_clients.our_fancy_api.endpoints.notifications_client import Notifications
from http_clients.our_fancy_api.endpoints.users_client import Users
from http_clients.our_fancy_api.endpoints.vibes_client import Vibes


class OurFancyApi:
    def __init__(
        self,
        auth_token: Optional[str] = None,
        session: Optional[requests.Session] = None,
    ):
        self.auth = Auth(auth_token, session=session)
        self.content = Content(auth_token, session=session)
        self.notifications = Notifications(auth_token, session=session)
        self.users = Users(auth_token, session=session)
        self.vibes = Vibes(auth_token, session=session)
