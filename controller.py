from model import get_zodiac

class ZodiacController:
    def __init__(self, view):
        self.view = view

    def show_zodiac(self):
        day, month, year = self.view.get_inputs()
        try:
            day = int(day)
            month = int(month)
            year = int(year)
            sign = get_zodiac(day, month)
            if not sign:
                self.view.show_error("Invalid date!")
                return
            self.view.show_image(sign)
        except Exception:
            self.view.show_error("Please enter valid numbers!")

