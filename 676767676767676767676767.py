class Room:
    def __init__(self, id, room_number, price, is_available):
        self.id = id
        self.room_number = room_number
        self.prise = price
        self.is_available = is_available

class StandartRoom(Room):
    def __init__ (self, self_id, room_number,prise,is_available, capasity):
        super().__init__(self_id, room_number, prise, is_available)
        self.capasity = capasity

class LuxuryRoom(Room):
    def __init__(self, self_id, room_number,prise,is_available, amenities):
        super().__init__(self_id, room_number, prise, is_available)
        self_amenities = amenities


room1 = StandartRoom(room_id=1, room_number=23, price=1200, capasity=2)
room2 = LuxuryRoom(room_id=2, room_number=24, price=3200, amenities= ["Minibar", "kitchen"])

class Guest:
    def __init__(self, id, name, phone):
        self_id = id
        self_name = name
        self_phone = phone

class Hotel:
    def __init__(self):
        self.rooms = []
        self.guests = []

    def add_room(self, room):
        self.rooms.append(room)

    def register_guest(self, guest):
        self.guests.append(guest)

    def book_room(self, room_number):
        for room in self.rooms:
            if room.room_number == room_number:
                if room.is_available:
                    room.is_available = False
                    print("Номер заброньовано")
                else:
                    print("Номер вже зайнятий")

            def release_room(self, room_number):
                for room in self.rooms:
                    if room.room_number == room_number:
                        room.is_available = True
                        print("Номер звільнено")

            def available_rooms(self):
                for room in self.rooms:
                    if room.is_available:
                        print(room.room_number)

            def calculate_cost(self, room_number, days):
                for room in self.rooms:
                    if room.room_number == room_number:
                        return room.price * days

hotel = Hotel()

