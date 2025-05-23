from manim import *

class TreeBuildUp(Scene):
    def construct(self):
        self.build_graph()
    def build_graph(self):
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
            layout_scale=(4,2),  # Fixed to be scalar
            labels={v: MathTex("0", font_size=20) for v in self.vertices},
            vertex_config={
                "stroke_width": 2,
                "stroke_color": WHITE,
                "radius": 0.2,
                "color": BLACK,
                "fill_opacity": 1,
            }
        )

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
            for v in reversed(level):
                self.play(Create(self.graph.vertices[v], run_time=0.2))
            self.wait(0.2)

            edge_anims = []
            for v in level:
                parent = (v - 1) // 2 if v != 0 else None
                if parent is not None:
                    edge = (parent, v) if (parent, v) in self.graph.edges else (v, parent)
                    if edge in self.graph.edges:
                        edge_anims.append(Create(self.graph.edges[edge]))
            if edge_anims:
                self.play(*edge_anims)
                # self.wait(0.2)
        # self.wait(1)
        self.graph_index_group = []
        self.play(FadeIn(Circle(radius=2)))

        for idx, v in enumerate(self.vertices):
            graph_index = MathTex(str(idx), font_size=15, color=BLUE)
            graph_index.next_to(self.graph.vertices[v], DOWN, buff=0.1)
            self.graph_index_group.append(graph_index)
        self.play(*[FadeIn(label) for label in self.graph_index_group], run_time=0.5)
