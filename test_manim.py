from manim import *
import numpy as np
from manim.utils import tex


class KalmanFilterEquations(Scene):
    def construct(self):
        # Title
        title = Text("Kalman Filter Equations").scale(0.9).to_edge(UP)
        self.play(Write(title))

        # Prediction Step Equations
        predict_eq1 = MathTex(r"\hat{x}_k^- = F \hat{x}_{k-1} + B u_k").shift(UP * 1.5)
        predict_eq2 = MathTex(r"P_k^- = F P_{k-1} F^T + Q").shift(UP * 0.5)
        predict_label = Text("Prediction Step").next_to(predict_eq1, LEFT, buff=1.5)

        self.play(Write(predict_label), Write(predict_eq1), Write(predict_eq2))
        self.wait(2)

        # Update Step Equations
        update_eq1 = MathTex(r"K_k = P_k^- H^T (H P_k^- H^T + R)^{-1}").shift(DOWN * 0.5)
        update_eq2 = MathTex(r"\hat{x}_k = \hat{x}_k^- + K_k (z_k - H \hat{x}_k^-)")
        update_eq3 = MathTex(r"P_k = (I - K_k H) P_k^-").shift(DOWN * 1.5)
        update_label = Text("Update Step").next_to(update_eq1, LEFT, buff=1.5)

        self.play(Write(update_label), Write(update_eq1), Write(update_eq2), Write(update_eq3))
        self.wait(3)

        # Fade out
        self.play(
            FadeOut(title, predict_label, predict_eq1, predict_eq2, update_label, update_eq1, update_eq2, update_eq3))
        self.wait()

class SubmarineSimulation(Scene):
    def construct(self):
        # 🌊 Underwater background effect
        background = Rectangle(width=config.frame_width, height=config.frame_height, color=BLUE, fill_opacity=0.5)

        self.add(background)

        # 🚢 Submarine (Dot or SVG)
        submarine = Dot(color=YELLOW).scale(1.2)  # You can replace with SVGMobject("submarine.svg").scale(0.5)

        # 🛤️ Noisy sensor data (Red Path)
        noisy_path = VMobject(color=RED, stroke_width=3).set_points_as_corners(
            [np.array([x, np.sin(x) + np.random.uniform(-0.5, 0.5), 0]) for x in np.linspace(-6, 6, 20)]
        )

        # ✅ Kalman Filter Corrected Path (Green Path)
        corrected_path = VMobject(color=GREEN, stroke_width=5).set_points_as_corners(
            [np.array([x, np.sin(x), 0]) for x in np.linspace(-6, 6, 20)]
        )

        # 🎥 Animate the submarine moving on the noisy path first
        self.play(Create(noisy_path), run_time=3)
        self.wait(1)

        self.play(MoveAlongPath(submarine, noisy_path), run_time=5)
        self.wait(1)

        # 🛠 Apply Kalman Filter Correction (Transform to Green Path)
        self.play(Transform(noisy_path, corrected_path), run_time=2)
        self.wait(1)

        # 🚢 Move the submarine along the corrected path
        self.play(MoveAlongPath(submarine, corrected_path), run_time=5)
        self.wait(2)

        # Fade out at the end
        self.play(FadeOut(submarine, noisy_path, corrected_path))
        self.wait()

from manim import *

