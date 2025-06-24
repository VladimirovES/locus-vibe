from http_clients.checkpoints.models import CheckpointCreate, AccessPassCreate, AccessPassShortRead
from tasks.SC.base_user import BaseUserSC

from locust import task

from tasks.SC.data import TestData
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData


class AccessPassesCreate(BaseUserSC):
    @task
    def create(self):
        payload = GenerateData(CheckpointCreate).fill_all_fields().build()
        self.checkpoint = self.checkpoints.checkpoints.route_post_data_callback(
            project_oid=TestData.project_oid,
            payload=payload)

        payload = GenerateData(AccessPassCreate).fill_required().set_field(checkpoint_oid=self.checkpoint.oid).build()
        self.checkpoints.accesspasses.create_access_pass(project_oid=TestData.project_oid, payload=payload)


class AccessPassesRetrieve(BaseUserSC):
    def on_start(self):
        super().on_start()
        payload = GenerateData(CheckpointCreate).fill_all_fields().build()
        self.checkpoint = self.checkpoints.checkpoints.route_post_data_callback(
            project_oid=TestData.project_oid,
            payload=payload)


        payload = (GenerateData(AccessPassCreate)
                   .fill_required()
                   .set_field(checkpoint_oid=self.checkpoint.oid,
                              files=[],
                              comment='Test_LOAD',
                              pass_type=True)
                   .build())

        self.access_pass: AccessPassShortRead = self.checkpoints.accesspasses.create_access_pass(
            project_oid=TestData.project_oid,
            payload=payload
        )

    @task
    def get_access(self):
        self.checkpoints.accesspasses.route_retrieve_callback(project_oid=TestData.project_oid,
                                                              access_pass_oid=self.access_pass.oid)
