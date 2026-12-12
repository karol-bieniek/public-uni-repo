import json
from datetime import datetime, date, timedelta
import math


def read_from_file(path: str) -> dict:
    """
    Returns a data from json file.
    :param path: path to file
    :type path : str
    :return: data: from file
    """
    with open(path, 'r') as file_handle:
        data = json.load(file_handle)
    return data


def validate_day(day) -> date:
    """
    Returns day as a object of Date class.
    Raises expepctios when cannot do this change.

    :param day: day to validate
    :type day: any
    :return: date in dd-mm-yyyy format
    :rtype: date
    :raises InvalidDate: when date cannot be converted to expected format
    """
    if isinstance(day, str):
        try:
            day = datetime.strptime(day, "%d-%m-%Y").date()
        except ValueError:
            raise InvalidDate('Date must be in format dd-mm-yyyy and this day must exist.')
    elif isinstance(day, date):
        pass
    elif isinstance(day, datetime):
        day = day.date()
    else:
        raise InvalidDate('Incorret type of date')
    return day


class ReserveSchoolError(Exception):
    pass


class JsonError(Exception):
    pass


class HourError(Exception):
    pass


class InvalidDate(Exception):
    pass


class BathClosedError(Exception):
    pass


class PathError(Exception):
    pass


class InvalidWorkTimeError(Exception):
    def __init__(self, work_time):
        super().__init__('Time must be between 0 and 23!')
        self.work_time = work_time


class InvalidTupleError(Exception):
    pass


class NameError(Exception):
    pass


class NonPositiveLanesError(Exception):
    pass


class EmailError(Exception):
    pass


class ClientTypeError(Exception):
    def __init__(self, client_type):
        super().__init__("Incorrect client type. It must be 'private' or 'school'.")
        self.invalid_client_type = client_type


class Client:
    """
    Class Client. Describes client. Contains attributes:
    :param name: client name
    :type name: str
    :param email: client email
    :type email: str
    :param client_type: client type - private or school
    :type path : str
    """
    def __init__(self, name: str, email: str, client_type: str):
        """
        Initialize new client:
        :raises NameError: when name is empty
        :raises EmailError: when email is empty
        :raises ClientTypeError: when client is empty or is not 'private' or 'school'
        """
        if not name:
            raise NameError('Name cannot be empty')

        if not email:
            raise EmailError('Email cannot be empty')

        if not client_type:
            raise ClientTypeError(client_type)

        if client_type not in ['private', 'school']:
            raise ClientTypeError(client_type)

        self._name = name
        self._email = email
        self._client_type = client_type

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @property
    def client_type(self):
        return self._client_type

    def __str__(self):
        return f'{self.name}, {self.email}'