class RecursiveAveraging(Scene):
    def construct(self):
        # Title
        title = Text("How do we usually calculate an average?", font_size=36)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(1)

        # Standard Average Formula (fixed at the top)
        avg_eq = MathTex(r"\bar{x}_k = \frac{x_1 + x_2 + \dots + x_k}{k}")
        avg_eq.next_to(title, DOWN, buff=0.5)
        self.play(Write(avg_eq))
        self.wait(8)

        # Computational Expense Explanation (smaller text)
        comp_expense_text = Text("Computationally expensive for large data.", font_size=28)
        comp_expense_text.next_to(avg_eq, DOWN, buff=0.5)
        self.play(Write(comp_expense_text))
        self.wait(8)

        # Recursive Definition Introduction
        rec_def_text = Text("Let's find a recursive definition instead.", font_size=30, color=YELLOW)
        rec_def_text.next_to(comp_expense_text, DOWN, buff=0.5)
        self.play(Write(rec_def_text))
        self.wait(3)

        #fade stuff out
        mult_step = MathTex()

        mult_step = MathTex(r"k\bar{x}=1 + x_2 + \dots + x_{k-1} +x_k")
        mult_step2 = MathTex(r"k\bar{x}=\overbrace{x_1 + x_2 + \dots + x_{k-1} }^{(k-1)\bar{x}_{k-1}} +x_k")
        mult_step3 = MathTex(r"k\bar{x}=(k-1)\bar{x}_{k-1}+x_k")
        mult_step2.to_edge(UP, buff=1)
        mult_step.to_edge(UP, buff=2)  # Moves it closer to the top
        mult_step3.move_to(mult_step2.get_center())
        avg_k1 = MathTex(r"\bar{x}_{k-1} = \frac{x_1 + x_2 + \dots + x_{k-1}}{k-1}")
        mult_step = MathTex(r"k\bar{x}_k=1 + x_2 + \dots + x_{k-1} +x_k")
        mult_step2 = MathTex(r"k\bar{x}_k=\overbrace{x_1 + x_2 + \dots + x_{k-1} }^{(k-1)\bar{x}_{k-1}} +x_k")
        mult_step3 = MathTex(r"k\bar{x}_k=(k-1)\bar{x}_{k-1}+x_k")
        mult_step2.to_edge(UP, buff=1)
        mult_step.to_edge(UP, buff=2)  # Moves it closer to the top
        mult_step3.move_to(mult_step2.get_center())
        avg_kk1 = MathTex(r"(k-1)\bar{x}_{k-1} = {x_1 + x_2 + \dots + x_{k-1}}")
        avg_k1.to_edge(UP, buff=4)
        avg_kk1.to_edge(UP, buff=4)
        mult_step4 = MathTex(r"\frac{k}{k-1}\bar{x}_k=\bar{x}_{k-1}+\frac{x_k}{k-1}")
        mult_step5 = MathTex(r"\bar{x}_k=(\frac{k-1}{k})\bar{x}_{k-1}+\frac{1}{k}x_k")
        self.play(FadeOut(comp_expense_text), FadeOut(rec_def_text), FadeOut(title), FadeOut(avg_eq))
        self.wait(1)
        self.play(Write(avg_k1))
        self.wait(6.5)


        self.wait(2)
        avg_eq.to_edge(UP, buff=2)
        self.play(Write(avg_eq))
        self.wait(1)

        # Equation: Recursive Definition of the Average

        self.play(Transform(avg_eq, mult_step))
        self.wait(2)

        self.play(FadeOut(avg_eq))
        self.play(Write(mult_step2))
        self.wait(2)
        self.play(FadeOut(avg_k1))
        self.play(Transform(mult_step2, mult_step3))
        self.wait(2)
        self.play(ApplyMethod(mult_step2.move_to, ORIGIN), run_time=2)
        self.wait(2)
        self.play(Transform(mult_step2, mult_step4))
        self.wait(6)
        self.play(Transform(mult_step2, mult_step5))
        self.play(ApplyMethod(mult_step2.move_to, UP*2), run_time=1)
        self.wait(9)



        # Move to next transformation (keeping within frame)


        # Multiplication step

        # Final recursive form (ensuring it fits)
        #rec_final = MathTex(r"\bar{x}_k = \left(\frac{k-1}{k}\right) \bar{x}_{k-1} + \frac{1}{k} x_k")
        #rec_final.next_to(mult_step, DOWN, buff=0.5)
        #self.play(Transform(mult_step, rec_final))
        #self.wait(3)

        # Conclusion Text (keeping it visible)
        conclusion = Text("Now we have a recursive way to compute averages!", font_size=30, color=GREEN)
        conclusion.next_to(mult_step2, DOWN, buff=0.5)
        conclusion2 = Text("Recursion is so important for the Kalman Filter!", font_size=40, color = YELLOW)
        conclusion2.next_to(conclusion, DOWN, buff=1)
        self.play(Write(conclusion))
        self.wait(6)
        self.play(Write(conclusion2))
        self.wait(4)
        self.play(FadeOut(mult_step2), FadeOut(conclusion2), FadeOut(conclusion))
# Run with:
# manim -pql kalman_test.py KalmanFilterEquations
# manim -pql test_manim.py RecursiveAveraging

class Alpha(Scene):
    def construct(self):
        eq1=MathTex(r"\alpha_{k}=\frac{k-1}{k}")
        eq2=MathTex(r"\alpha_{k}=1-\frac{1}{k}")
        eq3=MathTex(r"1-\alpha_{k}=\frac{1}{k}")
        self.play(Write(eq1))
        self.wait(6)
        self.play(Transform(eq1, eq2))
        self.wait(2)
        self.play(Transform(eq1, eq3))
        self.play(FadeOut(eq1))

# manim -pql test_manim.py Alpha

