from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import CreateFolderRequest
from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData
from locust import task


class GetFolders(BaseUserSC):
    def on_start(self):
        super().on_start()
        payload = [GenerateData(CreateFolderRequest).fill_required().build()]
        self.folder = self.cde.folders.create_folders(
            project_oid=self.environment.project_oid, payload=payload
        )

    @task
    def get_folder(self):
        self.cde.folders.get_folder_by_oid(
            project_oid=self.environment.project_oid, folder_oid=self.folder[0].oid
        )

    # @task
    # def create_root_folder(self):
    #     payload = [GenerateData(CreateFolderRequest).fill_required().build()]
    #     self.cde.folders.create_folders(
    #         project_oid=self.environment.project_oid, payload=payload
    #     )
