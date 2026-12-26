def ask_number(question):
    while True:
        answer = input(question)
        try:
            number = float(answer)
            if number >= 0:
                return number
            print('The number cannot be negative')
        except ValueError:
            print('please type a number e.g 1, 12, 20')

def flight_time():
    batt_capacity = ask_number('What is the Capacity of your current battery? in mAh ')
    average_current_draw = ask_number('What is your average current draw in amps? ')
    reserve = ask_number('What battery reserve would you like to keep as a percentage? ')

    if reserve > 100:
        print('Reserve cannot be greater than 100%')
        return

    if average_current_draw == 0:
        print('Current draw must be more than 0')
        return

    amp_hours = batt_capacity / 1000
    usable_amp_hours = amp_hours * (1 - reserve / 100)
    minutes = usable_amp_hours / average_current_draw * 60

    print(f'Estimated flight time: {minutes:.1f} minutes')

flight_time()