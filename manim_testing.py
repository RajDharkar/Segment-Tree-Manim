from manim import *

class TreeBuildUp(Scene):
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
            layout_scale=(4,2),  # Fixed to be scalar
            labels={v: MathTex("0", font_size=20) for v in vertices},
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
        while i < len(vertices):
            levels.insert(0, vertices[i:i+width])
            i += width
            width *= 2

        for i, level in enumerate(levels):
            self.play(*[FadeIn(graph.vertices[v], run_time=0.1) for v in level])
            self.wait(0.2)

            edge_anims = []
            for v in level:
                parent = (v - 1) // 2 if v != 0 else None
                if parent is not None:
                    edge = (parent, v) if (parent, v) in graph.edges else (v, parent)
                    if edge in graph.edges:
                        edge_anims.append(Create(graph.edges[edge]))
            if edge_anims:
                self.play(*edge_anims)
                # self.wait(0.2)
        # self.wait(1)
