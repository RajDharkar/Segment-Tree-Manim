from manim import *
from manim_physics import *

class SegTreeVisualization(SpaceScene):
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
        query_func = Text("query(left, right)", font_size=36)

        update_func.set_color(PURE_RED)
        query_func.set_color(PURE_RED)

        function_group = VGroup(update_func, query_func).arrange(RIGHT, buff=2)
        function_group.to_edge(UP)

        self.update_func = update_func
        self.query_func = query_func

        self.play(Write(function_group))

        idx = 5
        val = 7

        self.play(self.update_func.animate.set_fill(PURE_GREEN, 0.5), run_time = 0.2)
        self.play(self.update_func.animate.set_fill(PURE_RED, 0.5), run_time = 0.2)

        finish = Line(start=LEFT*5, end=RIGHT*5).shift(DOWN * 2)
        self.add(finish)
        self.make_static_body(finish)

        actual_update = Text(f"update({idx}, {val})").set_color(PURE_GREEN)
        actual_update.move_to(self.update_func.get_bottom() + DOWN * 0.5) #shift??

        self.add(actual_update)
        self.make_rigid_body(actual_update)

        def check_collision():
            update_pos = actual_update.get_center()
            finish_pos = finish.get_center()

            distance = abs(update_pos[1] - finish_pos[1])

            threshold = 0.1

            if distance < threshold:
                ripple = Circle(radius=0.1, color=BLUE).move_to(finish_pos)
                self.add(ripple)
                self.play(ripple.animate.scale(3).fade(1), run_time=0.5)
                self.remove(ripple)
                return True
            return False
        self.wait_until(check_collision, max_time=5)
        