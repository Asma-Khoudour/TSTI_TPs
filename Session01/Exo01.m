% Define the discrete vector x
x = -pi:0.001:pi;

% Define the two functions
u = sin((pi/4)*x);
v = cos((pi/4)*x);

% Plot both functions on the same figure
plot(x, u, 'b', x, v, 'r');
xlabel('x');
ylabel('Amplitude');
title('Representation of u(x) and v(x)');
legend('u(x) = sin(\pi/4*x)', 'v(x) = cos(\pi/4*x)');
grid on;