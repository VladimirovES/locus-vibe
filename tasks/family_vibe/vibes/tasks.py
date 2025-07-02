import random

from http_clients.our_fancy_api.models import VibeCreate, PatchedVibeUpdate, VibeUpdate
from tasks.family_vibe.base_user import BaseTaskSet, BaseUser

from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData, fake

from locust import task


class VibesTask(BaseTaskSet):

    vibes = None

    def _post_vibe(self):
        payload = GenerateData(VibeCreate()).fill_all_fields().build()
        vibe = self.fancy.vibes.vibescreate(payload)
        self.vibes.append(vibe)
        return payload, vibe


    def on_start(self):
        self._post_vibe()

    @task
    def create_vibe(self):
        payload, vibe = self._post_vibe()
        assert payload == vibe

    @task
    def get_vibes_list(self):
        params = {}
        vibe_list = self.fancy.vibes.vibeslist(params=params)

    @task
    def get_vibe(self):
        vibe = self.fancy.vibes.vibesretrieve(id=self.vibes[-1].id)


    @task
    def get_my_vibes(self):
        params = {}
        self.fancy.vibes.vibesmylist(params=params)

    @task
    def update_vibe(self):
        payload = GenerateData(VibeUpdate()).fill_all_fields().build()
        update = self.fancy.vibes.vibespartialupdate(id=self.vibes[0].id, payload=payload)
        assert payload == update


    @task
    def delete_vibe(self):
        vibe = self.vibes[0].id
        self.vibes.delete(vibe)
        self.fancy.vibes.vibesdelete(id=self.vibes[0].id)



class VibesUser(BaseUser):
    tasks = [VibesTask]



