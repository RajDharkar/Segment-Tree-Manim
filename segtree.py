from manim import *

class SegTreeVisualization(Scene):
    def construct(self):
        self.intro()
        self.showarr()
        self.display_functions()

    def intro(self):
        beginning_intro = Text("Sum Query Segment Tree", font_size=64)
        self.play(AddTextLetterByLetter(beginning_intro))
        self.wait(0.5)

        usage = Text("Usage")
        underline = Underline(usage)

        self.usage_group = VGroup(usage, underline)

        self.play(ReplacementTransform(beginning_intro, usage))
        self.play(Create(underline)) 
        self.play(self.usage_group.animate.scale(0.8).to_edge(UP))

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
            self.play(FadeIn(element, run_time=0.3), FadeIn(idx_label, run_time=0.3))
        
        self.play(full_group.animate.shift(DOWN * 2.5))
        self.play(FadeOut(self.usage_group))

    def display_functions(self):
        update_func = Text("update(index, value)", font_size=36)
        # query_func = Text("query(left, right)", font_size=36)

        # update_func.set_color(YELLOW)
        # query_func.set_color(GREEN)

        # function_group = VGroup(update_func, query_func).arrange(RIGHT, buff=2)
        # function_group.to_edge(UP)

        # self.update_func = update_func
        # self.query_func = query_func

        # self.play(FadeIn(function_group))
