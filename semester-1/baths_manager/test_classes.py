from classes import Client, Baths, Reservation
from classes import NameError, EmailError, ClientTypeError, BathClosedError
from classes import PathError, InvalidTupleError, NonPositiveLanesError, ReserveSchoolError
from classes import InvalidWorkTimeError, InvalidDate, HourError, JsonError
from classes import read_from_file, validate_day
import pytest
import json
from datetime import datetime, date, timedelta
from random import randint
from main import create_new_json_file


def remove_entries_with_luke_and_sp(data):
    """
    Removes test values from test json file.
    :param data: data from test file
    :type data: any
    """
    for hour, hours in data.items():
        for hour, categories in hours.items():
            for category, entries in categories.items():
                categories[category] = [entry for entry in entries if "luke" not in entry and "sp" not in entry]
    with open('test_reservation.json', 'w') as file:
        json.dump(data, file, indent=4)


remove_entries_with_luke_and_sp(read_from_file('test_reservation.json'))


# Test for create_new_json function
def test_create_new_json_file_exist(tmp_path):
    path = tmp_path / 'bahts.json'
    assert create_new_json_file(path) == None


def test_create_new_json_file_not_exist(tmp_path):
    path = tmp_path / 'doesnt_exist.json'
    create_new_json_file(path)
    data = read_from_file(path)
    assert data == {}


# Test for read_reservation_from_file function #
def test_read_from_file_reservation():
    data = read_from_file('test_reservation.json')
    assert data["25-12-3024"]["8"]["private"] == ["ala", "przyklad1", "przyklad2"]


def test_validate_date_invalid_date():
    with pytest.raises(InvalidDate):
        validate_day('sdasdas')


# Tests for Client class #
def test_create_client_private():
    client = Client('Luke', 'ss@sdas', 'private')
    assert client.name == 'Luke'
    assert client.email == 'ss@sdas'
    assert client.client_type == 'private'


def test_create_client_schoold():
    client = Client('Luke', 'ss@sdas', 'school')
    assert client.name == 'Luke'
    assert client.email == 'ss@sdas'
    assert client.client_type == 'school'


def test_create_client_no_name():
    with pytest.raises(NameError):
        Client('', 'ss@sdas', 'private')


def test_create_client_no_email():
    with pytest.raises(EmailError):
        Client('Luke', '', 'private')


def test_create_client_no_client_type():
    with pytest.raises(ClientTypeError):
        Client('Luke', 'sss@s', '')


def test_create_client_invalid_client_type():
    with pytest.raises(ClientTypeError):
        Client('Luke', 'sss@s', 'das')


def test_client_str():
    client = Client('Luke', 'ss@sdas', 'private')
    assert str(client) == 'Luke, ss@sdas'


# Tests for Baths class #
def test_baths_create():
    baths = Baths('Swp', (8, 16), 'price_list.json', 'test_reservation.json', 5)
    assert baths.name == 'Swp'
    assert baths.work_hours == [8, 9, 10, 11, 12, 13, 14, 15]
    assert baths.path_to_prices == 'price_list.json'
    assert baths.path_to_reservation == 'test_reservation.json'
    assert baths.lanes == 5


def test_baths_create_night_shifts():
    baths = Baths('Swp', (22, 4), 'price_list.json', 'test_reservation.json', 5)
    assert baths.name == 'Swp'
    assert baths.work_hours == [22, 23, 0, 1, 2, 3]
    assert baths.path_to_prices == 'price_list.json'
    assert baths.path_to_reservation == 'test_reservation.json'
    assert baths.lanes == 5


def test_baths_str():
    baths = Baths('Swp', (8, 12), 'price_list.json', 'test_reservation.json', 5)
    assert str(baths) == 'Baths: Swp, open at 8, close at 12, lanes: 5; reservation file: test_reservation.json'


def test_baths_create_no_name():
    with pytest.raises(NameError):
        Baths('', (22, 4), 'price_list.json', 'test_reservation.json', 5)


def test_baths_len():
    baths = Baths('Swp', (8, 12), 'price_list.json', 'test_reservation.json', 5)
    assert len(baths) == len('Baths: Swp, open at 8, close at 12, lanes: 5; reservation file: test_reservation.json')


