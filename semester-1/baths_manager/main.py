from classes import Baths, Reservation, Client
from classes import InvalidWorkTimeError, NonPositiveLanesError, JsonError, ReserveSchoolError
from classes import InvalidDate, ClientTypeError, BathClosedError, HourError
from classes import read_from_file, validate_day
from datetime import date
from curses.textpad import Textbox
import curses
import json


PATH_BATHS = 'baths.json'


def create_new_json_file(path: str):
    """
    Creates a json file.
    Returns None if file exist.
    :param path: path to file is created
    :type path: str
    """
    try:
        read_from_file(path)
        return None
    except FileNotFoundError:
        with open(path, "w") as json_file:
            json.dump({}, json_file, indent=4)


def add_baths_to_json(baths: Baths):
    """
    Adds given baths to file.
    :param baths: baths which is added
    :type baths: Baths
    """
    data = read_from_file(PATH_BATHS)

    name = baths.name
    work_hours = baths.work_hours
    path_price = baths.path_to_prices
    path_reservation = baths.path_to_reservation
    lanes = baths.lanes

    with open('baths.json', 'w') as file:
        baths_data = {
            'name': name,
            'work_hours': work_hours,
            'path_to_prices': path_price,
            'path_to_reservation': path_reservation,
            'lanes': lanes
        }
        if baths_data in data:
            return None
        data.append(baths_data)
        json.dump(data, file, indent=4)


def convert_hours_to_int(screen: curses.window, hours) -> list:
    """
    Converting hours from string to int.
    :param screen: screen to show text
    :type screen: curses.window
    :param hours: hourses to change to list of int
    :type hourses: any
    """
    converted_hours = False
    while converted_hours is False:
        try:
            hours = [int(hour) for hour in hours]
            converted_hours = True
        except ValueError:
            print_error(screen, 'Hours have to be ints seperated by ","')
            hours = get_list_of_str_hours(screen)
            curses.curs_set(0)
    return hours


def get_correct_day(screen: curses.window) -> date:
    """
    Return day as a object of Date class:
    :param screen: screen to show text
    :type screen: curses.window
    :return: validated day
    :rtype: Date
    """
    day = get_artribute(screen, 'day', str)
    curses.curs_set(0)
    while not isinstance(day, date):
        try:
            day = validate_day(day)
        except InvalidDate as e:
            screen.clear()
            print_error(screen, e)
            day = get_artribute(screen, 'day', str)
            curses.curs_set(0)
    return day


def get_list_of_str_hours(screen: curses.window) -> list:
    """
    Return list of hours in str type:
    :param screen: screen to show text
    :type screen: curses.window
    :return: list of hours in str type
    :rtype: list
    """
    hours = get_artribute(screen, 'hours to reserve', str)
    hours = hours.replace(" ", "")
    hours = hours.split(',')
    return hours


def print_error(screen: curses.window, error: str):
    """
    Prints error message:
    :param screen: screen to show text
    :type screen: curses.window
    :param error: error to show
    :type error: str
    """
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    RED_AND_BLACK = curses.color_pair(1)
    show(screen, 'ERROR!', -1, RED_AND_BLACK | curses.A_BOLD)
    show(screen, f'{error}', 0, RED_AND_BLACK)
    show(screen, '(Press any key to try again)', 1, curses.A_DIM)
    screen.getch()


def show(screen: curses.window, text: str, displace_y: int = 0, style: int = 0):
    """
    Prints text in the center of screen:
    :param screen: screen to show text
    :type screen: curses.window
    :param text: text to show
    :type text: str
    :param displace_y: displacement of y regarding to center of screen
    :type displace_y: int
    :param style: style and color of text
    :type style: int
    """
    x, y = center_str(screen, text)
    y = y + displace_y
    screen.addstr(y, x, text, style)
    screen.refresh()


def navigate(key: str, lenght: int, current_option: int):
    """
    Changes current option.
    Used for navigaton in menu.
    :param key: str of pressed key
    :type key: str
    :param lenght: lenght of menu to navigate
    :type lenght: int
    :param current_option: current option in menu
    :type current_option: int
    :return: current option
    :rtype: int
    """
    if key == "KEY_UP" and current_option > 0:
        current_option -= 1
    elif key == "KEY_DOWN" and current_option < lenght - 1:
        current_option += 1
    return current_option


