from http_clients.checkpoints.models import CheckpointCreate, CheckpointSearchData
from tasks.SC.base_user import BaseUserSC

from locust import  task

from tasks.SC.data import TestData
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData


class Checkpoints(BaseUserSC):
    @task
    def create(self):
        payload = GenerateData(CheckpointCreate).fill_all_fields().build()
        self.checkpoints.checkpoints.route_post_data_callback(project_oid=TestData.project_oid, payload=payload)

    @task
    def search_checkpoint(self):
        payload = CheckpointSearchData()
        self.checkpoints.checkpoints.search_checkpoint(project_oid=TestData.project_oid, payload=payload)