# manim -pql test_manim.py AverageFilterDemo
class AverageFilterDemo(Scene):
    def construct(self):
        #Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[-2, 6, 1],
            axis_config={"color": BLUE}
        ).add_coordinates()

        self.play(Create(axes))

        # Constant true value
        true_value = 3
        true_line = axes.plot(lambda x: true_value, color=GREEN)

        # Generate noisy data
        x_vals = np.linspace(0, 10, 20)
        noise = np.random.normal(0, 1.2, size=len(x_vals))  # Adding noise
        noisy_y_vals = true_value + noise
        noisy_points = VGroup(*[Dot(axes.c2p(x, y), color=GRAY) for x, y in zip(x_vals, noisy_y_vals)])
        noisy_line = VMobject().set_points_as_corners([axes.c2p(x, y) for x, y in zip(x_vals, noisy_y_vals)]).set_color(
            GRAY)

        # Apply Average Filter
        avg_y_vals = np.cumsum(noisy_y_vals) / (np.arange(len(noisy_y_vals)) + 1)
        avg_graph = VMobject().set_points_as_corners([axes.c2p(x, y) for x, y in zip(x_vals, avg_y_vals)]).set_color(
            RED)

        # Labels
        noisy_label = Text("Noisy Data", font_size=30, color=GRAY).next_to(noisy_points, UP)
        avg_label = Text("Average Filter Output", font_size=30, color=RED).next_to(avg_graph, DOWN)
        true_label = Text("True Value", font_size=30, color=GREEN).next_to(true_line, RIGHT)

        # Animation
        #self.play(Create(true_line), Write(true_label))
        self.play(Create(noisy_line))
        self.wait(1)
        self.play(Create(avg_graph), Write(avg_label))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
class MovingAverageFilter(Scene):
    def construct(self):
        title = Text("The Moving Average Filter", font_size=36)
        title.to_edge(UP)
        text1 = Text("A standard average considers all of the past data", font_size=28)
        text1.to_edge(UP, buff=2)
        text3 = Text("A moving average only includes a fixed number n data points", font_size=28)
        text3.to_edge(UP, buff=4)
        eq1 = MathTex(r"\bar{x}_k=\frac{x_{k-n+1}+x_{k-n+2}+\dots+x_k}{n}")
        eq1.to_edge(UP, buff =2 )
        eqtext = Text("At point k, it's the average of the previous n points", font_size=28)
        eqtext.to_edge(UP, buff=4)
        eq2 = Tex(r"Written recursively: $\bar{x}_k=\bar{x}_{k-1}+\frac{x_k-x_{k-n}}{n}$")
        eq2.to_edge(UP, buff=6)
        text4 = Text("Much more efficient ", font_size=28)
        text4.to_edge(UP, buff=2)
        text5 = Text("Now we can average dynnamic data", font_size=28)
        text5.to_edge(UP, buff=4)
        self.play(Write(title))
        self.wait(2)
        self.play(Write(text1))
        self.wait(1)
        self.play(Write(text3))
        self.wait(5)
        self.play(FadeOut(title), FadeOut(text1), FadeOut(text3))
        self.play(Write(eq1))
        self.wait(1)
        self.play(Write(eqtext))
        self.wait(4)
     #   self.play(FadeOut(eqtext))
        self.play(Write(eq2))
        self.play(FadeOut(eq1), FadeOut(eqtext))
        self.play(ApplyMethod(eq2.move_to, UP * 3), run_time=1)
        self.wait(1)
        self.play(Write(text4))
        self.wait(5.5)
        self.play(Write(text5))
        self.wait(1.5)
        self.play(FadeOut(*self.mobjects))

# manim -pql test_manim.py MovingAverageFilter


class MovingAverageFilterDemo(Scene):
    def construct(self):
        # Axes
        axes = Axes(
            x_range=[0, 10, 1],
            y_range=[-2, 6, 1],
            axis_config={"color": BLUE}
        ).add_coordinates()

        self.play(Create(axes))

        # Generate noisy data
        x_vals = np.linspace(0, 10, 50)
        true_signal = np.sin(x_vals) * 2 + 2  # Dynamic underlying function
        noise = np.random.normal(0, 1, size=len(x_vals))  # Adding noise
        noisy_y_vals = true_signal + noise

        # Create noisy data as a connected jagged line (no white dots)
        noisy_graph = axes.plot_line_graph(x_vals, noisy_y_vals, line_color=GRAY)

        # Apply Moving Average Filter (with window size n)
        n = 5  # Window size
        moving_avg_y_vals = np.array([
            np.mean(noisy_y_vals[max(0, i - n + 1):i + 1]) for i in range(len(noisy_y_vals))
        ])
        moving_avg_graph = axes.plot_line_graph(x_vals, moving_avg_y_vals, line_color=RED)

        # Labels
        noisy_label = Text("Noisy Data", font_size=36, color=GRAY).next_to(axes, UP, buff=0.5)
        avg_label = Text("Moving Average Filter", font_size=40, color=RED).next_to(axes, DOWN, buff=0.5)

        # Animation
        self.play(Create(noisy_graph))
        self.wait(2)
        self.play(Create(moving_avg_graph))
        self.wait(3)
        self.play(FadeOut(*self.mobjects))

