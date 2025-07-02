import random

from http_clients.our_fancy_api.models import ContentFileUpload, UserSignIn
from tasks.family_vibe.base_user import BaseTaskSet, BaseUser

from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData, fake

from locust import task


class UsersTasks(BaseTaskSet):
    @task
    def get_me(self):
        self.fancy.users.usersmeretrieve()

    @task
    def sign_in(self):
        payload = GenerateData(UserSignIn).fill_all_fields().build()
        response = self.fancy.users.userssignincreate(payload=payload)
        assert response.phoneNumber == payload.phoneNumber

class UsersUser(BaseUser):
    tasks = [UsersTasks]

