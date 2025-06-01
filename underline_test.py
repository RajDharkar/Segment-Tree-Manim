from manim import *
config.disable_caching=True
class UnderlineTest(Scene):
    def construct(self):
        text_string3 = """
        Each node is the sum of the corresponding interval on the array. Notice
        how this means that each node is the sum of it's children. From earlier,
        we can see that tree[node] = tree[node * 2] + tree[node * 2 + 1].
        """  

        text3 = Tex(
            text_string3,
            tex_environment="minipage}{20em}"
        )       
        text3.scale_to_fit_width(5)
        self.play(Write(text3))

        self.wait(2)

        index_string = "".join(text_string3.split())
        a = index_string.index("tree[node]")
        b = index_string.index("=tree")
        c = index_string.index("tree[node*2]")
        d = index_string.index("].") + 2
        print(index_string)
        print(a, b, c, d)
        underline_equation = self.under(text3, [
            [a,c], [c, d]
        ])
        self.wait(1)
        for x in underline_equation:
            self.play(Uncreate(x))
    def under(self, text, intervals):
        vgroup = VGroup()
        for a, b in intervals:
            print(a, b)
            vgroup.add(Underline(text[0][a:b], color=BLUE, buff=0.05))
        vgroup.set_z_index(-2)
        for u in vgroup:
            self.play(Create(u))
        return vgroup