# manim -pql test_manim.py MovingAverageFilterDemo



class LowPassFilter(Scene):
    def construct(self):
        # First equation: Moving Average Formula
        eq1 = MathTex(r"\bar{x}_k=\frac{1}{n}x_{k-n+1}+\frac{1}{n}x_{k-n+2}+\dots+\frac{1}{n}x_{k}")
        eq1.to_edge(UP, buff=2)

        # Second equation: Low-Pass Filter
        eq2 = MathTex(r"\bar{x}_k=\alpha\bar{x}_{k-1}+(1-\alpha)x_k, \quad 0<\alpha<1")
        eq2.to_edge(UP, buff=4)

        # Explanation text
        text1 = Tex(r"$\bar{x}_k$ as the estimate rather than the average")
        text1.to_edge(UP, buff=7)

        text2 = Text("Why does this work?", font_size=40)
        text2.to_edge(UP, buff=7)

        text3 = Text("This is bad. We want recent to be weighed more")
        text3.to_edge(UP, buff=4)
        text4 = Text("Our latest position is way more important!!")
        text3.to_edge(UP, buff=6)

        # Expanding the equation recursively
        eq3 = MathTex(r"\bar{x}_{k-1}=\alpha\bar{x}_{k-2}+(1-\alpha)x_{k-1}")
        eq3.to_edge(UP, buff=3.5)

        eq4 = MathTex(r"\bar{x}_k = \alpha [\alpha\bar{x}_{k-2} + (1 - \alpha) x_{k-1}] + (1 - \alpha)x_k")
        eq5 = MathTex(r"\bar{x}_k=\alpha^2\bar{x}_{k-2}+\alpha(1-\alpha)x_{k-1}+(1-\alpha)x_k")
        eq4.to_edge(UP, buff=5)
        tex = Tex(r"$\alpha$ is a free parameter we control")
        tex.to_edge(UP, buff=5.5)
        text5 = Tex(r"Since $\alpha^2$ is between 0 and 1, each sucessive term is weighted less than the most recent one", font_size = 36)
        text6 = Tex(r"$x_k$ has the most influence now!", font_size = 36)
        text6.next_to(text5, DOWN, buff=1)
        # Animations
        self.play(Write(eq1))
        self.wait(2)
        self.play(Write(text3))
        self.wait(5)
        self.play(Write(text4))
        self.wait(5)
        self.play(FadeOut(text3), FadeOut(text4))
        self.wait(3)
        self.play(Write(eq2))
        self.wait(4.5)
        self.play(Write(tex))
        self.wait(3)
        self.play(Write(text1))
        self.wait(3)
        text2.move_to(eq1.get_center())
        self.play(FadeOut(eq1))
        self.play(Write(text2))
        self.wait(1)
        self.play(FadeOut(text1), FadeOut(text2), FadeOut(tex))
        self.play(eq2.animate.move_to(UP * 2.5), run_time=1)
        self.wait(4)
        self.play(Write(eq3))
        self.wait(2.5)
        eq4.move_to(eq2.get_center())
        self.play(FadeOut(eq3))
        self.play(Transform(eq2, eq4))
        self.wait(3)
        eq5.move_to(eq2.get_center())
        self.play(Transform(eq2, eq5))
        self.wait(2)
        self.play(Write(text5))
        self.wait(6)
        self.play(Write(text6))
        self.wait(3.5)
        self.play(FadeOut(*self.mobjects))

# manim -pql test_manim.py LowPassFilter