def test_baths_create_nonpositive_lanes():
    with pytest.raises(NonPositiveLanesError):
        Baths('dsa', (22, 4), 'price_list.json', 'test_reservation.json', 0)


def test_baths_create_no_path_to_price_list():
    with pytest.raises(PathError):
        Baths('sad', (22, 4), '', 'test_reservation.json', 5)


def test_baths_create_no_path_to_reservation():
    with pytest.raises(PathError):
        Baths('sad', (22, 4), 'price_list.json', '', 5)


def test_baths_create_no_tuple():
    with pytest.raises(InvalidTupleError):
        Baths('Swp', {22, 4}, 'price_list.json', 'test_reservation.json', 5)


def test_baths_create_too_long_tuple():
    with pytest.raises(InvalidTupleError):
        Baths('Swp', (22, 4, 0), 'price_list.json', 'test_reservation.json', 5)


def test_baths_create_over_24h():
    with pytest.raises(InvalidWorkTimeError):
        Baths('Swp', (22, 44), 'price_list.json', 'test_reservation.json', 5)


def test_baths_create_negative_open():
    with pytest.raises(InvalidWorkTimeError):
        Baths('Swp', (-1, 10), 'price_list.json', 'test_reservation.json', 5)


def test_baths_create_no_json_prices():
    with pytest.raises(JsonError):
        Baths('Swp', (1, 10), 'price_list.txt', 'test_reservation.json', 5)


def test_baths_create_no_json_resevation():
    with pytest.raises(JsonError):
        Baths('Swp', (1, 10), 'price_list.json', 'test_reservation.txt', 5)


def test_baths_genereta_raport():
    baths = Baths('Swp', (8, 16), 'price_list.json', 'test_reservation.json', 5)
    day = "25-12-3024"  # Saturday
    income = baths.generate_raport(day)
    assert income == 495


def test_baths_genereta_raport_no_day_in_history():
    baths = Baths('Swp', (8, 16), 'price_list.json', 'test_reservation.json', 5)
    day = "25-12-3324"  # Saturday
    income = baths.generate_raport(day)
    assert income == 0


def test_baths_genereta_raport_invaliddate():
    baths = Baths('Swp', (8, 16), 'price_list.json', 'test_reservation.json', 5)
    day = "25-1s2-3024"  # Saturday
    with pytest.raises(InvalidDate):
        baths.generate_raport(day)


def test_bath_make_reservation_check_if_open_close_open():
    baths = Baths('Swp', (8, 16), 'price_list.json', 'test_reservation.json', 5)
    assert baths.check_if_open(8) is True


def test_bath_make_reservation_check_if_open_close():
    baths = Baths('Swp', (8, 16), 'price_list.json', 'test_reservation.json', 5)
    with pytest.raises(BathClosedError):
        baths.check_if_open(16)


# Tests for Reservation class #
def test_reservation_create_normal_date():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [6, 7], "25-12-3024")
    assert reservation.client == luke
    assert reservation.lanes == 5
    assert reservation.hours == ['6', '7']
    assert reservation.path == 'test_reservation.json'
    assert reservation.day == datetime.strptime("25-12-3024", "%d-%m-%Y").date()


def test_reservation_create_no_client():
    luke = ('Luke', 'sda@s', 'private')
    with pytest.raises(ClientTypeError):
        Reservation(luke, 5, 'test_reservation.json', [6, 7], "25-12-3024")


def test_reservation_create_invalid_date():
    luke = Client('Luke', 'sda@s', 'private')
    with pytest.raises(InvalidDate):
        Reservation(luke, 5, 'test_reservation.json', [6, 7], "24-122024")


def test_reservation_create_day_in_past():
    luke = Client('Luke', 'sda@s', 'private')
    with pytest.raises(InvalidDate):
        Reservation(luke, 5, 'test_reservation.json', [6, 7], "24-12-2020")


def test_reservation_create_negative_hour():
    luke = Client('Luke', 'sda@s', 'private')
    with pytest.raises(HourError):
        Reservation(luke, 5, 'test_reservation.json', [6, -7], "25-12-3024")


