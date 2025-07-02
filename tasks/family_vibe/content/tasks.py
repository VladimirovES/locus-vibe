import random
from typing import List

from http_clients.our_fancy_api.models import ContentFileUpload, ContentFileBulkUpload, PatchedContentFileUpdate
from tasks.family_vibe.base_user import BaseTaskSet, BaseUser

from my_codegen.pydantic_utils.data_generator_pydantic import GenerateData, fake

from locust import task


class ContentTask(BaseTaskSet):
    content = None
    contents: List[ContentFileUpload] = None

    def create_content(self):
        payload = GenerateData(ContentFileUpload()).fill_all_fields().build()
        content = self.fancy.content.contentcreate(payload)
        self.contents.append(content)
        self.content = self.contents[-1]
        return content

    def on_start(self):
        # todo добавить в генератор рандмоные url ?? или посмотреть как работает
        self.create_content()

    @task
    def create_content(self):
        content = self.create_content()

    @task
    def bulk_upload(self):
        payload = GenerateData(ContentFileBulkUpload).fill_all_fields().build()
        self.fancy.content.contentbulkuploadcreate(payload)

    @task
    def retrieve_content(self):
        content = self.fancy.content.contentretrieve(id=self.content.id)

        # TODO добавить возомжность, при падающем ассерте
        # убирать один запрос из статиски и доавблять его как упавший

    @task
    def get_content_list(self):
        params = {}
        self.fancy.content.contentlist()

    @task
    def update_content(self):
        payload=GenerateData(PatchedContentFileUpdate).fill_all_fields().build()

        self.fancy.content.contentpartialupdate(id=self.content.id, payload=payload)


    @task
    def delete_content(self):
        content = self.contents[0]
        self.contents.pop(content)

        self.fancy.contentdelete(id=content.id)


class ContentUser(BaseUser):
    tasks = [ContentTask]