class LowPassFilterDemo(Scene):
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[0, 10, 1], y_range=[-2, 6, 1],
            axis_config={"color": BLUE}
        ).add_coordinates()

        self.play(Create(axes))

        # Generate noisy data
        x_vals = np.linspace(0, 10, 50)  # More data points to emphasize noise
        noise = np.random.normal(0, 1.2, size=len(x_vals))  # Adding noise
        true_signal = np.sin(x_vals) + 2  # Simulated underlying signal
        noisy_y_vals = true_signal + noise
        noisy_graph = axes.plot_line_graph(x_vals, noisy_y_vals, line_color=GRAY)

        # Apply Low-Pass Filter (Different alpha values)
        def low_pass_filter(y_values, alpha):
            smoothed = [y_values[0]]  # Start with first data point
            for i in range(1, len(y_values)):
                smoothed.append(alpha * smoothed[i-1] + (1 - alpha) * y_values[i])
            return np.array(smoothed)

        alpha_high = 0.9  # Very smooth (but delayed)
        alpha_low = 0.3  # More responsive (but noisier)
        smoothed_high = low_pass_filter(noisy_y_vals, alpha_high)
        smoothed_low = low_pass_filter(noisy_y_vals, alpha_low)

        smooth_graph_high = axes.plot_line_graph(x_vals, smoothed_high, line_color=RED)
        smooth_graph_low = axes.plot_line_graph(x_vals, smoothed_low, line_color=GREEN)

        # Labels
        noisy_label = Text("Noisy Data", font_size=30, color=GRAY).next_to(noisy_graph, UP)
        high_alpha_label = Text("High Alpha (Smoother)", font_size=30, color=RED).next_to(smooth_graph_high, DOWN)
        low_alpha_label = Text("Low Alpha (More Responsive)", font_size=30, color=GREEN).next_to(smooth_graph_low, UP)

        # Animation sequence
        self.play(FadeIn(noisy_graph), Write(noisy_label))
        self.wait(3)
        self.play(Create(smooth_graph_high), Write(high_alpha_label))
        self.wait(4)
        self.play(Create(smooth_graph_low), Write(low_alpha_label))
        self.wait(3)
        self.play(FadeOut(*self.mobjects))

class KalmanIntro(Scene):
    def construct(self):
        title = Text("The Kalman Filter", font_size=36)
        title.to_edge(UP)
        text1 = Text("A Kalman Filter dynamically weighs rather than constantly weigh", font_size=30)
        text1.next_to(title, DOWN, buff = 1)
        text2 = Tex(r"A Kalman Filter is a Low-Pass Filter with a dynamically changing $\alpha$ value", font_size=34)
        text2.next_to(text1, DOWN, buff = 1)
        self.play(Write(title))
        self.wait(8)
        self.play(Write(text1))
        self.wait(7)
        self.play(Write(text2))
        self.wait(1)
        self.play(FadeOut(*self.mobjects))

class KalmanPStep(Scene):
    def construct(self):
        title = Text("Prediction and Error Covariance", font_size=36)
        title.to_edge(UP)
        text1 = Text("Kalman Filter is recursive (new depends on old)", font_size=30)
        text1.next_to(title, DOWN, buff = 1)
        eq1 = MathTex(r"\hat{x}_k^-=\hat{x}_{k-1}")
        eq1.next_to(text1, DOWN, buff = 1)
        text2 = Text("Missing some kind of multiplier", font_size=30)
        text2.next_to(eq1, DOWN, buff = 1)
        eq2 = MathTex(r"\hat{x}_k^-=A\hat{x}_{k-1}")
        eq2.move_to(eq1.get_center())
        text3 = Tex(r"$A$ is the state transition matrix, helps describe how the system evolves from one time step to the next", font_size=36)
        text3.move_to(text2.get_center())
        eq3 = MathTex(r"P^{-}_k=P_{k-1}")
        eq3.next_to(title, DOWN, buff = 1)
        eq4 = MathTex(r"P^{-}_k=AP_{k-1}A^T")
        eq4.move_to(eq3.get_center())
        eq5 = MathTex(r"P^{-}_k=AP_{k-1}A^T+Q")
        eq5.move_to(eq3.get_center())
        text4 = Tex(r"$Q$ accounts for unknown factors affecting the system")
        text4.next_to(eq3, DOWN, buff = 1)

        self.play(Write(title))
        self.wait(3)
        self.play(Write(text1))
        self.wait(3)
        self.play(Write(eq1))
        self.wait(10)
        self.play(Write(text2))
        self.wait(4)
        self.play(Transform(eq1, eq2))
        self.wait(1)
        self.play(Transform(text2, text3))
        self.wait(15)
        self.play(FadeOut(text1), FadeOut(eq1), FadeOut(text2), FadeOut(text3))
        self.play(Write(eq3))
        self.wait(10)
        self.play(Transform(eq3, eq4))
        self.wait(15)
        self.play(Transform(eq3, eq5))
        self.wait(3)
        self.play(Write(text4))
        self.play(FadeOut(*self.mobjects))
# manim -pqh test_manim.py KalmanPStep

