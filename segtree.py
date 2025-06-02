from manim import * 
from manim.mobject.text.text_mobject import remove_invisible_chars 
config.disable_caching=True
class SegTreeVisualization(Scene):
    def construct(self):
        self.intro()
        self.showarr()
        self.display_functions()

        updates = [
            [7, 3, 0.8], 
            [8, 9, 0.7], 
            [2, 99, 0.5], 
            [4, 11, 0.3], 
            [1, 5, 0.3], 
            [3, 6, 0.3], 
            [5, 0, 0.3], 
            [0, 1, 0.2]
        ]
        queries = [
            [0, 11, 0.9],
            [5, 11, 0.6],
            [1, 6, 0.4],
            [3, 5, 1],
        ]
        
        wait_time = 1.5

        upd_i = 0
        query_i = 0

        upd = [True, False, True, True, False, True, True, False, True, True, True, False]
        for i in range(len(updates) + len(queries)):
            if upd[i]:
                a, b, c = updates[upd_i]
                self.updsegtree(a, b, c)
                upd_i += 1
            else:
                a, b, c = queries[query_i]
                self.query(a, b, c)
                query_i += 1
        self.wait(1)
        self.clean_up()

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
            label.v = value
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
            self.play(FadeIn(element, run_time=0.15), FadeIn(idx_label, run_time=0.15))
        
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
        letn = Tex(r"Let $n =$ size of the segment tree.", font_size=40)
        let_n = Tex(r"The following functions are all $\mathcal{O}(\log{}n)$.", font_size=40)
        # line2_part1 = Text("Then", font_size=28)
        # update_call = Text("update()", font_size=28, color=WHITE, slant = ITALIC, font="Arial Bold")
        # line2_part2 = Text("and", font_size=28)
        # query_call = Text("query()", font_size=28, color=WHITE, slant= ITALIC, font="Arial Bold")
        # line2_part3 = Text("run in", font_size=28)l
        # log_complexity = Text("O(log n)", font_size=30, color=WHITE, slant = ITALIC, font="Arial Bold")


        # line2 = VGroup(line2_part1, update_call, line2_part2, query_call, line2_part3, log_complexity).arrange(RIGHT, buff=0.3)
        self.top_text = VGroup(letn, let_n).arrange(DOWN, buff=0.5)
        self.top_text.shift(UP*0.5)
        self.play(Write(letn, reverse=True, remover=False), Write(let_n, reverse=False))
        under_line = Underline(let_n, color=BLUE)
        self.play(Create(under_line), run_time=0.5)
        self.wait(3)
        self.play(ReplacementTransform(VGroup(self.top_text, under_line), function_group))
        # time_complexity = Tex(r"$O(\log{}n)$", font_size=40)
        # self.play(time_complexity.animate.to_edge(UP))
        

        # self.play(self.top_text.animate.to_edge(UP))
        # self.line = Line(start=LEFT, end=RIGHT, buff=2)
        # self.play(Create(self.line))
        # self.wait(0.5)

    def updsegtree(self, ind, val, mult=1):
        call_str = f"update({ind}, {val})"
        t2c = {str(ind): BLUE, str(val): RED}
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
        underline_val = Underline(VGroup(*call[comma+1:right_paren-1]), color=RED)
        self.play(Create(underline_val), run_time=0.4*mult)
        self.wait(0.5*mult)

        cell = self.array_group[ind]
        highlight = SurroundingRectangle(cell, buff=0.05, color=RED)
        self.play(Create(highlight), run_time=0.4*mult)
        self.wait(0.5*mult)

        square, label = cell
        new_label = Text(str(val), font_size=24).move_to(label.get_center())
        self.play(Transform(label, new_label), run_time=0.5*mult)
        label.v = val
        self.wait(0.5*mult)

        self.play(
            Uncreate(underline_idx),
            Uncreate(underline_val),
            Uncreate(circle),
            Uncreate(highlight),
            FadeOut(call),
            run_time=0.75*mult
        )

    def query(self, left, right, mult=1):
        # print("HI!!!!!")
        call_str = f"query({left},{right})"

        t2c = {str(left): BLUE, str(right): BLUE}
        query = Text(call_str, font_size=28, t2c=t2c)

        query.next_to(self.query_func, DOWN, buff=0.2)
        self.add(query)
        self.wait(0.5 * mult)

        self.play(query.animate.scale(2).move_to(ORIGIN + UP*0.75))
        self.wait(1 * mult)
        
        comma = call_str.index(",")
        left_paren = call_str.index("(")
        right_paren = call_str.index(")")
   
        underline_left = Underline(VGroup(*query[left_paren+1:comma]), color=BLUE)
        underline_right = Underline(VGroup(*query[comma+1:right_paren]), color=BLUE)

        self.play(Create(underline_left, run_time=0.4*mult),
                  Create(underline_right, run_time=0.4*mult)
        )
        self.wait(0.5*mult)

        left_label = self.index_group[left]
        right_label = self.index_group[right]
        self.play(Circumscribe(left_label, buff=0.05, color=BLUE, shape=Circle, run_time=1*mult),
                  Circumscribe(right_label, buff=0.05, color=BLUE, shape=Circle, run_time=1*mult)
        )
        self.wait(0.5*mult)

        highlights = []
        for i in range(left, right+1):
            element = self.array_group[i][0]
            animate = element.copy()
            animate.set_fill(GRAY, opacity=0.25)
            animate.set_stroke(GRAY,width=3)
            highlights.append(animate)
            self.play(DrawBorderThenFill(animate), run_time=0.2)

        self.wait(1*mult)

        self.play(ShrinkToCenter(VGroup(query, underline_left, underline_right)))
        # sum_expr = Tex("0", font_size=48).move_to(ORIGIN)
        # self.play(FadeIn(sum_expr))
        # current_sum = 0

        # for i in range(left, right + 1):
        #     value = self.array_group[i][1].v
        #     copy = self.array_group[i][1].copy()
        #     self.play(copy.animate.move_to(UP * 1), run_time=0.4)

        #     new_sum = current_sum + value
        #     new_expr = Tex(f"{current_sum} + {value} = {new_sum}", font_size=48).move_to(ORIGIN)
        #     self.play(Transform(sum_expr, new_expr), run_time=0.6)
        #     current_sum = new_sum

        involved_values = [self.array_group[i][1].v for i in range(left, right + 1)]
        
        sum_parts = [str(involved_values[0])]
        sum_expr = Tex(sum_parts[0], font_size=48)
        sum_expr.move_to(ORIGIN + UP*0.75)
        self.play(DrawBorderThenFill(sum_expr), run_time=0.5*mult)
        self.wait(0.5*mult)

        for i in range(1, len(involved_values)):
            sum_parts.append(f" + {involved_values[i]}")

            new_sum_str = "".join(sum_parts)
            new_expr = MathTex(new_sum_str, font_size=48)
            new_expr.move_to(ORIGIN + UP*0.75)
            
            self.play(Transform(sum_expr, new_expr), run_time=0.5*mult)
            
        total = sum(involved_values)
        result_expr = MathTex("=", str(total), font_size=48)
        result_expr.next_to(sum_expr, RIGHT, buff=0.25)
        self.play(Write(result_expr), run_time=2)
        self.play(VGroup(sum_expr, result_expr).animate.shift(LEFT * VGroup(sum_expr, result_expr).get_center()[0]), run_time=0.3)
        self.wait(1*mult)
        finalres = Tex(call_str, " = ", str(total), font_size=80)
        finalres.shift(UP*0.75)
        self.play(ReplacementTransform(VGroup(sum_expr, result_expr), finalres), run_time = 1*mult)
        self.wait(0.5*mult)

        for shaded in reversed(highlights):
            self.play(FadeOut(shaded, run_time = 0.2))

        self.play(FadeOut(finalres))

    def clean_up(self):
        group = VGroup(self.array_group, self.index_group, self.update_func, self.query_func)
        self.play(FadeOut(group), group.animate.shift(DOWN*10))
        self.wait(0.5)

