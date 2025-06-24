import os
import time
import gevent  # Добавьте этот импорт
from config import cfg
from http_clients.simple_office_api.facade import SimpleOfficeApiFacade
from locust import HttpUser, constant_pacing, events
from http_clients.simple_office_api.models import AuthLoginRequest
from dotenv import load_dotenv

from tasks.global_events import on_locust_init

load_dotenv()


def token_refresh_greenlet():
    """Greenlet для обновления токена каждые 2 минуты"""
    while True:
        try:
            facade = SimpleOfficeApiFacade()
            response = facade.user.refresh(refresh=AuthUserSO.refresh_token)

            AuthUserSO.auth_token = response.get('access_token')
            AuthUserSO.refresh_token = response.get('refresh_token')

            print(f"[{time.strftime('%H:%M:%S')}] Токен успешно обновлен: {AuthUserSO.auth_token[:10]}...")
        except Exception as e:
            print(f"[{time.strftime('%H:%M:%S')}] Ошибка при обновлении токена: {str(e)}")

        gevent.sleep(160)


@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    environment.base_url = os.getenv("BASE_URL_SO")
    print(environment.base_url)

    auth_response = SimpleOfficeApiFacade().user.login(
        payload=AuthLoginRequest(
            login=os.getenv("LOGIN_SO"),
            password=os.getenv("PASSWORD_SO")
        )
    )

    AuthUserSO.auth_token = auth_response.access_token
    AuthUserSO.refresh_token = auth_response.refresh_token
    print(f"Авторизация выполнена. Access token: {AuthUserSO.auth_token[:10]}...")

    gevent.spawn(token_refresh_greenlet)


class AuthUserSO:
    auth_token = None
    refresh_token = None

    @staticmethod
    def get_auth_token():
        auth_response = SimpleOfficeApiFacade().user.login(
            payload=AuthLoginRequest(
                login=os.getenv("LOGIN_SO"),
                password=os.getenv("PASSWORD_SO")
            )
        )
        return auth_response.access_token


class BaseUserSO(HttpUser):
    abstract = True
    host = cfg.api_host
    wait_time = constant_pacing(cfg.pacing_sec)
    instances = {}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # dev
        # self.office_oid = "d9cbaae0-9001-42b9-b83d-0b1aac660588"
        # self.first_floor_oid = "dc1b65f9-bd34-409b-95d0-c9f5b1a53837"
        # self.zone_oid = "c7b4a996-0e4d-42fa-838d-7b96673d0e5c"
        # self.type_oid = "db106175-eedd-447d-af80-590d9755fc85"
        # self.account_oid = "eec2ee21-1fba-4d7c-918d-c6d0df61ad1d"

        # Production
        self.office_oid = "07f0b98a-4c7a-424b-97ee-2e4332481f49"
        self.first_floor_oid = "faf5a0b4-ed38-4663-8d5a-bc922f36d83d"
        self.zone_oid = "b18eb65d-45a2-4c89-bc7e-a38e67a642a8" #в респонсе
        self.type_oid = "3f18d50b-6e2b-484d-af4c-9812e495fe62"
        self.account_oid = "a72b5daf-7f12-41aa-86e4-1ee1fff4afd7"

    @property
    def so(self):
        return SimpleOfficeApiFacade(auth_token=AuthUserSO.auth_token, session=self.client)