def print_menu(screen: curses.window, menu_list: list, current_option: int, y_displacement: int = 0):
    """
    Prints menu in the center of screen:
    :param screen: screen to show menu
    :type screen: curses.window
    :param menu_list: list of texts in menu
    :type menu_list: list
    :param current_option: current option in menu
    :type current_option: int
    :param displacement_y: displacement of y regarding to center of screen
    :type displacement_y: int
    """
    for index, option in enumerate(menu_list):
        x, y = center_str(screen, option)
        y = y - len(menu_list) // 2 + index + y_displacement
        if index == current_option:
            screen.attron(curses.A_REVERSE)
            screen.addstr(y, x, str(option))
            screen.attroff(curses.A_REVERSE)
        else:
            screen.addstr(y, x, str(option))
    screen.refresh()


def center_str(screen: curses.window, text: str) -> tuple:
    """
    Retruns a coordinates of center of screen with text.
    :param screen: screen to show menu
    :type screen: curses.window
    :param text: text to center
    :type text: str
    :retrun: Coordinates of center of screen with text
    :rtype: tuple
    """
    height, width = screen.getmaxyx()
    x = width // 2 - len(text) // 2
    y = height // 2
    return x, y


def get_artribute(screen: curses.window, atribute_name: str, atr_type):
    """
    Retruns a atribute of given type.
    Checks if atribute is good type.
    :param screen: screen to show menu and textbox
    :type screen: curses.window
    :param atribute_name: name of atribute
    :type atribute_name: str
    :param atr_type: type of atribute
    :type atr_type: any
    :retrun: atribute
    :rtype: any
    """
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    RED_AND_BLACK = curses.color_pair(1)

    while True:
        screen.clear()
        screen.refresh()
        x, y = center_str(screen, f"Enter {atribute_name}:")
        show(screen, f"Enter {atribute_name}:", -1)

        curses.curs_set(1)

        write_place = curses.newwin(1, 24, y, x-3)
        box = Textbox(write_place)
        box.edit()
        atribute = box.gather().rstrip().replace('\n', '')

        if not atribute:
            show(screen, "This place cannot be empy! Try again (press key to continue)", 1, RED_AND_BLACK)
            screen.getch()
            continue

        if not isinstance(atribute, atr_type):
            try:
                atribute = atr_type(atribute)
                break
            except Exception:
                show(screen, f"'{atribute}' must be a {atr_type}! Try again (press key to continue)", 1, RED_AND_BLACK)
                screen.getch()
                continue
        break

    show(screen, "Success (press key to continue)", 1, curses.A_DIM)
    screen.getch()
    screen.refresh()
    screen.clear()
    screen.refresh()
    return atribute


