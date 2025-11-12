from view import ZodiacView
from controller import ZodiacController

if __name__ == "__main__":
    view = ZodiacView(None)
    controller = ZodiacController(view)
    view.controller = controller
    view.button.config(command=view.controller.show_zodiac)
    view.run()

