from manim import *
config.disable_caching=True
class UnderlineTest(Scene):
    def construct(self):
        self.text_string2 = """
        We can store this tree in an array of size 2 * N. Notice that 
        the children of a node are indexed at 2 * Node and 2 * Node + 1. This
        will be especially important in our implementation. 
        """     

        tester = Tex(
            self.text_string2,
            tex_environment="minipage}{20em}"
        )       
        tester.scale_to_fit_width(5)
        self.add(tester)

        stripped_text = " ".join(self.text_string2.split())
        print(stripped_text)
        a = stripped_text.index("Notice")
        b = stripped_text.index("at 2")
        c = stripped_text.index(". This")

        underline_before_tree = self.under(tester, [
            [37, 75],
            [75, 95]
        ])    

        self.wait(1)

        # self.play(*[Uncreate(line) for line in underline_before_tree])
    def under(self, text, intervals):
        vgroup = VGroup()
        for a, b in intervals:
            print(a, b)
            vgroup.add(Underline(text[0][a:b], color=BLUE, buff=0.05))
        vgroup.set_z_index(-2)
        for u in vgroup:
            self.play(Create(u))
        return vgroup