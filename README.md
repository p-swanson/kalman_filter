Given an equation in the form:

$$
\frac{d\mathbf{\vec{u}}}{dt} = A\mathbf{\vec{u}} + \varsigma
$$
For example:
$$
\mathbf{\vec{u}} =
\begin{pmatrix}
u_2 \\ u_2
\end{pmatrix}
$$

$$
A =
\begin{pmatrix}
  F_{11} & F_{12} \\
  F_{21} & F_{22} \\
\end{pmatrix}
$$


$$\varsigma =
\begin{pmatrix}
  \sigma_1\dot{W_1} \\
  \sigma_2\dot{W_2} \\
\end{pmatrix}
$$

i.e.

$$  \frac{du_1}{dt} =F_{11}u_1 +F_{12}u_2 + \sigma_1 \dot{W_1}$$

$$  \frac{du_1}{dt} =F_{21}u_1 +F_{22}u_2 + \sigma_2 \dot{W_2}$$

And the observation in the form:

$$\mathbf{v} = \mathbf{gu} + \mathbf{\sigma^o}$$

For example:

$$v_1 = g_1u_1 + \sigma^o_1$$
$$v_2 = g_2u_2 + \sigma^o_2$$
