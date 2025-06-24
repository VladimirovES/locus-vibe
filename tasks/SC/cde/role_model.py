from tasks.SC.base_user import BaseUserSC
from http_clients.cde.models import (
    CreateRoleGroupRequest,
    SetUsersForRoleGroupRequest,
    GetUsersFilterRequest,
    UsersFilterRequest,
)
from locust import task

from tasks.SC.data import TestData, fake


class RoleModel(BaseUserSC):
    def on_start(self):
        super().on_start()
        payload = CreateRoleGroupRequest(
            name=f"test_{fake.uuid4()}",
            permissions=TestData.permissions
        )
        self.role_group = self.cde.rolegroups.create_role_group(
            project_oid=self.environment.project_oid, payload=payload
        )

    @task
    def set_user_to_group(self):
        self.cde.rolegroups.set_users_for_role_group(
            role_group_id=self.role_group.oid,
            project_oid=self.environment.project_oid,
            payload=SetUsersForRoleGroupRequest(users=[]),
        )

        self.cde.rolegroups.get_my_role_group(project_oid=self.environment.project_oid)

    @task
    def get_user_in_list(self):
        payload = GetUsersFilterRequest(
            sort=["full_name"],
            filters=UsersFilterRequest(
                search="",
                position_name__in=None,
                company_name__in=None,
                role_group_name__in=None,
                search_by=["full_name"],
            ),
            without_me=False,
            have_role_group=True,
        )
        self.cde.users.get_users(
            payload=payload,
            project_oid=self.environment.project_oid
        )
