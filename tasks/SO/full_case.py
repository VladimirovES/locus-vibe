from tasks.SO.main.offices import StartPage, MainPage, BookingsPage, EmployeesPage

from locust import LoadTestShape

StartPage.weight = 10
MainPage.weight = 70
BookingsPage.weight = 13
EmployeesPage.weight = 7

__all__ = [
    "StartPage",
    "MainPage",
    "BookingsPage",
    "EmployeesPage",
]


class ContinuousRampUpShape(LoadTestShape):
    users_per_second = 0.25
    max_users = 2000
    spawn_rate = 10

    def tick(self):
        run_time = self.get_run_time()

        target_users = int(self.users_per_second * run_time)

        if target_users > self.max_users:
            target_users = self.max_users

        return (target_users, self.spawn_rate)
