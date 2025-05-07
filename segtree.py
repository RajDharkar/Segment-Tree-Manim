from manim import *

class SegTreeVisualization(Scene):
    #note to self - center update better
    def construct(self):
        self.intro()
        self.showarr()
        self.display_functions()

        updates = [[7, 7, 0.8], [8, 9, 0.7], [2, 99, 0.5], [4, 11, 0.3], [1, 5, 0.3], [3, 6, 0.3], [5, 0, 0.3], [0, 1, 0.2]]
        wait_time = 1.5

        for [a, b, c] in updates:
            self.updsegtree(a, b, c)
            self.wait(wait_time)
            wait_time /= 2

        # self.play(Uncreate(self.line))

    def intro(self):
        beginning_intro = Text("Sum Query Segment Tree", font_size=48)
        self.play(AddTextLetterByLetter(beginning_intro))
        self.wait(0.5)

        usage = Text("Usage", font_size=36)
        underline = Underline(usage)
        self.usage_group = VGroup(usage, underline)

        self.play(ReplacementTransform(beginning_intro, usage))
        self.play(Create(underline)) 
        self.play(self.usage_group.animate.scale(0.8).to_edge(UP))
        self.wait(0.5)

    def showarr(self):
        array_values = [4, 8, 15, 16, 23, 42, 6, 0, 10, 40, 13, 12] 
        elements = []
        indexes = []

        for idx, value in enumerate(array_values):
            square = Square(side_length=1)
            label = Tex(str(value)).scale(0.7).move_to(square.get_center())
            element = VGroup(square, label)
            elements.append(element)
            index = Tex(str(idx)).scale(0.5).set_color(BLUE)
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
        self.wait(0.5)

        self.array_group = array_group
        self.index_group = index_group

    def display_functions(self):
        self.update_func = Tex("update(index, value)", font_size=40).set_color(WHITE)
        self.query_func = Tex("query(left, right)", font_size=40).set_color(WHITE)
        function_group = VGroup(self.update_func, self.query_func).arrange(RIGHT, buff=3.5)
        function_group.center()
        function_group.to_edge(UP)
        # self.play(Write(function_group))
        letn = Tex(r"Let n be the size of the segment tree", font_size=40)
        let_n = Tex(r"The following functions are all $O(\log{}n).$", font_size=40)
        # line2_part1 = Text("Then", font_size=28)
        # update_call = Text("update()", font_size=28, color=WHITE, slant = ITALIC, font="Arial Bold")
        # line2_part2 = Text("and", font_size=28)
        # query_call = Text("query()", font_size=28, color=WHITE, slant= ITALIC, font="Arial Bold")
        # line2_part3 = Text("run in", font_size=28)
        # log_complexity = Text("O(log n)", font_size=30, color=WHITE, slant = ITALIC, font="Arial Bold")


        # line2 = VGroup(line2_part1, update_call, line2_part2, query_call, line2_part3, log_complexity).arrange(RIGHT, buff=0.3)
        self.top_text = VGroup(letn).arrange(DOWN, buff=0.5)
        self.top_text.to_edge(ORIGIN)
        self.top_text.shift(UP*0.5)
        let_n.next_to(self.top_text, DOWN*0.5)
        self.play(Write(self.top_text, reverse=True, run_time = 1, remover=False), Write(self.top_text, reverse=False, run_time = 1))
        self.wait(4)
        self.play(FocusOn(VGroup(letn, let_n), run_time=0.5))
        self.play(ReplacementTransform(VGroup(letn, let_n), function_group))
        # time_complexity = Tex(r"$O(\log{}n)$", font_size=40)
        # self.play(time_complexity.animate.to_edge(UP))
        

        # self.play(self.top_text.animate.to_edge(UP))
        # self.line = Line(start=LEFT, end=RIGHT, buff=2)
        # self.play(Create(self.line))
        # self.wait(0.5)

    def updsegtree(self, ind, val, mult):
        call_str = f"update({ind}, {val})"
        t2c = {str(ind): BLUE, str(val): PURE_GREEN}
        call = Text(call_str, font_size=28, t2c=t2c)
        
        call.next_to(self.update_func, DOWN, buff=0.2)
        self.add(call)
        self.wait(0.5*mult)

        self.play(call.animate.scale(2).move_to(ORIGIN))
        self.wait(1*mult)

        comma = call_str.index(",")
        left_paren = call_str.index("(")
        right_paren = call_str.index(")")
        # idx_part = call[left_paren+1:comma]
   
        underline_idx = Underline(VGroup(*call[left_paren+1:comma]), color=BLUE)
        # self.play(Create(underline))
        # self.wait()

        self.play(Create(underline_idx), run_time=0.4*mult)
        self.wait(0.5*mult)

        index_label = self.index_group[ind]
        circle = Circle(radius=0.2, color=BLUE).move_to(index_label)
        self.play(Create(circle), run_time=0.4*mult)
        self.wait(0.5*mult)

        # val_part = call[comma+1:right_paren]
        underline_val = Underline(VGroup(*call[comma+1:right_paren-1]), color=PURE_GREEN)
        self.play(Create(underline_val), run_time=0.4*mult)
        self.wait(0.5*mult)

        cell = self.array_group[ind]
        highlight = SurroundingRectangle(cell, buff=0.05, color=PURE_GREEN)
        self.play(Create(highlight), run_time=0.4*mult)
        self.wait(0.5*mult)

        square, label = cell
        new_label = Text(str(val), font_size=24).move_to(label.get_center())
        self.play(Transform(label, new_label), run_time=0.5*mult)
        self.wait(0.5*mult)

        self.play(
            Uncreate(underline_idx),
            Uncreate(underline_val),
            Uncreate(circle),
            Uncreate(highlight),
            FadeOut(call),
            run_time=0.75*mult
        )

    def query(self, ind, val, mult):
        print("HI!!!!!")


