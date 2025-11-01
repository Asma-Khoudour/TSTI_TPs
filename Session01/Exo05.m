% Define x and base signals
x = -pi:0.001:pi;
u = sin((pi/4)*x);
v = cos((pi/4)*x);

% 1. Addition
Y_add = u + v;

% 2. Scaling
alpha = 0.6;
beta = 0.4;
Y_scaled = alpha*u + beta*v;

% 3. Truncation (rectangular window)
window = (x >= -1) & (x <= 1);
Y_truncated = u .* window;

% 4. Reversal (signal inversion)
Y_reversed = fliplr(u);

% Plot results
figure;
subplot(4,1,1);
plot(x, Y_add, 'b', 'LineWidth', 1.2);
title('Addition: Y(x) = U(x) + V(x)');
xlabel('x'); ylabel('Amplitude'); grid on;

subplot(4,1,2);
plot(x, Y_scaled, 'r', 'LineWidth', 1.2);
title('Scaling: Y(x) = alpha*U(x) + beta*V(x)');
xlabel('x'); ylabel('Amplitude'); grid on;

subplot(4,1,3);
plot(x, u, 'k--'); hold on;
plot(x, Y_truncated, 'g', 'LineWidth', 1.2);
title('Truncation with Pi(x)');
xlabel('x'); ylabel('Amplitude'); legend('Original U(x)', 'Truncated');
grid on;

subplot(4,1,4);
plot(x, u, 'b--'); hold on;
plot(x, Y_reversed, 'm', 'LineWidth', 1.2);
title('Signal Reversal');
xlabel('x'); ylabel('Amplitude'); legend('Original', 'Reversed');
grid on;