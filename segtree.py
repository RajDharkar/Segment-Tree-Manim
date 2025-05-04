from manim import *

class SegTreeVisualization(Scene):
    def construct(self):
        self.intro()
        self.showarr()

    def intro(self):
        beginning_intro = Text("Sum Querry Segment Tree", font_size=64)

        self.play(AddTextLetterByLetter(beginning_intro))
        self.wait(0.5)
        self.play(
            beginning_intro.animate.scale(0.8).to_edge(UP),
        )

        usage = Text("Usage")
        self.play(ReplacementTransform(beginning_intro, usage))
        Underline(usage)

    def showarr(self):
        array_values = [0, 0, 0, 0, 0, 0, 0, 0]
        elements = []
        indexes = []

        for idx, value in enumerate(array_values):
            square = Square(side_length=1)
            label = Text(str(value)).scale(0.6)
            label.move_to(square.get_center())
            element = VGroup(square, label)
            elements.append(element)
            index = Text(str(idx)).scale(0.5).set_color(BLUE)
            indexes.append(index)

        array_group = VGroup(*elements).arrange(buff=0)

        index_group = VGroup(*indexes)
        for idx_label, element in zip(index_group, array_group):
            idx_label.next_to(element, DOWN, buff=0.2)

        full_group = VGroup(array_group, index_group).move_to(ORIGIN)

        for element, idx_label in zip(array_group, index_group):
            self.play(FadeIn(element), FadeIn(idx_label))
            self.wait(0.05)

