from tasks.SC.base_user import BaseUserSC

from locust import task

from tasks.SC.data import TestData


class GetUsers(BaseUserSC):

    @task
    def request_users(self):
        self.sl.users.get_users(
            project=TestData.project_id,
            email=True
        )