# This test doest't work at midnight
def test_reservation_create_today_our_in_past():
    luke = Client('Luke', 'sda@s', 'private')
    with pytest.raises(HourError):
        Reservation(luke, 5, 'test_reservation.json', [1, 2], date.today())


def test_reservation_go_to_next_hour():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [6, 7], "25-12-3024")
    reservation.go_to_next_hour()
    assert reservation.hours == ['7', '8']


def test_reservation_go_to_next_day():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [6, 7], "25-12-3024")
    reservation.go_to_next_day()
    day = validate_day("25-12-3024") + timedelta(days=1)
    assert reservation.day == day


def test_reservation_set_hour():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [6, 7], "25-12-3024")
    reservation.set_hour(15, 0)
    assert reservation.hours == ['15', '7']


def test_reservation_str():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [6, 7], "25-12-3024")
    assert str(reservation) == 'Resevation on 25-12-3024 at 6, 7 hours as Luke, sda@s'


def test_reservation_get_info_about_hours():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [8, 16], "25-12-3024")
    lanes, tickets = reservation.get_info_about_hours()
    assert lanes['8'] == 4
    assert lanes['16'] == 5
    assert tickets['8'] == 17
    assert tickets['16'] == 25


def test_reservation_get_info_about_hours_no_list():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', 8, "25-12-3024")
    lanes, tickets = reservation.get_info_about_hours()
    assert lanes['8'] == 4
    assert tickets['8'] == 17


def test_reservation_check_conditions_private_True():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [8, 9], "25-12-3024")
    assert reservation.check_reserv_condidionts()[0] is True
    assert reservation.check_reserv_condidionts()[1] == []


def test_reservation_check_conditions_private_False():
    luke = Client('Luke', 'sda@s', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [8, 9, 10], "25-12-3024")
    lanes, tickets = reservation.get_info_about_hours()
    assert lanes['10'] == 4
    assert tickets['10'] == 0
    assert reservation.check_reserv_condidionts()[0] is False
    assert reservation.check_reserv_condidionts()[1] == ['10']


def test_reservation_check_conditions_school_True():
    sp1 = Client('SP1', 'sda@s', 'school')
    reservation = Reservation(sp1, 5, 'test_reservation.json', 14, "25-12-3024")
    assert reservation.check_reserv_condidionts()[0] is True
    assert reservation.check_reserv_condidionts()[1] == []


