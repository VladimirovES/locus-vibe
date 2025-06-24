from datetime import datetime, time
import time as time_sleep

from config import fake
from http_clients.simple_office_api.models import (
    LoginInfo,
    Room_listQuery,
    UserLoginInfoRequest,
    Floor_listQuery,
    Table_listQuery,
    RoomPayload,
    TablePayload,
    RoomResponse,
    TableResponse,
    RoomMarkerPayload,
    TableMarkerPayload,
    Booking_createRequest, WebSingleBooking, OccupancyRequest,
)
from tasks.SO.base_user import BaseUserSO

from locust import task

from dateutil.relativedelta import relativedelta


class StartPage(BaseUserSO):
    @task
    def get_offices(self):
        self.so.user.hints()

        payload = UserLoginInfoRequest(
            account=self.account_oid,
            login_info=LoginInfo().model_dump(),
            timezone=3
        )

        self.so.user.me()
        self.so.user.login_info(payload=payload)

        self.so.office.office_list()


class MainPage(BaseUserSO):
    def on_start(self):
        room_payload = RoomPayload(
            floor=self.first_floor_oid,
            images=[],
            table_images=[],
            table_tags=[],
            title=f"TEST_LOAD_{fake.email()}",
            type=self.type_oid,
            visible_on_map=True,
            zone=self.zone_oid,
        )
        self.room: RoomResponse = self.so.room.room_create(payload=room_payload)

        self.table: TableResponse = self.so.table_admin.create_table(
            payload=TablePayload(
                room=self.room.id, title=f"TEST_LOAD_{fake.name()}")
        )

        self.so.room.create_marker(
            payload=RoomMarkerPayload(icon="laptop", room=self.room.id, type="Рабочее место", x="82.42", y="13.51")
        )

        self.so.table_admin.create_marker(
            payload=TableMarkerPayload(table=self.table.id, x="82.42", y="13.51")
        )

    @task
    def open_main_page(self):
        self.so.room_type.room_type_list(
            query=Room_listQuery(office=self.office_oid, bookable="true")
        )
        floors = self.so.floor.floor_list(query=Floor_listQuery(office=self.office_oid))

        self.so.floor.table_markers(
            query=Table_listQuery(
                floor=floors[0].id,
                date_from=datetime.combine(datetime.now().date(), time.min),
                date_to=datetime.combine(datetime.now().date(), time.max),
            )
        )
        self.so.floor.room_markers(
            query=Table_listQuery(
                floor=floors[0].id,
                date_from=datetime.combine(datetime.now().date(), time.min),
                date_to=datetime.combine(datetime.now().date(), time.max),
            )
        )

        today_str = datetime.now().strftime("%Y-%m-%d")
        next_year = (datetime.now() + relativedelta(years=1)).strftime("%Y-%m-%d")

        self.so.user.occupancy(payload=OccupancyRequest(
            office=self.office_oid,
            timezone="Etc/GMT+7",
            time_start="00:00",
            time_end="23:59",
            start_period=today_str,
            end_period=next_year)
        )

        self.so.office.get_office_tags(id=self.office_oid)

    @task
    def booking_room(self):
        date_from = datetime.combine(datetime.now().date(), time.min).strftime('%Y-%m-%dT%H:%M:%SZ')
        date_to = datetime.combine(datetime.now().date(), time.max).strftime('%Y-%m-%dT%H:%M:%SZ')

        time_sleep.sleep(2)

        self.so.booking.get_single_booking(params={
            'date_from': date_from,
            'date_to': date_to,
            'table': self.table.id
        })
        self.so.booking.check_overbooking(params={
            'date_from': date_from,
            'date_to': date_to,
            'room_type': self.type_oid
        })

        payload_booking = Booking_createRequest(
            table=self.table.id,
            date_from=date_from,
            date_to=date_to
        )
        time_sleep.sleep(2)

        booking: WebSingleBooking = self.so.booking.booking_create(payload=payload_booking)

        time_sleep.sleep(2)

        if isinstance(booking, WebSingleBooking):
            self.so.booking.booking_cancel(booking_id=booking.id)

    def on_stop(self):
        self.so.room.room_delete(rooms=[self.room.id])


class BookingsPage(BaseUserSO):
    @task
    def me_info(self):
        self.so.booking.me(params={'start': 0, 'limit': 10})
        time_sleep.sleep(3)
        # today_str = datetime.now().strftime("%Y-%m-%d")
        # next_year = (datetime.now() + relativedelta(years=1)).strftime("%Y-%m-%d")
        #
        # self.so.user.occupancy(payload=OccupancyRequest(
        #     office=self.office_oid,
        #     timezone="Etc/GMT+7",
        #     time_start="00:00",
        #     time_end="23:59",
        #     start_period=today_str,
        #     end_period=next_year)
        # )
        time_sleep.sleep(3)


class EmployeesPage(BaseUserSO):
    @task
    def page_endpoints(self):
        self.so.user.user_in_office()
        self.so.user.presence(params={'start': 0, 'limit': 10})

        time_sleep.sleep(1)

        self.so.user.presence(params={'start': 10, 'limit': 10})
        self.so.user.teams()
