from manim import *

class myLabeledDot(VGroup):
    def __init__(self, label="0", radius=0.2, dotcolor=BLACK, labelcolor=WHITE, font_size=20, **kwargs):
        super().__init__(**kwargs)
        self.value = int(label)
        if isinstance(label, str):
            self.label = MathTex(label, font_size=font_size, color=labelcolor)
        else:
            self.label = label

        self.dot = Dot(radius=radius, color=dotcolor, stroke_color=WHITE, stroke_width=2)
        self.label.move_to(self.dot.get_center())

        self.add(self.dot, self.label)

class GraphBackwards(Scene):
    def construct(self):
        n = 8
        vertices = list(range(2 * n - 1))
        edges = []
        for i in range(n - 1):
            left = 2 * i + 1
            right = 2 * i + 2
            edges.append((left, i))
            edges.append((right, i))
        graph = Graph(
            vertices=vertices,
            edges=edges,
            layout="tree",
            layout_config={"root_vertex": 0},
            layout_scale=(3.5,2), 
            labels={v: "0" for v in self.vertices},
            vertex_config={
                "stroke_width": 2,
                "stroke_color": WHITE,
                "radius": 0.2,
                "color": BLACK,
                "fill_opacity": 1,
            },
            vertex_type=myLabeledDot
        )
        self.add(graph)
        self.graph_index_group = VGroup()
        for idx, v in enumerate(self.vertices):
            graph_index = MathTex(str(idx+1), font_size=18, color=BLUE)
            graph_index.next_to(self.graph.vertices[v], DOWN if idx > 6 else UP, buff=0.13)
            self.graph_index_group.add(graph_index)
        self.wait(1)