class KalmanSystemModel(Scene):
    def construct(self):
        title = Text("System Model", font_size=36)
        title.to_edge(UP)
        text1 = Text("The State Transition Equation", font_size=30)
        text1.next_to(title, DOWN, buff=0.5)
        eq1 = MathTex(r"x_{k+1} = Ax_k+w_k ")
        eq1.next_to(text1, DOWN, buff=0.5)
        text2 = Tex(r"$A$ is the state transition matrix")
        text2.next_to(eq1, DOWN, buff=0.5)
        text2.to_edge(LEFT)
        text3 = Tex(r"$w_k$ is the state transition noise, an nx1 column vector")
        text3.next_to(text2, DOWN, buff=0.5)
        text3.to_edge(LEFT)
        text4 = Text("Uncertainty in the system dynamics e.g. Ocean Drift", font_size=33)
        text4.next_to(text3, DOWN, buff=1.5)
        text5 = Text("The Measurement Equation", font_size=30)
        text5.next_to(title, DOWN, buff=0.5)
        eq2 = MathTex(r"z_k=Hx_k+v_k")
        eq2.next_to(text5, DOWN, buff=0.5)
        text6 = Tex(r"$z_k$ is the measurement vector")
        text6.next_to(eq2, DOWN, buff=0.5)
        text6.to_edge(LEFT)
        text7 = Tex(r"$H$ is the measurement matrix")
        text7.next_to(text6, DOWN, buff=0.5)
        text7.to_edge(LEFT)
        text8 = Tex(r"$v_k$ is the measurement noise, an mx1 column vector")
        text8.next_to(text7, DOWN, buff=0.5)
        text8.to_edge(LEFT)
        text9 = Text("Random error in sensor readings", font_size=33)
        text9.next_to(text8, DOWN, buff=0.5)



        self.play(Write(title))
        self.wait(4)
        self.play(Write(text1))
        self.wait(0.5)
        self.play(Write(eq1))
        self.wait(1)
        self.play(Write(text2))
        self.wait(1)
        self.play(Write(text3))
        self.wait(3)
        self.play(Write(text4))
        self.wait(1)
        self.play(FadeOut(text1), FadeOut(eq1), FadeOut(text2), FadeOut(text3), FadeOut(text4))
        self.wait(1)
        self.play(Write(text5))
        self.wait(1)
        self.play(Write(eq2))
        self.wait(1)
        self.play(Write(text6))
        self.wait(1)
        self.play(Write(text7))
        self.wait(2)
        self.play(Write(text8))
        self.wait(1)
        self.play(Write(text9))
        self.wait(1)
        self.play(FadeOut(*self.mobjects))
# manim -pql test_manim.py KalmanSystemModel

class KalmanGain(Scene):
    def construct(self):
        title = Text("Kalman Gain", font_size=36)
        title.to_edge(UP)
        eq1 = MathTex(r"K_k=P^-_kH^T(HP^-_kH^T+R)^{-1}")
        eq1.next_to(title, DOWN, buff=0.5)
        text1 = Text("H is the measurement matrix", font_size=30)
        text1.next_to(eq1, DOWN, buff=0.5)
        text1.to_edge(LEFT)
        text2 = Text("Translates the state into observable sensor data", font_size=30)
        text2.next_to(title, DOWN, buff=3)
        text3 = Text("(R is a matrix that represents noise)", font_size=30)
        text3.next_to(text2, DOWN, buff=1.5)
        text3.to_edge(LEFT)

        self.play(Write(title))
        self.wait(3)
        self.play(Write(eq1))
        self.wait(9)
        self.play(Write(text1))
        self.wait(1)
        self.play(Write(text2))
        self.wait(2)
        self.play(Write(text3))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))


#manim -pql test_manim.py KalmanGain

class KalmanEstimation(Scene):
    def construct(self):
        title = Text("Kalman Estimation", font_size=36)
        title.to_edge(UP)
        eq1 = MathTex(r"\hat{x}_k=f(\hat{x}_k^-,K_k,(\hat{x}_k^--z_k))")
        eq1.next_to(title, DOWN, buff = 1)
        eq2 = MathTex(r"P}_k=f(P_k^-,K_k)")
        eq2.next_to(title, DOWN, buff = 2)
        eq3 = MathTex(r"\hat{x}_k=\hat{x}^-_k-K_k(z_k-H\hat{x}^-_k)")
        eq3.move_to(eq1.get_center())
        eq4 = MathTex(r"P_k=P^-_k-K_kHP^-_k")
        eq4.move_to(eq2.get_center())
        text = Tex(r"If $K_k$ is large, we trust measurement more")
        text.next_to(eq2, DOWN, buff = 1)
        text2 = Tex(r"If $K_k$ is small, we trust prediction more")
        text2.next_to(eq2, DOWN, buff = 2)
        self.play(Write(title))
        self.wait(1)
        self.play(Write(eq1))
        self.wait(6)
        self.play(Write(eq2))
        self.wait(4)
        self.play(Transform(eq1, eq3))
        self.wait(20)
        self.play(Transform(eq2, eq4))
        self.wait(15)
        self.play(Write(text))
        self.wait(3)
        self.play(Write(text2))
        self.wait(3)
        self.play(FadeOut(*self.mobjects))