class myLabeledDot(VGroup):
    def __init__(self, label="0", radius=0.2, dotcolor=BLACK, labelcolor=WHITE, **kwargs):
        super().__init__(**kwargs)
        if isinstance(label, str):
            self.label = MathTex(label, color=labelcolor)
        else:
            self.label = label

        self.dot = Dot(radius=radius, color=dotcolor, stroke_color=WHITE, stroke_width=2)
        self.label.move_to(self.dot.get_center())

        self.add(self.dot, self.label)

    def set_text(self, new_text, font_size=20):
        self.label = MathTex(str(new_text), font_size=font_size, color=self.label.get_color())
        self.label.move_to(self.dot.get_center())
        self.submobjects[1] = self.label

    def get_text(self):
        return self.label.get_tex_string()

    def set_dot_color(self, color):
        self.dot.set_color(color); return self

    def set_label_color(self, color):
        self.label.set_color(color); return self

    def set_radius(self, radius):
        self.dot.set_radius(radius); self.label.move_to(self.dot.get_center()); return self
    def get_tex_string(self):
        if hasattr(self.label, "get_tex_string"):
            return self.label.get_tex_string()
        elif hasattr(self.label, "get_tex"):
            return self.label.get_tex()
        else:
            return str(self.label)
        
class RealTree(Scene):
    def construct(self):
        text_string1 = """
        The Segment Tree isn't actually an N sized array as
        shown earlier. Instead, it can be visualized as a 
        binary tree, with each node representing an interval 
        on the underlying array. 
        """
        text = Tex(
            text_string1,
            tex_environment="minipage}{20em}"
        )  

        text_string2 = """
        We can store this tree in an array of size 2 * N. Notice that 
        the children of a node are indexed at 2 * Node and 2 * Node + 1. This
        will be especially important in our implementation. 
        """ 

        text_string3 = r"""
        Each node represents the sum of a specific range in the array.
        This also means it's equal to the sum of its two children:
        tree[node] = tree[node * 2] + tree[node * 2 + 1].
        """
        
        text2 = Tex(
            text_string2,
            tex_environment="minipage}{20em}"
        )   

        text3 = Tex(
            text_string3,
            tex_environment="minipage}{20em}"
        )
        
        self.create_normal_array()
        self.create_tree_array()
        self.create_code(text, text2)
        # self.highlight_level(text2, text_string2)
        self.explain_tree(text2, text3, text_string3)
        self.update(0, 5, text3)

    def explain_tree(self, text2, text3, text_string3):
        self.wait(1)
        text3.scale_to_fit_width(self.max_width-0.05)
        text3.next_to(self.update_code, DOWN, aligned_edge=LEFT, buff=0.2)
        self.play(FadeOut(text2))
        self.play(Write(text3))

        self.wait(2)

        index_string = "".join(text_string3.split())
        a = index_string.index("tree[node]")
        b = index_string.index("=tree") + 1
        c = index_string.index("tree[node*2]")
        d = index_string.index("].") + 2
        # print(index_string)
        indices = index_labels(text3[0]).set_color(RED)
        for i in indices:
            i.rotate(32 * DEGREES).shift(0.2*UP   ).scale(0.5)
        # self.add(indices)
        underline_equation = self.under(text3, [
            [97,108], [108, 136]
        ])
        # print("maxw", self.max_width)
        self.wait(1)
        for x in underline_equation:
            self.play(Uncreate(x))

    def under(self, text, intervals):
        print(intervals)
        vgroup = VGroup()
        for a, b in intervals:
            print(text[0][a:b])
            vgroup.add(Underline(text[0][a:b], color=BLUE, buff=0.01))
        vgroup.set_z_index(-2)
        for u in vgroup:
            self.play(Create(u))
        return vgroup
    def update(self, i, k, prevtext):
        display_text = MathTex(f"\\text{{update}}({i}, {k})", font_size=50)
        display_text.next_to(self.update_code, DOWN, buff=0.3)
        self.play(ReplacementTransform(prevtext, display_text))
        self.wait(2.5)

        cell = self.array_group[i]
        highlight = SurroundingRectangle(cell, buff=0.05, color=RED)
        self.play(Create(highlight), run_time=0.4)
        self.wait(0.5)

        _, label = cell
        new_label = Tex(str(k)).scale(0.8).scale(0.7).move_to(label.get_center())
        self.play(Transform(label, new_label), run_time=0.5)
        label.v = k

        self.wait(0.5)
        leaf_index = i + 8 - 1
        new_leaf = myLabeledDot(str(k)).move_to(self.graph.vertices[leaf_index])
        self.play(Transform(self.graph.vertices[leaf_index], new_leaf))
        self.wait(0.5)

        v = leaf_index
        while v > 0:
            parent = (v - 1) // 2
            left = 2 * parent + 1
            right = 2 * parent + 2
            try:
                left_val = int(self.graph.vertices[left].label.get_tex_string())
                right_val = int(self.graph.vertices[right].label.get_tex_string())
            except:
                left_val = right_val = 0  
            print("vals", left_val, right_val, parent)
            parent_val = left_val + right_val
            dot = self.graph.vertices[parent]
            self.play(dot.animate.set_text(parent_val, font_size=20))
            self.wait(0.3)

            v = parent
        self.play(FadeOut(highlight))
    def query(self, l, r):
        #
        x=1

    def highlight_level(self, text2, text_string2, opacity=0.7, duration=0.7):
        underline_before_tree = self.under(text2, [
            [37, 75],
            [75, 95]
        ])    
        self.wait(1)
        LEVEL_COLORS = [RED, GREEN, BLUE, PURPLE]
        n = 8
        vertices = list(range(2 * n - 1))
        levels = []
        i = 0
        width = 1
        while i < len(vertices):
            levels.append(vertices[i:i+width])
            i += width
            width *= 2

        orig_dot_colors = [self.graph.vertices[i][0].get_fill_color() for i in range(len(self.graph.vertices))]
        orig_dot_opacities = [self.graph.vertices[i][0].get_fill_opacity() for i in range(len(self.graph.vertices))]
        orig_sq_colors = [self.tree_array_group[i][0].get_fill_color() for i in range(len(self.tree_array_group))]
        orig_sq_opacities = [self.tree_array_group[i][0].get_fill_opacity() for i in range(len(self.tree_array_group))]

        for level_num, nodes in enumerate(levels):
            color = LEVEL_COLORS[level_num % len(LEVEL_COLORS)]
            dot_anims = [self.graph.vertices[node][0].animate.set_fill(color=color, opacity=opacity) for node in nodes]
            array_anims = [self.tree_array_group[node][0].animate.set_fill(color=color, opacity=opacity) for node in nodes]
            self.play(*dot_anims, *array_anims, run_time=duration)
            self.wait(0.2)

        self.wait(1)  
        dot_restores = [self.graph.vertices[i][0].animate.set_fill(color=orig_dot_colors[i], opacity=orig_dot_opacities[i])
                        for i in range(len(self.graph.vertices))]
        array_restores = [self.tree_array_group[i][0].animate.set_fill(color=orig_sq_colors[i], opacity=orig_sq_opacities[i])
                        for i in range(len(self.tree_array_group))]
        self.play(*dot_restores, *array_restores, run_time=0.8)
        self.wait(1)
        for x in underline_before_tree:
            self.play(Uncreate(x))
            
        self.play(Circumscribe(text2, shape=Rectangle, buff=0.2, color=WHITE))
        self.wait(1)
    def tree_navigation(self):
        LEVEL_COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        n = 8   
        vertices = list(range(2 * n - 1))
        i = 0
        width = 1
        levels = []
        while i < len(vertices):
            levels.append(vertices[i:i+width])
            i += width
            width *= 2

        for level_num, nodes in enumerate(levels):
            color = LEVEL_COLORS[level_num % len(LEVEL_COLORS)]
            for node in nodes:
                l, r = self.segment_map[node]
                dot = self.graph.vertices[node][0]
                original_color = dot.get_fill_color()
                original_opacity = dot.get_fill_opacity()
                self.play(dot.animate.set_fill(color=color, opacity=0.7), run_time=0.5)
                
                original_colors = []
                original_opacities = []
                anims = []
                for i in range(l, r + 1):
                    square = self.array_group[i][0]
                    original_colors.append(square.get_fill_color())
                    original_opacities.append(square.get_fill_opacity())
                    anims.append(square.animate.set_fill(color=color, opacity=0.7))
                self.play(*anims, run_time=0.5)
                self.wait(0.2)
                anims = []
                for i in range(l, r + 1):
                    square = self.array_group[i][0]
                    anims.append(square.animate.set_fill(color=original_colors[i - l], opacity=original_opacities[i - l]))
                self.play(*anims, run_time=0.3)
                self.play(dot.animate.set_fill(color=original_color, opacity=original_opacity), run_time=0.3)
                self.wait(0.1)



    def underline_text(self, underlines):
        for x in underlines:
            self.play(Create(x))

    def create_code(self, text, text2):
        update_code_text = """
        function update(index, value, node, seg_left, seg_right)
            if seg_left == seg_right 
                tree[node] = value
                return

            mid = (seg_left + seg_right) / 2

            if index <= mid then
                update(index, value, 2 * node, seg_left, mid)
            else
                update(index, value, 2 * node + 1, mid + 1, seg_right)

            tree[node] = tree[2 * node] + tree[2 * node + 1]"""
        
        query_code_text = """
        function query(left, right, node, seg_left, seg_right)
            if seg_right < left or seg_left > right then
                return 0

            if seg_left >= left and seg_right <= right then
                return tree[node]

            mid = (seg_left + seg_right) / 2

            sum_left = query(left, right, 2 * node, seg_left, mid)
            sum_right = query(left, right, 2 * node + 1, mid + 1, seg_right)

            return sum_left + sum_right"""

        """
        ['abap', 'algol', 'algol_nu', 'arduino', 'autumn', 'bw', 'borland', 'coffee', 'colorful', 'default', 'dracula', 'emacs', 'friendly_grayscale', 'friendly', 'fruity', 'github-dark', 'gruvbox-dark', 'gruvbox-light', 'igor', 'inkpot', 'lightbulb', 'lilypond', 'lovelace', 'manni', 'material', 'monokai', 'murphy', 'native', 'nord-darker', 
        'nord', 'one-dark', 'paraiso-dark', 'paraiso-light', 'pastie', 'perldoc', 'rainbow_dash', 'rrt', 
        'sas', 'solarized-dark', 'solarized-light', 'staroffice', 'stata-dark', 'stata-light', 'tango', 'trac', 'vim', 'vs', 'xcode', 'zenburn']
        """
        self.update_code = Code(
            code_string=update_code_text, 
            background="rectangle",
            formatter_style="friendly",
            language="Python",
            paragraph_config={"line_spacing": 1}
        )

        self.query_code = Code(
            code_string=query_code_text,
            background="rectangle",
            formatter_style="friendly",
            language="Python",
            paragraph_config={"line_spacing": 1},

        )
        
        self.update_code.scale(0.35)
        self.query_code.scale(0.4)

        self.max_width = max(self.update_code.width, self.query_code.width)
        self.update_code.scale_to_fit_width(self.max_width)
        self.query_code.scale_to_fit_width(self.max_width)
        

        self.query_code.to_corner(UL, buff=0.2)
        self.update_code.next_to(self.query_code, DOWN, aligned_edge=RIGHT, buff=0.3)

        self.add(self.query_code)
        self.add(self.update_code)

        # self.wait(0.5)

        left_wall = self.query_code.get_right()[0] 
        right_wall = config.frame_x_radius 
        # left_wall += right_wall / 2

        mid_x = (left_wall + right_wall) / 2
        mid_y = self.query_code.get_bottom()[1] + self.update_code.get_top()[1]
        mid_y /= 2

        # self.manim_print(left_wall)
        # self.manim_print(right_wall)

        self.array_group.move_to(np.array([mid_x, mid_y, 0]))
        self.index_group.next_to(self.array_group, DOWN, buff=0.2)
        self.add(VGroup(self.array_group, self.index_group))

        # self.wait(0.5)

        # # text_string2 = "Instead, it can be visualized as a binary tree, \nwith each node representing an intervalon the underlying array. """
     
        text.scale_to_fit_width(self.max_width - 0.05)
        text.next_to(self.update_code, DOWN, aligned_edge=LEFT, buff=0.2)
        self.add(text)

        self.play(FadeOut(self.index_group))
        original_center = self.array_group.get_center()
        self.play(self.array_group.animate.scale(0.7))
        self.play(self.array_group.animate.arrange(buff=0.4).move_to(original_center))

        self.segment_map = {}
        self.recurmap()

        def highlight_text(rectangles):
            for v in rectangles:
                hw = v.width
                v.stretch_to_fit_width(1e-3, about_point=v.get_left())
                self.play(v.animate.stretch_to_fit_width(hw, about_point=v.get_left()))


        # highlight_before_tree = VGroup(
        #     BackgroundRectangle(text[0][55:73], color=BLUE, buff=0.05), 
        #     BackgroundRectangle(text[0][73:94], color=BLUE, buff=0.05), 
        # ).set_z_index(-2)
        # highlight_text(highlight_before_tree)
        # self.build_graph()
        # self.wait(1)
        # self.play(AnimationGroup(
        #     *[(Uncreate(rect)) for rect in highlight_before_tree],
        #     lag_ratio=0.1
        # ))

        # highlight_after_tree = VGroup(
        #     BackgroundRectangle(text[0][95:111], color=BLUE, buff=0.05), 
        #     BackgroundRectangle(text[0][111:], color=BLUE, buff=0.05),   
        # ).set_z_index(-2)
        # highlight_text(highlight_after_tree)
        # # self.traverse_and_highlight(0)

        # self.play(AnimationGroup(
        #     *[Uncreate(rect) for rect in highlight_after_tree],
        #     lag_ratio=0.1
        # ))

        underline_before_tree = VGroup(
            Underline(text[0][55:73], color=BLUE, buff=0.05),
            Underline(text[0][73:94], color=BLUE, buff=0.05)
        ).set_z_index(-2)

        self.underline_text(underline_before_tree)
        self.build_graph()
        self.wait(0.5)
        self.play(AnimationGroup(
            *[Uncreate(u) for u in underline_before_tree],
            lag_ratio = 0.1
        ))

        underline_after_tree = VGroup(
            Underline(text[0][95:111], color=BLUE, buff=0.05),
            Underline(text[0][111:], color=BLUE, buff=0.05)
        ).set_z_index(-2)

        self.underline_text(underline_after_tree)
        self.wait(2)
        self.wait(0.5)
        self.play(AnimationGroup(
            *[Uncreate(u) for u in underline_after_tree],
            lag_ratio = 0.1
        ))

        self.play(FadeOut(text))

        VGroup(self.tree_array_group).move_to(
            self.graph.get_bottom() + DOWN * 0.8
        )

        self.tree_index_group.next_to(self.tree_array_group, direction=DOWN, buff=0.2)

        # y = VGroup(self.tree_array_group, self.tree_index_group).get_y()
        # z = VGroup(self.tree_array_group, self.tree_index_group).get_z()
        # VGroup(self.tree_array_group, self.tree_index_group).move_to(
        #     [self.array_group.get_x(), y, z]
        # )
        # self.add(self.tree_array_group, self.tree_index_group)
    
        text2.scale_to_fit_width(self.max_width - 0.05)
        text2.next_to(self.update_code, DOWN, aligned_edge=LEFT, buff=0.2)
        self.play(FadeIn(text2))
        self.wait(0.5)

        underline = Underline(text2[0][0:35], color=BLUE, buff=0.05)
        self.play(Create(underline))
        self.wait(1)

        # for ind, index in enumerate(self.graph_index_group):
        #     self.play(FadeIn(self.tree_array_group[ind]), run_time=0.1)
        #     self.wait(max(0.05, 0.2 - (ind/12))) 
        #     self.play(Circumscribe(index, shape=Circle, color=WHITE, run_time=max(0.1, 0.5 - ind/20)))
        #     temp = index.copy()
        #     self.play(ReplacementTransform(temp, self.tree_index_group[ind]), run_Time=max(0.1, 0.5 - ind/12))
        self.add(self.tree_array_group, self.tree_index_group)
        
        self.play(Uncreate(underline))
        self.wait(0.5)
            
        #I think we can end this method here. It's gone far too long anyways. 
    def recurmap(self, node=0, l=0, r=7):
        self.segment_map[node] = (l, r)
        if l == r:
            return
        mid = (l + r) // 2
        self.recurmap(2*node+2, l, mid)
        self.recurmap(2*node+1, mid+1, r)    

    def highlight(self, l, r, node, color=BLUE, opacity=0.4, duration=0.3):
        node_group = self.graph.vertices[node]         
        dot = node_group[0] 
        original_color = dot.get_fill_color()
        original_opacity = dot.get_fill_opacity()
        self.play(dot.animate.set_fill(color=color, opacity=opacity), run_time=duration)
        
        original_colors = []
        original_opacities = []
        anims = []
        for i in range(l, r + 1):
            square= self.array_group[i][0] 
            original_colors.append(square.get_fill_color())
            original_opacities.append(square.get_fill_opacity())
            anims.append(square.animate.set_fill(color=color, opacity=opacity))
        self.play(*anims, run_time=duration)
        self.wait(0.3)
        anims = []
        for i in range(l, r + 1):
            square, label = self.array_group[i]
            anims.append(square.animate.set_fill(color=original_colors[i - l], opacity=original_opacities[i - l]))
        self.play(*anims, run_time= duration / 2)    
        
        self.play(dot.animate.set_fill(color=original_color, opacity=original_opacity), run_time=duration)   
    # def traverse_and_highlight(self, node=0):
    #     if node not in self.segment_map:
    #         return
    #     l, r = self.segment_map[node]
    #     # self.highlight_tree_node(node)
    #     self.highlight(l, r, node)
    #     if l != r:
    #         self.wait(0.3)
    #         self.traverse_and_highlight(2 * node + 1)
    #         self.traverse_and_highlight(2 * node + 2)

    def build_graph(self):
        self.array_group_copy = self.array_group.copy()
        self.play(self.array_group.animate.shift(UP*2.3))
        n = 8
        self.vertices = list(range(2 * n - 1))
        self.edges = []
        for i in range(n - 1):
            left = 2 * i + 1
            right = 2 * i + 2
            self.edges.append((left, i))
            self.edges.append((right, i))

        self.graph = Graph(
            vertices=self.vertices,
            edges=self.edges,
            layout="tree",
            layout_config={"root_vertex": 0},
            layout_scale=(3.5,2), 
            labels={v: MathTex("0", font_size=20) for v in self.vertices},
            vertex_config={
                "stroke_width": 2,
                "stroke_color": WHITE,
                "radius": 0.2,
                "color": BLACK,
                "fill_opacity": 1,
            },
            vertex_type=myLabeledDot
        )
        self.array_group_copy.set_opacity(0)
        self.graph.move_to(self.array_group_copy.get_bottom() + DOWN * 0.5)

        self.play(self.array_group_copy.animate.shift(UP*2))
        self.wait(0.5)

        levels = []
        i = 0
        width = 1
        while i < len(self.vertices):
            levels.insert(0, self.vertices[i:i+width])
            i += width
            width *= 2

        for i, level in enumerate(levels):
            # self.play(*[FadeIn(graph.vertices[v], run_time=0.1) for v in level])
            for ind, v in enumerate(reversed(level)):
                if i == 0:
                    # self.play(ReplacementTransform(self.array_group_copy[ind], self.graph.vertices[v]), run_time=0.05)
                    self.play(ReplacementTransform(self.array_group_copy[ind], self.graph.vertices[v]), run_time=0.2)
                else:
                    self.play(Create(self.graph.vertices[v]), run_time=0.2)
                    # self.play(Create(self.graph.vertices[v]), run_time=0.05)
                # self.play(Create(self.graph.vertices[v] if i != 0 else ReplacementTransform(self.array_group[i], self.graph.vertices[v]), run_time=0.2))
                # self.play(Create(self.graph.vertices[v]), run_time=0.2)
            self.wait(0.2)

            edge_anims = []
            for v in level:
                parent = (v - 1) // 2 if v != 0 else None
                if parent is not None:
                    edge = (parent, v) if (parent, v) in self.graph.edges else (v, parent)
                    if edge in self.graph.edges:
                        # edge_anims.append(Create(self.graph.edges[edge], run_time=0.05))
                        edge_anims.append(Create(self.graph.edges[edge]))
            if edge_anims:
                # self.play(*edge_anims, run_time=0.05)
                self.play(*edge_anims, run_time=0.3)
                self.wait(0.2)
    
        self.graph_index_group = []
        for idx, v in enumerate(self.vertices):
            graph_index = MathTex(str(idx+1), font_size=18, color=BLUE)
            graph_index.next_to(self.graph.vertices[v], DOWN if idx > 6 else UP, buff=0.13)
            self.graph_index_group.append(graph_index)
        self.play(*[FadeIn(label) for label in self.graph_index_group], run_time=0.3)
        # self.play(*[FadeIn(label) for label in self.graph_index_group], run_time=0.05)

        # self.wait(1)
    def create_normal_array(self):
        self.real_array_values = [0] * 8
        elements = []
        indexes = []
        for idx, value in enumerate(self.real_array_values):
            square = Square(side_length=0.8)
            label = Tex(str(value)).scale(0.8).move_to(square.get_center())
            label.v = value
            element = VGroup(square, label)
            index = Tex(str(idx)).scale(0.6).set_color(WHITE)
            elements.append(element)
            indexes.append(index)
        array_group = VGroup(*elements).arrange(buff=0)
        index_group = VGroup(*indexes)
        for idx_label, element in zip(index_group, array_group):
            idx_label.next_to(element, DOWN, buff=0.2)
        full_group = VGroup(array_group, index_group).move_to(ORIGIN)
        # text = Tex("Array: ")
        # text.next_to(array_group, LEFT, buff=0.5)
        # full_group = VGroup(text, full_group)
        # self.play(FadeIn(full_group))
        full_group.next_to(DOWN * 3)
        # full_group.save_state()
        # text = Tex("Array").move_to(ORIGIN)
        # self.play(AddTextLetterByLetter(text, run_time=0.5))
        # self.wait(1)
        # self.play(Transform(text, full_group))
        # self.wait(2)
        # self.play(Restore(full_group))
        self.array_group = array_group
        self.index_group = index_group
        self.wait(1)

    def create_tree_array(self):
        self.real_tree_values = [0] * 15
        elements = []
        indexes = []
        for i, value in enumerate(self.real_tree_values):
            idx = i + 1
            square = Square(side_length=0.5)
            label = Tex(str(value)).scale(0.5).move_to(square.get_center())
            label.v = value
            element = VGroup(square, label)
            index = Tex(str(idx), font_size=17).set_color(BLUE)
            elements.append(element)
            indexes.append(index)
        array_group = VGroup(*elements).arrange(buff=0)
        index_group = VGroup(*indexes)
        for idx_label, element in zip(index_group, array_group):
            idx_label.next_to(element, DOWN, buff=0.2)
        full_group = VGroup(array_group, index_group).move_to(ORIGIN)
        self.tree_array_group = array_group
        self.tree_index_group = index_group

    def manim_print(self, x, time=0.5):
        text_to_print = Text(str(x))
        self.add(text_to_print)
        self.wait(time)
        self.play(FadeOut(text_to_print))
