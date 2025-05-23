from manim import *
class RealTree(Scene):
    def construct(self):
        self.create_normal_array()
        self.create_tree_array()
        self.create_code()
    def create_code(self):
        update_code_text = """
        function update(index, value, node, seg_left, seg_right)
            if seg_left == seg_right then
                tree[node] = value
                return

            mid = (seg_left + seg_right) / 2

            if index <= mid then
                update(index, value, 2 * node, 
                seg_left, mid)
            else
                update(index, value, 2 * node + 1, 
                mid + 1, seg_right)

            tree[node] = tree[2 * node] + tree[2 * node + 1]"""
        
        query_code_text = """
        function query(left, right, node, seg_left, seg_right)
            if seg_right < left or seg_left > right then
                return 0

            if seg_left >= left and seg_right <= right then
                return tree[node]

            mid = (seg_left + seg_right) / 2

            sum_left = query(left, right, 2 * node, 
            seg_left, mid)
            
            sum_right = query(left, right, 2 * node + 1, 
            mid + 1, seg_right)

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

        max_width = max(self.update_code.width, self.query_code.width) + 1
        self.update_code.stretch_to_fit_width(max_width)
        self.query_code.stretch_to_fit_width(max_width)
        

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

        self.wait(0.5)
        text_string1 = """
        The Segment Tree isn't actually an N sized array as
        shown earlier. Instead, it can be visualized as a 
        binary tree, with each node representing an interval 
        on the underlying array. 
        """

        # text_string2 = "Instead, it can be visualized as a binary tree, \nwith each node representing an intervalon the underlying array. """

        text = Paragraph(text_string1, font_size=20)
        text.stretch_to_fit_width(max_width)
        text.next_to(self.update_code, DOWN, buff=0.2)
        

        # newtext = Paragraph(text_string1, font_size=20)
        # newtext.stretch_to_fit_width(max_width)
        # newtext.next_to(self.update_code, DOWN, buff=0.3)

        self.add(text)

        self.play(FadeOut(self.index_group))

        original_center = self.array_group.get_center()
        self.play(
            self.array_group.animate.scale(0.7)
        )

        self.play(self.array_group.animate.arrange(buff=0.4).move_to(original_center))
        # self.play(
        #     LaggedStart(
        #         Transform(text, newtext),
        #         lag_ratio=1
        #     )
        # )
        self.build_graph()
        self.wait(1)
        
        self.segment_map = {}
        def recurmap(node=0, l=0, r=7):
            self.segment_map[node] = (l, r)
            if l == r:
                return
            mid = (l + r) // 2
            recurmap(2*node+2, l, mid)
            recurmap(2*node+1, mid+1, r)
        recurmap()
        
        self.traverse_and_highlight(0)

    def highlight(self, l, r, color=BLUE, opacity=0.4, duration=0.1):
        original_colors = []
        original_opacities = []
        anims = []

        for i in range(l, r + 1):
            square, label = self.array_group[i] 
            original_colors.append(square.get_fill_color())
            original_opacities.append(square.get_fill_opacity())
            anims.append(square.animate.set_fill(color=color, opacity=opacity))

        self.play(*anims, run_time=duration)
        self.wait(0.1)

        anims = []
        for i in range(l, r + 1):
            square, label = self.array_group[i]
            anims.append(square.animate.set_fill(color=original_colors[i - l], opacity=original_opacities[i - l]))

        self.play(*anims, run_time=0.05)

    def highlight_tree_node(self, node, color=BLUE, opacity=0.5, duration=0.2):
        vertex = self.graph.vertices[node] 
        square = vertex
        original_color = square.get_fill_color()
        original_opacity = square.get_fill_opacity()

        self.play(square.animate.set_fill(color=color, opacity=opacity), run_time=duration)
        self.wait(0.05)
        self.play(square.animate.set_fill(color=original_color, opacity=original_opacity), run_time=duration)

    def traverse_and_highlight(self, node=0):
        if node not in self.segment_map:
            return
        l, r = self.segment_map[node]
        self.highlight_tree_node(node)
        self.highlight(l, r)
        self.wait(0.2)
        if l != r:
            self.traverse_and_highlight(2 * node + 1)
            self.traverse_and_highlight(2 * node + 2)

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
            layout_scale=(3.5,1.8), 
            labels={v: MathTex("0", font_size=20) for v in self.vertices},
            vertex_config={
                "stroke_width": 2,
                "stroke_color": WHITE,
                "radius": 0.2,
                "color": BLACK,
                "fill_opacity": 1,
            }
        )
        self.array_group_copy.set_opacity(0)
        self.graph.move_to(self.array_group_copy.get_bottom() + DOWN * 0.23)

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
                    self.play(ReplacementTransform(self.array_group_copy[ind], self.graph.vertices[v]), run_time=0.05)
                    # self.play(ReplacementTransform(self.array_group_copy[ind], self.graph.vertices[v]), run_time=0.2)
                else:
                    # self.play(Create(self.graph.vertices[v]), run_time=0.2)
                    self.play(Create(self.graph.vertices[v]), run_time=0.05)
                # self.play(Create(self.graph.vertices[v] if i != 0 else ReplacementTransform(self.array_group[i], self.graph.vertices[v]), run_time=0.2))
                # self.play(Create(self.graph.vertices[v]), run_time=0.2)
            self.wait(0.2)

            edge_anims = []
            for v in level:
                parent = (v - 1) // 2 if v != 0 else None
                if parent is not None:
                    edge = (parent, v) if (parent, v) in self.graph.edges else (v, parent)
                    if edge in self.graph.edges:
                        edge_anims.append(Create(self.graph.edges[edge], run_time=0.05))
                        # edge_anims.append(Create(self.graph.edges[edge]))
            if edge_anims:
                self.play(*edge_anims, run_time=0.05)
                # self.play(*edge_anims, run_time=0.3)
                # self.wait(0.2)
    
        self.graph_index_group = []
        for idx, v in enumerate(self.vertices):
            graph_index = MathTex(str(idx), font_size=15, color=BLUE)
            graph_index.next_to(self.graph.vertices[v], DOWN if idx > 6 else UP, buff=0.1)
            self.graph_index_group.append(graph_index)
        # self.play(*[FadeIn(label) for label in self.graph_index_group], run_time=0.3)
        self.play(*[FadeIn(label) for label in self.graph_index_group], run_time=0.05)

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
        self.real_tree_values = [0] * 16
        elements = []
        indexes = []
        for idx, value in enumerate(self.real_tree_values):
            square = Square(side_length=0.5)
            label = Tex(str(value)).scale(0.5).move_to(square.get_center())
            label.v = value
            element = VGroup(square, label)
            index = Tex(str(idx)).scale(0.3).set_color(BLUE)
            elements.append(element)
            indexes.append(index)
        array_group = VGroup(*elements).arrange(buff=0)
        index_group = VGroup(*indexes)
        for idx_label, element in zip(index_group, array_group):
            idx_label.next_to(element, DOWN, buff=0.2)
        full_group = VGroup(array_group, index_group).move_to(ORIGIN)
        # for element, idx_label in zip(array_group, index_group):
        # #     self.play(FadeIn(element, run_time=0.15), FadeIn(idx_label, run_time=0.15))
        # text = Tex("Tree Data")
        # full_group.save_state()
        # self.play(Transform(full_group, text))
        # self.wait(2)
        # self.play(Restore(full_group))
        # # self.play(FadeIn(full_group))
        # self.play(full_group.animate.shift(UP * 3))
        # self.tree_array_group = array_group
        self.tree_index_group = index_group
        # self.wait(1)