#manim -pql test_manim.py KalmanEstimation
class KalmanFilterExecution(Scene):
    def construct(self):
        items = VGroup(
            Tex(r"$x_k$ is our \textbf{true depth} (which we don’t directly observe)."),
            Tex(r"$z_k$ is our \textbf{sensor measurement} (which is noisy)."),
            Tex(r"$w_k \sim N(0, Q)$ is \textbf{random ocean drift noise} affecting movement."),
            Tex(r"$v_k \sim N(0, R)$ is \textbf{sensor noise} affecting measurements."),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        items.scale(0.7)
        items.to_edge(LEFT)

        table_data = [
            ["A", "State transition matrix", "1"],
            ["H", "Measurement matrix", "1"],
            ["Q", "Process noise covariance (ocean drift uncertainty)", "2"],
            ["R", "Measurement noise covariance (sensor inaccuracy)", "4"],
            ["P₀", "Initial estimate uncertainty", "10"],
            ["x̂₀", "Initial depth estimate", "0"],
        ]

        table = Table(
            table_data,
            col_labels=[Text("Symbol"), Text("Meaning"), Text("Value")],
            include_outer_lines=True
        )
        assumptions = VGroup(
            Tex(r"The depth evolves according to $x_k = x_{k-1} + w_k$, meaning \textbf{ $A = 1$}."),
            Tex(r"The depth sensor directly measures depth, meaning \textbf{ $H = 1$}.")
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)

        assumptions.scale(0.7)
        assumptions.to_edge(LEFT)

        title = Text("Kalman Filter Components", font_size=36)
        title.to_edge(UP)
        table.scale(0.5)
        eq1 = MathTex(r"x_k = A x_{k-1} + w_k")
        eq1.next_to(title, DOWN, buff = 0.5)
        eq2 = MathTex(r"z_k = H x_k + v_k")
        eq2.next_to(title, DOWN, buff = 2)
        items.next_to(eq2, DOWN, buff=0.5)
        eq3 = MathTex(r"x_k = x_{k-1} + w_k, \quad z_k = x_k + v_k")
        eq3.next_to(title, DOWN, buff=3)

        self.play(Write(title))
        self.play(Create(table))
        self.wait(7)
        self.play(FadeOut(table))
        self.play(Write(eq1))
        self.wait(4)
        self.play(Write(eq2))
        self.play(LaggedStart(*[Write(item) for item in items], lag_ratio=0.5))
        self.wait(18)
        self.play(FadeOut(eq1), FadeOut(eq2))
        self.play(ApplyMethod(items.move_to, UP*1.5), run_time=1)
        assumptions.next_to(items, DOWN, buff=1)
        self.play(Write(assumptions))
        self.play(FadeOut(assumptions), FadeOut(items))
        self.play(Write(eq3))
        self.wait(5)
        self.play(FadeOut(*self.mobjects))
#manim -pql test_manim.py KalmanFilterExecution

class FinalResults(Scene):
    def construct(self):
        table = MathTex(
            r"""\begin{array}{c|c|c|c}
            \text{Time } k & \text{Measurement } z_k & \hat{x}_k \text{ (Estimate)} & P_k \text{ (Error Cov)} \\
            \hline
            1 & 3.1\,\text{m} & 2.33\,\text{m} & 3.00 \\
            2 & 5.0\,\text{m} & 3.67\,\text{m} & 2.22 \\
            3 & 6.8\,\text{m} & 5.27\,\text{m} & 1.76 \\
            4 & 9.7\,\text{m} & 7.48\,\text{m} & 1.47 \\
            5 & 9.9\,\text{m} & 8.69\,\text{m} & 1.29 \\
            \end{array}""",
            font_size=36
        )
        self.play(Write(table))
        self.wait(2)


#manim -pql test_manim.py FinalResults


class KalmanEstimateGraph(Scene):
    def construct(self):
        # Define the axes
        axes = Axes(
            x_range=[0, 6, 1],  # Time steps (1 to 5)
            y_range=[0, 12, 2],  # Depth values
            axis_config={"color": WHITE},
            x_length=7,
            y_length=5
        ).add_coordinates()

        # Labels
        x_label = axes.get_x_axis_label("Time Step k", direction=DOWN, buff=0.5)
        y_label = axes.get_y_axis_label("Depth (m)", direction=LEFT, buff=0.5)

        # Define data points
        time_steps = [1, 2, 3, 4, 5]
        true_values = [2, 4.2, 6.5, 8.1, 10.3]  # Invented true values
        kalman_estimates = [2.33, 3.67, 5.27, 7.48, 8.69]

        # Convert data points to graph coordinates
        true_points = [axes.c2p(k, v) for k, v in zip(time_steps, true_values)]
        estimate_points = [axes.c2p(k, v) for k, v in zip(time_steps, kalman_estimates)]

        # Create lines
        true_line = VMobject()
        true_line.set_points_as_corners(true_points)
        true_line.set_color(BLUE)

        estimate_dots = VGroup(*[Dot(p, color=RED, radius=0.1) for p in estimate_points])

        # Legend
        true_label = Text("True Depth", font_size=24, color=BLUE).next_to(axes, UP, buff=0.5)
        estimate_label = Text("Kalman Estimate", font_size=24, color=RED).next_to(true_label, RIGHT, buff=1)

        # Animations
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(1)
        self.play(Create(true_line), Write(true_label))
        self.wait(1)
        self.play(FadeIn(estimate_dots), Write(estimate_label))
        self.wait(3)
        self.play(FadeOut(*self.mobjects))

# manim -pql test_manim.py KalmanEstimateGraph
from manim import *

class KalmanStepsDisplay(Scene):
    def construct(self):
        steps = [
            ("Time Step 1", [
                r"\hat{x}_1^- = A \hat{x}_0 = 0",
                r"P_1^- = A P_0 A^T + Q = 10 + 2 = 12",
                r"K_1 = \frac{12}{12 + 4} = 0.75",
                r"\hat{x}_1 = 0 + 0.75(3.1 - 0) = 2.33",
                r"P_1 = 12 - 0.75(12) = 3"
            ]),
            ("Time Step 2", [
                r"\hat{x}_2^- = A \hat{x}_1 = 2.33",
                r"P_2^- = 3 + 2 = 5",
                r"K_2 = \frac{5}{5+4} = 0.56",
                r"\hat{x}_2 = 2.33 + 0.56(5.0 - 2.33) = 3.67",
                r"P_2 = 5 - 0.56(5) = 2.22"
            ]),
            ("Time Step 3", [
                r"\hat{x}_3^- = A \hat{x}_2 = 3.67",
                r"P_3^- = 2.22 + 2 = 4.22",
                r"K_3 = \frac{4.22}{4.22+4} = 0.51",
                r"\hat{x}_3 = 3.67 + 0.51(6.8 - 3.67) = 5.27",
                r"P_3 = 4.22 - 0.51(4.22) = 1.76"
            ]),
            ("Time Step 4", [
                r"\hat{x}_4^- = A \hat{x}_3 = 5.27",
                r"P_4^- = 1.76 + 2 = 3.76",
                r"K_4 = \frac{3.76}{3.76+4} = 0.48",
                r"\hat{x}_4 = 5.27 + 0.48(9.7 - 5.27) = 7.48",
                r"P_4 = 3.76 - 0.48(3.76) = 1.47"
            ]),
            ("Time Step 5", [
                r"\hat{x}_5^- = A \hat{x}_4 = 7.48",
                r"P_5^- = 1.47 + 2 = 3.47",
                r"K_5 = \frac{3.47}{3.47+4} = 0.46",
                r"\hat{x}_5 = 7.48 + 0.46(9.9 - 7.48) = 8.69",
                r"P_5 = 3.47 - 0.46(3.47) = 1.29"
            ]),
        ]

        for label, equations in steps:
            # Show the time step label
            label_text = Text(label, font_size=34).to_edge(UP)
            self.play(Write(label_text))
            self.wait(0.5)

            # Create equation lines stacked downward
            eq_mobjects = []
            for i, eq in enumerate(equations):
                mobj = MathTex(eq).scale(0.85)
                if i == 0:
                    mobj.next_to(label_text, DOWN, buff=0.6)
                else:
                    mobj.next_to(eq_mobjects[i - 1], DOWN, buff=0.5)
                self.play(Write(mobj))
                eq_mobjects.append(mobj)
                self.wait(0.8)

            self.wait(1.5)
            self.play(FadeOut(label_text), *[FadeOut(eq) for eq in eq_mobjects])
            self.wait(0.3)


#manim -pql test_manim.py KalmanStepsDisplay
