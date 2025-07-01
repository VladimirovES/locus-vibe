import logging
import os

from dotenv import load_dotenv

from locust import HttpUser, constant_pacing, events, FastHttpUser, SequentialTaskSet, TaskSet

from config import cfg, logger
from http_clients.our_fancy_api.facade import OurFancyApi
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData

from http_clients.our_fancy_api.models import UserSignUp
from tasks.global_events import on_locust_init

load_dotenv()


class AuthUser:
    auth_token = None

    @staticmethod
    def get_auth_token():
        payload = GenerateData(UserSignUp).fill_all_fields().build()
        OurFancyApi().users.userssignupcreate(payload)


class BaseUser(FastHttpUser):
    abstract = True
    host = cfg.api_host
    wait_time = constant_pacing(cfg.pacing_sec)


class BaseTaskSetMixin:
    """Общая функциональность для всех TaskSet"""
    abstract = True
    host = cfg.api_host
    wait_time = constant_pacing(cfg.pacing_sec)

    def on_start(self):
        self.fancy = OurFancyApi(auth_token=AuthUser.auth_token, session=self.user.client)


class BaseTaskSet(BaseTaskSetMixin, TaskSet):
    pass


class BaseSequentialTaskSet(BaseTaskSetMixin, SequentialTaskSet):
    pass
