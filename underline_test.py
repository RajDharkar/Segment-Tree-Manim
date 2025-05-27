from manim import *
config.disable_caching=True
class UnderlineTest(Scene):
    def construct(self):
        test_string = """
        If you're looking for random paragraphs, you've come to the 
        right place. When a random word or a random sentence isn't 
        quite enough, the next logical step is to find a random 
        paragraph. We created the Random Paragraph Generator with you in mind. 
        """

        tester = Tex(
            test_string,
            tex_environment="minipage}{20em}"
        )       
        tester.scale_to_fit_width(5)
        self.add(tester)

        lines = self.under(tester, [[test_string.index("looking"), test_string.index("paragraphs")], [test_string.index("When"), test_string.index("isn't")]])
    
        self.wait(1)

        self.play(*[Uncreate(line) for line in lines])
    def under(self, text, intervals):
        underlines = []
        for a, b in intervals:
            underlines.append(Underline(text[0][a:b], color=BLUE, buff=0.05))
        vgroup = VGroup(*underlines).set_z_index(-2)
        self.play(*[Create(u) for u in vgroup])
        return vgroup
 