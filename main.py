
import sympy as sp

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.metrics import dp
from kivy.uix.scrollview import ScrollView

from sympy.parsing.sympy_parser import (
parse_expr,
standard_transformations,
implicit_multiplication_application,
convert_xor
)

=================================

MATH MASTER 3000

VERSION 1.1

=================================

x, y, z, t = sp.symbols("x y z t")

SYMBOLS = {
"x": x,
"y": y,
"z": z,
"t": t,
"pi": sp.pi,
"E": sp.E,
"sqrt": sp.sqrt,
"sin": sp.sin,
"cos": sp.cos,
"tan": sp.tan,
"asin": sp.asin,
"acos": sp.acos,
"atan": sp.atan,
"log": sp.log,
"exp": sp.exp,
"abs": sp.Abs
}

TRANSFORMS = (
standard_transformations
+ (
implicit_multiplication_application,
convert_xor
)
)

def math_parse(text):
if not text.strip():
raise ValueError("Please enter a mathematical expression.")

return parse_expr(  
    text,  
    local_dict=SYMBOLS,  
    transformations=TRANSFORMS  
)

def solve_math(mode, text, variable="x", point="0"):

var = SYMBOLS.get(variable)  

if var is None or not isinstance(var, sp.Symbol):  
    raise ValueError("Variable must be x, y, z or t.")  

if mode == "Calculate":  
    return sp.simplify(math_parse(text))  

if mode == "Solve Equation":  
    if "=" not in text:  
        raise ValueError("Enter an equation using =")  

    left, right = text.split("=", 1)  
    expr = math_parse(left) - math_parse(right)  

    return sp.solve(expr, var)  

if mode == "Derivative":  
    return sp.diff(math_parse(text), var)  

if mode == "Integral":  
    return sp.integrate(math_parse(text), var)  

if mode == "Limit":  
    return sp.limit(  
        math_parse(text),  
        var,  
        math_parse(point)  
    )  

if mode == "Factor":  
    return sp.factor(math_parse(text))  

if mode == "Expand":  
    return sp.expand(math_parse(text))  

if mode == "Simplify":  
    return sp.simplify(math_parse(text))  

if mode == "Trigonometry":  
    expr = math_parse(text)  

    return (  
        "sin = " + str(sp.sin(expr)) +  
        "\ncos = " + str(sp.cos(expr)) +  
        "\ntan = " + str(sp.tan(expr))  
    )  

if mode == "Numerical":  
    return sp.N(math_parse(text))  

raise ValueError("Unknown operation")

=================================

GRAPHICAL INTERFACE

=================================

class MathMaster(App):

def build(self):  

    self.title = "Math Master 3000"  

    Window.clearcolor = (0.035, 0.055, 0.11, 1)  

    scroll = ScrollView(  
        do_scroll_x=False  
    )  

    root = BoxLayout(  
        orientation="vertical",  
        padding=dp(12),  
        spacing=dp(9),  
        size_hint_y=None  
    )  

    root.bind(  
        minimum_height=root.setter("height")  
    )  

    title = Label(  
        text="[b]MATH MASTER 3000[/b]",  
        markup=True,  
        font_size="25sp",  
        color=(0.2, 0.8, 1, 1),  
        size_hint_y=None,  
        height=dp(60)  
    )  

    root.add_widget(title)  

    subtitle = Label(  
        text="ADVANCED MATHEMATICS CALCULATOR",  
        font_size="11sp",  
        color=(0.7, 0.8, 0.9, 1),  
        size_hint_y=None,  
        height=dp(30)  
    )  

    root.add_widget(subtitle)  

    self.expression = TextInput(  
        hint_text="Enter a math expression...",  
        multiline=False,  
        size_hint_y=None,  
        height=dp(55),  
        font_size="18sp",  
        background_color=(0.12, 0.16, 0.25, 1),  
        foreground_color=(1, 1, 1, 1),  
        cursor_color=(0.2, 0.8, 1, 1)  
    )  

    root.add_widget(self.expression)  

    self.variable = TextInput(  
        text="x",  
        hint_text="Variable",  
        multiline=False,  
        size_hint_y=None,  
        height=dp(45),  
        font_size="16sp",  
        background_color=(0.12, 0.16, 0.25, 1),  
        foreground_color=(1, 1, 1, 1)  
    )  

    root.add_widget(self.variable)  

    self.point = TextInput(  
        text="0",  
        hint_text="Limit point",  
        multiline=False,  
        size_hint_y=None,  
        height=dp(45),  
        font_size="16sp",  
        background_color=(0.12, 0.16, 0.25, 1),  
        foreground_color=(1, 1, 1, 1)  
    )  

    root.add_widget(self.point)  

    label = Label(  
        text="SELECT MATHEMATICAL OPERATION",  
        font_size="13sp",  
        color=(0.3, 0.85, 1, 1),  
        size_hint_y=None,  
        height=dp(35)  
    )  

    root.add_widget(label)  

    operations = [  
        "Calculate",  
        "Solve Equation",  
        "Derivative",  
        "Integral",  
        "Limit",  
        "Factor",  
        "Expand",  
        "Simplify",  
        "Trigonometry",  
        "Numerical"  
    ]  

    for i in range(0, len(operations), 2):  

        row = BoxLayout(  
            orientation="horizontal",  
            spacing=dp(7),  
            size_hint_y=None,  
            height=dp(50)  
        )  

        for operation in operations[i:i + 2]:  

            button = Button(  
                text=operation,  
                font_size="13sp",  
                background_normal="",  
                background_color=(0.08, 0.32, 0.55, 1)  
            )  

            button.bind(  
                on_press=lambda instance, op=operation:  
                self.calculate(op)  
            )  

            row.add_widget(button)  

        root.add_widget(row)  

    self.result = Label(  
        text="Your answer will appear here.",  
        font_size="15sp",  
        color=(0.3, 1, 0.7, 1),  
        halign="left",  
        valign="top",  
        size_hint_y=None,  
        height=dp(120)  
    )  

    self.result.bind(  
        size=lambda instance, size:  
        setattr(instance, "text_size", size)  
    )  

    root.add_widget(self.result)  

    clear = Button(  
        text="CLEAR",  
        size_hint_y=None,  
        height=dp(48),  
        background_normal="",  
        background_color=(0.65, 0.12, 0.16, 1)  
    )  

    clear.bind(on_press=self.clear_all)  

    root.add_widget(clear)  

    footer = Label(  
        text="MATH MASTER 3000 | VERSION 1.1",  
        font_size="10sp",  
        color=(0.5, 0.6, 0.7, 1),  
        size_hint_y=None,  
        height=dp(30)  
    )  

    root.add_widget(footer)  

    scroll.add_widget(root)  

    return scroll  

def calculate(self, operation):  

    text = self.expression.text.strip()  
    variable = self.variable.text.strip()  
    point = self.point.text.strip()  

    if not text:  
        self.result.text = "Please enter a math expression."  
        return  

    try:  

        answer = solve_math(  
            operation,  
            text,  
            variable,  
            point  
        )  

        self.result.text = (  
            operation + "\n\n" + str(answer)  
        )  

    except Exception as error:  

        self.result.text = (  
            "CALCULATION ERROR\n\n" + str(error)  
        )  

def clear_all(self, instance):  

    self.expression.text = ""  
    self.variable.text = "x"  
    self.point.text = "0"  

    self.result.text = "Your answer will appear here."

if name == "main":
MathMaster().run()