class Reservation:
    """
    Class Reservation. Describes reservation.
    Makes reservation and looks for avaliable term.

    Contains attributes:
    :param client: object of client class
    :type client: Client
    :param lanes: number of lanes in bath which make reservation
    :type lanes: int
    :param hours: hours to reserve
    :type hours: any
    :param day: day to make reservation default today
    :type day: any
    """
    def __init__(self, client: Client, lanes: int, path, hours, day):
        """
        Initialize new reservation.
        Changes hours to list when then are ints.
        Changes day to date object.

        :raises HoursError: when one of hours is less than one or when hour is in the past
        :raises InvalidDate: when day is in the past
        :raises ClientTypeError: when client is not object of Client class
        :raises NonPositiveLanesError: when number of lanes is negative or equal zero
        :raises PathError: when Path is empty
        """
        current_time = datetime.now().time()
        current_time = current_time.strftime('%H')

        if isinstance(hours, int):
            hours = [hours]
        if any(int(hour) < 1 for hour in hours):
            raise HourError('Cannot reserv for less than 1 our')

        self._day = validate_day(day)
        if self.day < date.today():
            raise InvalidDate('This is a day in the past')

        if any(int(hour) < int(current_time) for hour in hours) and self.day == date.today():
            raise HourError('One of these hour is in the past!')
        self._hours = [str(hour) for hour in hours]

        if not isinstance(client, Client):
            raise ClientTypeError("Client must be object of Client class")
        self._client = client

        if lanes < 1:
            raise NonPositiveLanesError('Number of lanes cannot be nonpositive')
        self._lanes = lanes

        if not path:
            raise PathError('Path to reservation history cannot be empty')
        self._path = path

    @property
    def hours(self):
        return self._hours

    @property
    def lanes(self):
        return self._lanes

    @property
    def client(self):
        return self._client

    @property
    def day(self):
        return self._day

    @property
    def path(self):
        return self._path

    def go_to_next_hour(self):
        """
        Increases self hours by one.
        """
        self._hours = [str(int(hour)+1) for hour in self._hours]

    def go_to_next_day(self):
        """
        Increases self day by one. (Goes to next day)
        """
        self._day = self._day + timedelta(days=1)

    def set_hour(self, new_hour, position: int):
        """
        Changes hour in given position to new given hour.
        :param new_hour: hour to replece
        :type new_hour: any
        :param position: define which position is changed
        :type position: int
        """
        self._hours[position] = str(new_hour)

    def __str__(self):
        hours = ''
        for hour in self.hours:
            if hour == self.hours[0]:
                hours += hour
            else:
                hours += ', ' + hour
        day = self.day.strftime('%d-%m-%Y')
        return f'Resevation on {day} at {hours} hours as {str(self.client)}'

    def get_info_about_hours(self) -> tuple:
        """
        Returns a tuple or two dicts.
        Dicts are representing a avaliable lanes and tickets
        where hours are keys.
        :return: avaliable lanes and avaliable tickets
        :rtype: tuple
        """
        day = self.day.strftime("%d-%m-%Y")
        data = read_from_file(self.path)
        avaliable_lanes = {}
        avaliable_tickets = {}

        for hour in self.hours:
            list_of_clients = data.get(day, {}).get(hour, {}).get('private', [])
            privates = len(list_of_clients)

            list_of_clients = data.get(day, {}).get(hour, {}).get('school', [])
            schools = len(list_of_clients)

            avaliable_lanes[hour] = self.lanes - schools
            avaliable_tickets[hour] = avaliable_lanes[hour] * 5 - privates
        return (avaliable_lanes, avaliable_tickets)

    def check_reserv_condidionts(self) -> tuple:
        """
        Check conditions for reservation.
        Returns a reservation status and
        hours, which are unabled to reservse.
        :return: reservation status(bool) and unavaliable hours(list)
        :rtype: tuple
        """
        reserv = True
        unavaliable_hours = []

        avaliable_lanes, avaliable_tickets = self.get_info_about_hours()
        if self.client.client_type == 'school':
            lanes_limit = math.floor(self.lanes * 0.35)
            if lanes_limit == 0:
                raise ReserveSchoolError('This baths do not reserve lanes for schools')
            for hour in self.hours:
                if avaliable_tickets[hour] - 5 < 0:
                    reserv = False
                    unavaliable_hours.append(hour)
                if self.lanes - avaliable_lanes[hour] + 1 > lanes_limit:
                    reserv = False
                    unavaliable_hours.append(hour)

        if self.client.client_type == 'private':
            for hour in self.hours:
                if avaliable_tickets[hour] <= 0:
                    reserv = False
                    unavaliable_hours.append(hour)
        return reserv, unavaliable_hours

    def make_reservation(self, working_hours):
        """
        Saves reservation in file or retruns a possible term of reservation.
        :param working_hours: hours when reservation can be made
        :type working_hours: list

        :retrun: string 'Reservation completed!'
        :rtype: str
        :return: calls seach_term method
        :rtype: str
        """
        conditions, unavaliable_hours = self.check_reserv_condidionts()
        if conditions is True:
            day = self.day.strftime("%d-%m-%Y")
            data = read_from_file(self.path)
            if day not in data:
                data[day] = {}
            for hour in self.hours:
                if hour not in data[day]:
                    data[day][hour] = {}
                if 'private' not in data[day][hour]:
                    data[day][hour]['private'] = []
                if 'school' not in data[day][hour]:
                    data[day][hour]['school'] = []
                data[day][hour][self.client.client_type].append(str(self.client))
            with open(self.path, 'w') as file:
                json.dump(data, file, indent=4)
            return 'Reservation completed!'
        else:
            return self.seach_term(working_hours)

    def seach_term(self, working_hours):
        """
        Searches for the nearest possible reservation.
        :param working_hours: hours when reservation can be made
        :type working_hours: list

        :return: text representation of the nearast possible reservation
        :rtype: str
        """
        working_hours = list(map(str, working_hours))
        differences = [int(b) - int(a) for a, b in zip(self.hours, self.hours[1:])]

        finded_term = False
        while (finded_term is False):
            self.go_to_next_hour()
            if not all(hour in working_hours for hour in self.hours):
                self.go_to_next_day()
                self.set_hour(working_hours[0], 0)
                for i in range(1, len(self.hours)):
                    hour_to_set = str(int(working_hours[i-1]) + differences[i-1])
                    self.set_hour(hour_to_set, i)
            finded_term = self.check_reserv_condidionts()[0]
        return str(self)