def main(stdscr):
    """
    Main function.
    The whole program.
    """
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    RED_AND_BLACK = curses.color_pair(1)
    curses.init_pair(2, curses.COLOR_BLUE, curses.COLOR_BLACK)
    BLUE_AND_BLACK = curses.color_pair(2)
    curses.curs_set(0)
    current_option = 0

    swimming_pools = []
    height, width = stdscr.getmaxyx()
    selected_baths = None

    main_baths = Baths('GŁÓWNA', (8, 16), 'price_list.json', 'reservation.json', 5)
    swimming_pools.append(main_baths)

    while True:
        show(stdscr, 'YOUR SWIMMING POOL', 0, curses.A_BOLD | BLUE_AND_BLACK)
        show(stdscr, '(Press enter to continue)',  1, curses.A_DIM)

        stdscr.refresh()
        key = stdscr.getkey()

        if key == '\n':
            stdscr.clear()
            current_option = 0
            break

    while True:
        menu_list = ["Select your bath", "Use your baths", 'Exit']
        main_menu = curses.newwin(height, width, 0, 0)
        main_menu.keypad(True)
        main_menu.clear()

        print_menu(main_menu, menu_list, current_option)

        key = main_menu.getkey()
        current_option = navigate(key, len(menu_list), current_option)

        if key == '\n':
            if menu_list[current_option] == 'Exit':
                current_option = 0
                break

            elif menu_list[current_option] == 'Select your bath':
                main_menu.clear()
                main_menu.refresh()
                current_option = 0

                while True:
                    option_list = ['Create new baths', 'Load baths from file', 'Select baths', 'Back']
                    print_menu(main_menu, option_list, current_option)
                    key = main_menu.getkey()
                    current_option = navigate(key, len(option_list), current_option)

                    if key == '\n':
                        if option_list[current_option] == 'Back':
                            current_option = 0
                            break

                        elif option_list[current_option] == 'Create new baths':
                            name = get_artribute(main_menu, 'name', str)
                            open_time = get_artribute(main_menu, 'open time', int)
                            close_time = get_artribute(main_menu, 'close time', int)
                            work_time = open_time, close_time
                            path_to_prices = get_artribute(main_menu, 'path to prices file ', str)
                            path_to_reservation = get_artribute(main_menu, 'path to reservation file', str)
                            lanes = get_artribute(main_menu, 'lanes', int)
                            main_menu.clear()
                            main_menu.refresh()

                            baths = None
                            while not baths:
                                try:
                                    baths = Baths(name, work_time, path_to_prices, path_to_reservation, lanes)
                                    create_new_json_file(baths.path_to_reservation)
                                    create_new_json_file(baths.path_to_prices)
                                except InvalidWorkTimeError as e:
                                    print_error(main_menu, e)
                                    open_time = get_artribute(main_menu, 'Open time', int)
                                    close_time = get_artribute(main_menu, 'Close time', int)
                                    work_time = open_time, close_time
                                except NonPositiveLanesError as e:
                                    print_error(main_menu, e)
                                    lanes = get_artribute(main_menu, 'lanes', int)
                                except JsonError as e:
                                    print_error(main_menu, e)
                                    path_to_prices = get_artribute(main_menu, 'path to prices file ', str)
                                    path_to_reservation = get_artribute(main_menu, 'path to reservation file', str)
                            curses.curs_set(0)
                            add_baths_to_json(baths)
                            main_menu.clear()
                            show(main_menu, 'Created new baths and saved in file!')
                            show(main_menu, '(Press any key to continue)', 1, curses.A_DIM)
                            main_menu.getch()
                            main_menu.clear()

                        elif option_list[current_option] == 'Load baths from file':
                            data = read_from_file(PATH_BATHS)
                            if data == []:
                                main_menu.clear()
                                show(main_menu, 'No baths in file!')
                                show(main_menu, '(Press any key to continue)', 1, curses.A_DIM)
                                main_menu.getch()
                                main_menu.clear()

                            else:
                                for file_baths in data:
                                    name = file_baths['name']
                                    work_hours = file_baths['work_hours']
                                    work_hours = work_hours[0], work_hours[-1] + 1
                                    path_to_prices = file_baths['path_to_prices']
                                    path_to_reservation = file_baths['path_to_reservation']
                                    lanes = file_baths['lanes']
                                    baths = Baths(name, work_hours, path_to_prices, path_to_reservation, lanes)
                                    if str(baths) not in list(map(str, swimming_pools)):
                                        swimming_pools.append(baths)
                                main_menu.clear()
                                show(main_menu, 'Loaded with sucess!')
                                show(main_menu, '(Press any key to continue)', 1, curses.A_DIM)
                                main_menu.getch()
                                main_menu.clear()

                        elif option_list[current_option] == 'Select baths':
                            current_option = 0
                            while True:
                                main_menu.clear()
                                main_menu.refresh()
                                swimming_pools_options = swimming_pools + ['Back']
                                print_menu(main_menu, swimming_pools_options, current_option)
                                key = main_menu.getkey()
                                current_option = navigate(key, len(swimming_pools_options), current_option)

                                if key == '\n':
                                    if swimming_pools_options[current_option] == 'Back':
                                        main_menu.clear()
                                        main_menu.refresh()
                                        current_option = 0
                                        break
                                    for i in range(len(swimming_pools)):
                                        if swimming_pools_options[current_option] == swimming_pools[i]:
                                            selected_baths = swimming_pools[i]
                                            main_menu.clear()
                                            main_menu.refresh()
                                            show(main_menu, 'Selected with sucess!')
                                            show(main_menu, '(Press any key to continue)', 1, curses.A_DIM)
                                            main_menu.getch()
                                    main_menu.clear()
                                    current_option = 0
                                    break

            elif menu_list[current_option] == 'Use your baths':
                if selected_baths is None:
                    main_menu.clear()
                    show(main_menu, 'You have to select your baths first!', 0, RED_AND_BLACK)
                    show(main_menu, '(Press any key continue)', 1, curses.A_DIM)
                    main_menu.getch()
                else:
                    current_option = 0
                    while True:
                        usage_menu = ['Make reservation', 'Generate raport', 'Back']
                        main_menu.clear()
                        print_menu(main_menu, usage_menu, current_option)
                        main_menu.addstr(0, 0, f'Selected {str(selected_baths)}', curses.A_DIM)
                        main_menu.refresh()
                        key = main_menu.getkey()
                        current_option = navigate(key, len(usage_menu), current_option)
                        if key == '\n':
                            if usage_menu[current_option] == 'Back':
                                current_option = 0
                                break

                            elif usage_menu[current_option] == 'Generate raport':
                                day = get_correct_day(main_menu)
                                day = day.strftime('%d-%m-%Y')
                                income = selected_baths.generate_raport(day)
                                main_menu.clear()
                                show(main_menu, 'RAPORT', -1, curses.A_BOLD | BLUE_AND_BLACK)
                                show(main_menu, day, 0, BLUE_AND_BLACK)
                                show(main_menu, f'Baths income: {income}$', 1, curses.A_UNDERLINE)
                                show(main_menu, '(Press any key continue)', 2, curses.A_DIM)
                                main_menu.getch()

                            elif usage_menu[current_option] == 'Make reservation':
                                main_menu.clear()
                                show(main_menu, 'To make reservation you have to enter client data!')
                                main_menu.getch()
                                name = get_artribute(main_menu, 'name', str)
                                email = get_artribute(main_menu, 'email', str)
                                client_type = get_artribute(main_menu, 'client type', str)

                                client = None
                                while not client:
                                    try:
                                        client = Client(name, email, client_type)
                                    except ClientTypeError as e:
                                        print_error(main_menu, e)
                                        client_type = get_artribute(main_menu, 'client type', str)
                                main_menu.clear()
                                hours = get_list_of_str_hours(main_menu)
                                curses.curs_set(0)
                                hours = convert_hours_to_int(main_menu, hours)
                                day = get_correct_day(main_menu)
                                show(main_menu, 'Data collected.')
                                main_menu.getch()

                                reservation = None
                                while not reservation:
                                    try:
                                        hours = convert_hours_to_int(main_menu, hours)
                                        selected_baths.check_if_open(hours)
                                        reservation = Reservation(client, selected_baths.lanes, selected_baths.path_to_reservation, hours, day)
                                    except HourError as e:
                                        print_error(main_menu, e)
                                        hours = get_list_of_str_hours(main_menu)
                                        curses.curs_set(0)
                                    except InvalidDate as e:
                                        print_error(main_menu, e)
                                        day = get_correct_day(main_menu)
                                        curses.curs_set(0)
                                    except BathClosedError as e:
                                        main_menu.addstr(0, 0, f'Open at: {selected_baths.work_hours}', curses.A_DIM)
                                        print_error(main_menu, e)
                                        show(main_menu, 'You can press Esp quit', 2, curses.A_DIM)
                                        key = main_menu.getch()
                                        if key == 27:
                                            main_menu.clear()
                                            show(main_menu, 'Returning to main menu')
                                            main_menu.refresh()
                                            main_menu.getch()
                                            break
                                        hours = get_list_of_str_hours(main_menu)
                                        curses.curs_set(0)
                                if not reservation:
                                    break

                                try:
                                    reservation_info = reservation.make_reservation(selected_baths.work_hours)
                                except ReserveSchoolError as e:
                                    print_error(main_menu, e)
                                    break

                                if reservation_info == 'Reservation completed!':
                                    show(main_menu, reservation_info)
                                    show(main_menu, '(Press any key continue)', 1, curses.A_DIM)
                                    main_menu.getch()
                                else:
                                    while True:
                                        main_menu.clear()
                                        show(main_menu, 'Cannot reserve at this time.', -2)
                                        show(main_menu, 'The nearest possible reservation:', -1)
                                        show(main_menu, reservation_info, 0, curses.A_UNDERLINE)
                                        show(main_menu, '', 1)
                                        show(main_menu, 'Do you want reserve at the nearest reservation?', 2)
                                        yes_no_lsit = ['Yes', 'No']
                                        print_menu(main_menu, yes_no_lsit, current_option, 4)
                                        key = main_menu.getkey()
                                        current_option = navigate(key, len(yes_no_lsit), current_option)
                                        if key == '\n':
                                            if yes_no_lsit[current_option] == 'No':
                                                current_option = 0
                                                break
                                            elif yes_no_lsit[current_option] == 'Yes':
                                                reservation_info = reservation.make_reservation(selected_baths.work_hours)
                                                if reservation_info == 'Reservation completed!':
                                                    main_menu.clear()
                                                    show(main_menu, reservation_info)
                                                    show(main_menu, '(Press any key continue)', 1, curses.A_DIM)
                                                    main_menu.getch()
                                                    break
                                                else:
                                                    print_error(main_menu, 'ERROR')


if __name__ == "__main__":
    curses.wrapper(main)
