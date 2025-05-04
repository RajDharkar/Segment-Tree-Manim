from manim import *
class SquareToCircle(Scene):
    def construct(self):
        transformvsreplacementtransform(self)

    def transformvsreplacementtransform(self):
        a = Circle()
        b = Square()
        c = Triangle()

        self.play(Transform(a, b))
        self.play(Transform(a, c))

    def usinganimate(self):
        circle = Circle()
        square = Square()

        self.play(Create(square))
        self.play(square.animate.rotate(PI / 4))
        self.play(Transform(square, circle))
        self.play(square.animate.shift(0.5 * UP))
        # self.play(square.animate.flip)
        self.play(square.animate.set_fill(BLUE, opacity=0.5))
        self.play(FadeOut(square))

    def rotatevsanimate(self):
        left_square = Square(2, color=BLUE, fill_opacity=0.5)
        right_square = Square(2, color=GREEN, fill_opacity=0.5)

        left_square.shift(2*LEFT)
        right_square.shift(2*RIGHT)

        self.play(
            left_square.animate.rotate(PI), Rotate(right_square, PI), run_time=2
        )
        self.wait()