class Baths:
    """
    Class Baths. Describes baths.

    Contains attributes:
    :param name: name of baths
    :type name: str
    :param work_hours: time when bahts is opeb
    :type work_hours: list
    :param path_to_prices: path to file with price list
    :type path_to_prices: str
    :param path_to_reservation: path to file with reservations
    :type path_to_reservation: str
    :param lanes: number of lanes in baths
    :type lanes: int
    """
    def __init__(self, name: str, work_time: tuple, path_to_prices: str, path_to_reservation: str, lanes: int):
        """
        Converts work_time to work_hours.
        Inits other atributes
        :param work_hours: time of open and close baths
        :type work_time: tuple
        Initialize new baths.
        Adds or subtracks 24 for night work time.

        :raises NameError: when name is empty
        :raises NonPositiveLanesError: when lanes are negative or equal zero
        :raises ClientTypeError: when client is not object of Client class
        :raises PathError: when one of paths is empty
        :raises JsonError: when file is not json
        :raises InvalidTupleError: when work time is not a tuple or is too long tuple
        :raises InvalidWorkTimeError: when work time is negative or greater than 23
        """
        if not name:
            raise NameError('Name cannot be empty')

        lanes = int(lanes)
        if lanes < 1:
            raise NonPositiveLanesError('Number of lanes cannot be nonpositive')

        if not path_to_prices:
            raise PathError('Path to prices list cannot be empty')

        if not path_to_reservation:
            raise PathError('Path to reservation history cannot be empty')

        if path_to_prices[-5:] != '.json' or path_to_reservation[-5:] != '.json':
            raise JsonError('File must be .json type!')

        if not isinstance(work_time, tuple) or len(work_time) != 2:
            raise InvalidTupleError('Work time must be a tuple with 2 elements')

        open = int(work_time[0])
        close = int(work_time[1])
        if open < 0 or open > 23:
            raise InvalidWorkTimeError(open)
        if close < 0 or close > 23:
            raise InvalidWorkTimeError(close)
        if open > close:
            close += 24

        self._work_hours = []
        for hour in range(open, close):
            if hour >= 24:
                hour -= 24
            self._work_hours.append(hour)

        self._name = name
        self._lanes = lanes
        self._path_to_prices = path_to_prices
        self._path_to_reservation = path_to_reservation

    @property
    def name(self):
        return self._name

    @property
    def work_hours(self):
        return self._work_hours

    @property
    def lanes(self):
        return self._lanes

    @property
    def path_to_reservation(self):
        return self._path_to_reservation

    @property
    def path_to_prices(self):
        return self._path_to_prices

    def __str__(self):
        open, close = self.work_hours[0], self.work_hours[-1] + 1
        return f'Baths: {self.name}, open at {open}, close at {close}, lanes: {self.lanes}; reservation file: {self.path_to_reservation}'

    def __len__(self):
        return len(str(self))

    def generate_raport(self, day):
        """
        Returs income of given day.
        :param day: day to generate raport
        :type day: any

        :return: income of the day
        :rtype: int
        """
        reservations = read_from_file(self.path_to_reservation)
        prices = read_from_file(self.path_to_prices)

        day = validate_day(day)
        weekday = day.strftime("%A")

        if isinstance(day, date) or isinstance(day, date):
            day = day.strftime('%d-%m-%Y')

        if day not in reservations:
            return 0

        income = 0
        for hour in reservations[day]:
            privates = len(reservations[day][hour]['private'])
            schools = len(reservations[day][hour]['school'])
            price_private = prices[weekday][hour]['private']
            price_school = prices[weekday][hour]['school']
            income += privates * price_private + schools * price_school
        return income

    def check_if_open(self, hours):
        """
        Returs infromation abour baths open in hours.
        :param hours: hours to check if baths is open
        :type hours: any

        :return: information about baths open in hours
        :rtype: bool
        """
        if isinstance(hours, int):
            hours = [hours]
        if not all(hour in self.work_hours for hour in hours):
            raise BathClosedError('Baths is closed for at least 1h in this time!')
        return True