def test_reservation_check_conditions_school_False():
    sp1 = Client('SP4', 'sda@s', 'school')
    reservation = Reservation(sp1, 5, 'test_reservation.json', [8, 14, 15], "25-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    assert reservation.check_reserv_condidionts()[1] == ['8']


def test_reservation_check_conditions_school_False_too_many_privates():
    sp1 = Client('SP4', 'sda@s', 'school')
    reservation = Reservation(sp1, 5, 'test_reservation.json', [10], "28-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    assert reservation.check_reserv_condidionts()[1] == ['10']


def test_reservation_check_conditions_school_not_support_schools_one_lane():
    sp1 = Client('SP4', 'sda@s', 'school')
    reservation = Reservation(sp1, 1, 'test_reservation.json', [8, 14, 15], "25-12-3024")
    with pytest.raises(ReserveSchoolError):
        reservation.check_reserv_condidionts()


def test_reservation_check_conditions_school_not_support_schools_two_lane():
    sp1 = Client('SP4', 'sda@s', 'school')
    reservation = Reservation(sp1, 2, 'test_reservation.json', [8, 14, 15], "25-12-3024")
    with pytest.raises(ReserveSchoolError):
        reservation.check_reserv_condidionts()


def test_reservation_make_reservation_private_correct():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')

    reservation = Reservation(luke, 5, 'test_reservation.json', 8, "26-12-3024")
    assert reservation.check_reserv_condidionts()[0] is True
    assert reservation.make_reservation([8, 9, 10, 11, 12, 13, 14, 15]) == 'Reservation completed!'
    data = read_from_file('test_reservation.json')
    assert f'{luke.name}, luke@o2.pl' in data["26-12-3024"]['8'][luke.client_type]


def test_reservation_make_reservation_succed_one():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', 8, "26-12-3024")
    assert reservation.check_reserv_condidionts()[0] is True

    assert reservation.make_reservation([8, 9, 10, 11, 12, 13, 14, 15]) == 'Reservation completed!'
    data = read_from_file('test_reservation.json')
    assert f'{luke.name}, luke@o2.pl' in data["26-12-3024"]['8'][luke.client_type]


def test_reservation_make_reservation_succed_list():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 5, 'test_reservation.json', [8, 9, 10, 11], "26-12-3024")
    assert reservation.check_reserv_condidionts()[0] is True

    assert reservation.make_reservation([8, 9, 10, 11, 12, 13, 14, 15]) == 'Reservation completed!'
    data = read_from_file('test_reservation.json')
    assert f'{luke.name}, luke@o2.pl' in data["26-12-3024"]['8'][luke.client_type]
    assert f'{luke.name}, luke@o2.pl' in data["26-12-3024"]['9'][luke.client_type]
    assert f'{luke.name}, luke@o2.pl' in data["26-12-3024"]['10'][luke.client_type]
    assert f'{luke.name}, luke@o2.pl' in data["26-12-3024"]['11'][luke.client_type]


def test_reservation_make_reservation_succed_list_school():
    a = str(randint(0, 1000))
    sp = Client('sp'+a, 'sp@o2.pl', 'school')
    reservation = Reservation(sp, 5, 'test_reservation.json', [8, 9, 10, 11], "26-12-3024")
    assert reservation.check_reserv_condidionts()[0] is True

    assert reservation.make_reservation([8, 9, 10, 11, 12, 13, 14, 15]) == 'Reservation completed!'
    data = read_from_file('test_reservation.json')
    assert f'{sp.name}, sp@o2.pl' in data["26-12-3024"]['8'][sp.client_type]
    assert f'{sp.name}, sp@o2.pl' in data["26-12-3024"]['9'][sp.client_type]
    assert f'{sp.name}, sp@o2.pl' in data["26-12-3024"]['10'][sp.client_type]
    assert f'{sp.name}, sp@o2.pl' in data["26-12-3024"]['11'][sp.client_type]


def test_reservation_make_reservation_failed():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 1, 'test_reservation.json', 8, "28-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    assert reservation.make_reservation([8, 9, 10, 11, 12, 13, 14, 15]) == f'Resevation on 29-12-3024 at 8 hours as {str(luke)}'


def test_reservation_search_term_single_hour():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 1, 'test_reservation.json', 8, "27-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    term = reservation.seach_term([8, 9, 10, 11, 12, 13, 14, 15])
    assert term == f'Resevation on 27-12-3024 at 11 hours as {str(luke)}'


def test_reservation_search_term_many_hours_in_one_day():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 1, 'test_reservation.json', [8, 9, 10], "27-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    term = reservation.seach_term([8, 9, 10, 11, 12, 13, 14, 15])
    assert term == f'Resevation on 27-12-3024 at 11, 12, 13 hours as {str(luke)}'


def test_reservation_search_term_many_hours_in_one_day_with_gap():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 1, 'test_reservation.json', [8, 9, 11], "27-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    term = reservation.seach_term([8, 9, 10, 11, 12, 13, 14, 15])
    assert term == f'Resevation on 27-12-3024 at 11, 12, 14 hours as {str(luke)}'


def test_reservation_search_term_one_hours_in_next_day():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 1, 'test_reservation.json', 9, "28-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    term = reservation.seach_term([8, 9, 10, 11, 12, 13, 14, 15])
    assert term == f'Resevation on 29-12-3024 at 8 hours as {str(luke)}'


def test_reservation_search_term_many_hours_in_next_day():
    a = str(randint(0, 1000))
    luke = Client('luke'+a, 'luke@o2.pl', 'private')
    reservation = Reservation(luke, 1, 'test_reservation.json', [9, 14], "28-12-3024")
    assert reservation.check_reserv_condidionts()[0] is False
    term = reservation.seach_term([8, 9, 10, 11, 12, 13, 14, 15])
    assert term == f'Resevation on 29-12-3024 at 8, 13 hours as {str(luke)}'
