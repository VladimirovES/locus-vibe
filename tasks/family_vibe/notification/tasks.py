from tasks.family_vibe.base_user import BaseTaskSet, BaseUser


from locust import task


class NotificationTask(BaseTaskSet):

    @task
    def get_list_notification(self):
        params = {}
        self.fancy.notifications.notificationslist(params=params)

    @task
    def delete_all_notifications(self):
        self.fancy.notifications.notificationsdeletealldestroy()


class NotificationUser(BaseUser):
    tasks = [NotificationTask]
