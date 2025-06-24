from locust import LoadTestShape


class ContinuousRampUpShape(LoadTestShape):
    users_per_second = 0.25  # 15 пользователей в минуту
    max_users = 2000
    spawn_rate = 10

    def tick(self):
        run_time = self.get_run_time()

        target_users = int(self.users_per_second * run_time)

        if target_users > self.max_users:
            target_users = self.max_users

        return (target_users, self.spawn_rate)
