import arcade


class GameOverView(arcade.View):

    def __init__(self):
        super().__init__()
        self.background_color = (16, 23, 16)

    def on_draw(self):
        self.clear()

        width = self.window.width
        height = self.window.height

        # Game title
        arcade.draw_text(
            "S N A K E",
            width / 2, height * 0.85,
            arcade.color.WHITE,
            font_size=24,
            anchor_x="center"
        )

        # Game over title
        arcade.draw_text(
            "GAME OVER",
            width / 2, height * 0.68,
            arcade.color.RED,
            font_size=60,
            bold=True,
            anchor_x="center"
        )

        # Winner text
        arcade.draw_text(
            "PLAYER 1 WINS!",
            width / 2, height * 0.55,
            arcade.color.WHITE,
            font_size=32,
            bold=True,
            anchor_x="center"
        )

        # Subtitle
        arcade.draw_text(
            "Last snake standing.",
            width / 2, height * 0.48,
            arcade.color.GRAY,
            font_size=18,
            anchor_x="center"
        )

        # Button dimensions
        button_width = 300
        button_height = 65
        button_x = width / 2 - button_width / 2

        # Play Again button
        arcade.draw_lbwh_rectangle_filled(
            button_x,
            height * 0.30,
            button_width,
            button_height,
            (128, 223, 101)
        )

        arcade.draw_text(
            "PLAY AGAIN",
            width / 2,
            height * 0.30 + button_height / 2,
            arcade.color.BLACK,
            font_size=22,
            bold=True,
            anchor_x="center",
            anchor_y="center"
        )

        # Main Menu button
        arcade.draw_lbwh_rectangle_outline(
            button_x,
            height * 0.16,
            button_width,
            button_height,
            (128, 223, 101),
            border_width=3
        )

        arcade.draw_text(
            "MAIN MENU",
            width / 2,
            height * 0.16 + button_height / 2,
            (128, 223, 101),
            font_size=22,
            bold=True,
            anchor_x="center",
            anchor_y="center"
        )