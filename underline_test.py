from manim import *
config.disable_caching=True
class UnderlineTest(Scene):
    def construct(self):
        text_string3 = r"""
        Each node is the sum of the corresponding interval on the array. Notice
        how this means that each node is the sum of it's children. From earlier,
        we can see that tree[node] is tree[node * 2] + tree[node * 2 + 1].
        """  

        text3 = Tex(
            text_string3,
            tex_environment="minipage}{20em}"
        )       
        text3.scale_to_fit_width(5.859453120000001)

        self.play(Write(text3))
        self.add(text3)

        self.wait(0.5)

        index_string = "".join(text_string3.split())
        a = index_string.index("tree[node]")
        b = index_string.index("istree") + 1
        c = index_string.index("tree[node*2]")
        d = index_string.index("].")
        print(index_string[a:b], index_string[c:d])
        print(index_string)
        print(a, b, c, d)
        underline_equation = self.under(text3, [
            [131,14], [141, 169]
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