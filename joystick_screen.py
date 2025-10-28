from kivy.animation import Animation
from kivy.uix.screenmanager import Screen
from kivy.core.window import Window
from kivy.clock import Clock

from pidev.kivy.ImageButton import ImageButton
from pidev.Joystick import Joystick

import pygame

try:
    joy = Joystick(0, False)
except pygame.error as e:
    print("No joystick connected, please connect and try again.")


class JoystickScreen(Screen):
    def on_enter(self):
        Clock.schedule_interval(self.joy_update, 0.05)
        print("Call to on_enter from JoystickScreen")

    def on_leave(self):
        Clock.unschedule(self.joy_update)
        print("Call to on_leave from JoystickScreen")

    def joy_update(self, dt=None):
        x = joy.get_axis("x")
        y = joy.get_axis("y")
        self.ids.x.text = "x: " + str(x)
        self.ids.y.text = "y: " + str(y)
        self.ids.joystick_button.pos_hint = {'x':x, 'y':-y}
        self.update_buttons_clicked()

    def update_buttons_clicked(self):
        buttons_pressed = ""
        for i in range(0, 10):
            if joy.get_button_state(i):
                if len(buttons_pressed) == 0:
                    buttons_pressed = str(i)
                else:
                    buttons_pressed = buttons_pressed + ", " + str(i)

        if buttons_pressed == "":
            self.ids.pressed.text = "No Buttons Pressed"
        else:
            self.ids.pressed.text = buttons_pressed

    def switch_screen_main(self):
        # TODO: Animate the ImageButton before switching back to main screen
        anim = (Animation(size=(100, 100), duration=0.3) + Animation(size=(120, 120), duration=0.1)
                + Animation(size=(100, 100), duration=0.3) + Animation(size=(120, 120), duration=0.1))
        anim.start(self.ids.joystick_button)
        Clock.schedule_once(self.real_switch_screen_main, 0.8)


    def real_switch_screen_main(self, dt = None):
        self.manager.current = 'main'



if __name__ == "__joystick__":
    # Makes the window auto full screen
    Config.set('graphics', 'fullscreen', 'auto')
    Config.set('graphics', 'window_state', 'minimized')
    Config.write()
    MotorButtonsGUI().run()
