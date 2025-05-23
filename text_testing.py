from manim import *

class TextTesting(Scene):
    def construct(self):
        text_string1 = """
        The Segment Tree isn't actually an N sized array as
        shown earlier. Instead, it can be visualized as a 
        binary tree, with each node representing an interval 
        on the underlying array. 
        """
        text = Paragraph(text_string1, font_size=20)
        text.stretch_to_fit_width(5)
        self.add(text)
        
        
        